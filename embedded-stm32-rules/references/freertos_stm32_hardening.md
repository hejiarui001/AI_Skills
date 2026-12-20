# FreeRTOS + STM32 Production Hardening Rules

> 适用范围：STM32F4/G4/F7/H7 及 Cortex-M4F/M7/M33 配合 FreeRTOS / CMSIS-RTOS v2 的多任务实时固件。

---

## 1. 八大工程硬规约 (Mandatory Rules)

### 1.1 时基分离 (`HAL_InitTick` vs `SysTick`)
- STM32CubeMX 中强制将 `Timebase Source` 从 `SysTick` 迁移至独立硬件定时器（如 `TIM6`、`TIM7` 或 `TIM1`）；
- `SysTick` 独占交给 FreeRTOS `port.c` 驱动调度节拍，避免与 HAL `HAL_GetTick()` / `HAL_Delay()` 冲突死锁。

### 1.2 NVIC 优先级双区红线 (`NVIC_PRIORITYGROUP_4`)
- 强制 4 位抢占优先级 + 0 位子优先级（`0` 最高，`15` 最低）；
- **超实时禁区**（数值 `< configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY`，通常 `0..4`）：不被 FreeRTOS 临界区屏蔽，**严禁调用任何 FreeRTOS API（含 `*FromISR`）**；
- **OS 安全区**（数值 `>= 5`，如 CAN RX、UART/SPI DMA 中断）：允许调用 `*FromISR` API，结尾必须执行 `portYIELD_FROM_ISR(xHigherPriorityTaskWoken)`。

### 1.3 静态内存优先 (`configSUPPORT_STATIC_ALLOCATION = 1`)
- 核心控制任务、队列、定时器优先使用 `xTaskCreateStatic` / `xQueueCreateStatic`，在链接期锁定 RAM 占用，杜绝运行期碎片；
- 若保留动态堆（`heap_4.c`），必须实现 `vApplicationMallocFailedHook()` 做故障锁定与告警。

### 1.4 零拷贝同步原语选型阶梯

| 通信场景 | 首选原语 | 关键约束 |
| :--- | :--- | :--- |
| 1 对 1 中断唤醒单任务 | **Direct-to-Task Notification** (`vTaskNotifyGiveFromISR` + `ulTaskNotifyTake`) | 零额外 RAM、延迟最低；仅限单接收任务 |
| 不定长字节流（串口/裁判系统/视觉） | **StreamBuffer** (`xStreamBufferSendFromISR`) + DMA IDLE | 避免逐字节队列开销 |
| 共享外设总线（SPI/I2C/Flash） | **Mutex** (`xSemaphoreCreateMutex`) | 自带优先级继承防反转；**严禁在 ISR 中调用** |
| 多消费者或结构化事件 | **Queue / EventGroup** | 尽量传小结构体或静态池指针 |

### 1.5 绝对周期控制 (`vTaskDelayUntil`)
- 高频控制环（1 kHz IMU/云台、500 Hz 底盘/电机闭环）严禁使用会累积抖动漂移的 `vTaskDelay()`；
- 强制使用 `vTaskDelayUntil(&xLastWakeTime, pdMS_TO_TICKS(period_ms))` 并结合 `DWT_GetDeltaT()` 传递真实 `dt`。

### 1.6 栈水位审计、溢出钩子与 FPU Lazy Stacking
- 开发/联调期强制开启 `configCHECK_FOR_STACK_OVERFLOW = 2` 并实现 `vApplicationStackOverflowHook()`；
- 压测后调用 `uxTaskGetStackHighWaterMark()` 检查剩余水位，**量产保留 >= 30% 余量**；
- Cortex-M4F/M7 开启硬件 FPU 后，任务一旦执行浮点 / EKF / `sprintf`，Lazy Stacking 会额外压栈 `33` 字以上；禁止在任务栈内声明大尺寸局部数组。

### 1.7 临界区延迟控制
- `taskENTER_CRITICAL()` 会屏蔽优先级 `>= 5` 的全部中断，禁止包裹耗时计算、总线轮询或日志输出；
- 任务间保护优先用 Mutex、`vTaskSuspendAll()` 或无锁双缓冲快照，保持中断屏蔽在微秒级。

### 1.8 Cortex-M7 (STM32H7) D-Cache / MPU 与现代 C++ 桥接
- **DMA 一致性**：优先将 DMA 缓冲放入 MPU 配置为 `Non-Cacheable` 的 RAM 段（如 `RAM_D2`），或按 32 字节对齐并在收发边界成对调用 `SCB_CleanDCache_by_Addr()` / `SCB_InvalidateDCache_by_Addr()`；
- **C++ 编译选项**：强制 `-fno-exceptions -fno-rtti`，禁止运行期堆 `new`/`delete`（允许静态池 / placement `new`），CubeMX C 中断回调经 `extern "C"` 桥接至 C++ 对象方法。

---

## 2. `FreeRTOSConfig.h` 发布前核查清单

```c
#define configUSE_PREEMPTION                    1
#define configSUPPORT_STATIC_ALLOCATION         1
#define configCHECK_FOR_STACK_OVERFLOW          2   /* 开发/联调期必开 */
#define configUSE_MALLOC_FAILED_HOOK            1   /* 若启用 heap_4 */
#define configUSE_MUTEXES                       1   /* 优先级继承 */
#define configUSE_TASK_NOTIFICATIONS            1
#define configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 5
```

---

## 3. 最小参考模板

### 3.1 任务通知唤醒 (ISR -> Task)
```c
static TaskHandle_t s_ctrl_task_handle = NULL;

void HAL_TIM_PeriodElapsedCallback(TIM_HandleTypeDef *htim) {
    if (htim->Instance == TIM2) {
        BaseType_t woken = pdFALSE;
        vTaskNotifyGiveFromISR(s_ctrl_task_handle, &woken);
        portYIELD_FROM_ISR(woken);
    }
}

void Control_Task(void *arg) {
    (void)arg;
    for (;;) {
        ulTaskNotifyTake(pdTRUE, portMAX_DELAY);
        /* 确定性控制计算 */
    }
}
```

### 3.2 DMA + IDLE + `StreamBuffer` (不定长串口/裁判系统)
```c
static StreamBufferHandle_t s_rx_stream;
static uint8_t s_dma_rx_buf[256];

void HAL_UARTEx_RxEventCallback(UART_HandleTypeDef *huart, uint16_t size) {
    if (huart->Instance == USART6) {
        BaseType_t woken = pdFALSE;
        xStreamBufferSendFromISR(s_rx_stream, s_dma_rx_buf, size, &woken);
        HAL_UARTEx_ReceiveToIdle_DMA(huart, s_dma_rx_buf, sizeof(s_dma_rx_buf));
        __HAL_DMA_DISABLE_IT(huart->hdmarx, DMA_IT_HT);
        portYIELD_FROM_ISR(woken);
    }
}
```

### 3.3 绝对周期控制环 (`vTaskDelayUntil`)
```c
void Chassis_Task(void *arg) {
    (void)arg;
    TickType_t last_wake = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(2); /* 500 Hz */
    for (;;) {
        /* 使用 DWT_GetDeltaT(&last_cnt) 获取真实 dt */
        Chassis_Update();
        vTaskDelayUntil(&last_wake, period);
    }
}
```
