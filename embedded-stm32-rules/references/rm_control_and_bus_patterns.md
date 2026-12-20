# RoboMaster Control, Bus & Zero-Heap C++ Patterns

> 架构参考源：`HNUYueLuRM/basic_framework`、`Meta-Team/Meta-Embedded-NG`、`USTC RoboWalker`、`scutrobotlab/srml`、`TongjiSuperPower/sp_middleware`、`xrobot-org/LibXR`、`WangHongxi2001/PID & INS`。

---

## 1. `Config -> Instance*` 工厂注册与 `void *id` 反向归属指针

消灭中断回调函数内的硬编码 `switch-case` 与逆向头文件依赖，实现纯 C 多态分发：

```c
typedef struct CANInstance {
    CAN_HandleTypeDef *can_handle;
    uint32_t tx_id;
    uint32_t rx_id;
    uint8_t  rx_buff[8];
    void (*can_module_callback)(struct CANInstance *);
    void *id; /* 反向指向所属 Motor / SuperCap / Sensor 实例 */
} CANInstance;

/* 中断仅做 (can_handle, rx_id) 查表回调 */
static void DispatchCANRx(CAN_HandleTypeDef *hcan, uint32_t rx_id, const uint8_t data[8]) {
    for (uint8_t i = 0; i < s_can_idx; i++) {
        if (s_can_inst[i]->can_handle == hcan && s_can_inst[i]->rx_id == rx_id) {
            memcpy(s_can_inst[i]->rx_buff, data, 8);
            if (s_can_inst[i]->can_module_callback) {
                s_can_inst[i]->can_module_callback(s_can_inst[i]);
            }
            return;
        }
    }
}

/* 上层模块通过 id 取回自身对象并喂软狗 */
static void DecodeDJIMotor(CANInstance *can_inst) {
    DJIMotorInstance *motor = (DJIMotorInstance *)can_inst->id;
    DaemonReload(motor->daemon);
    /* 解包转速/角度/转矩电流/温度 */
}
```

---

## 2. CAN 4 合 1 帧聚合与达妙 MIT 定点打包

### 2.1 DJI 电机 (`0x200` / `0x1FF` / `0x2FF`) 发送聚合
- 4 颗电机的控制电流/电压共享 1 帧 8 字节；
- 维护静态发送槽 `sender_assignment[6]`（每组对应总线 + 帧 ID）与 `sender_enable_flag[6]`；
- 各电机更新时写入对应 2 字节偏移，由统一 `DJIMotorControl()` 仅发送 `sender_enable_flag[g] == 1` 的活跃组，减少总线负载并避免向离线组发空帧。

### 2.2 达妙 DM4310 / MIT 协议定点位打包 (`float_to_uint` / `uint_to_float`)
将 5 个浮点量压缩至 8 字节：`p(16b) + v(12b) + Kp(12b) + Kd(12b) + t_ff(12b) = 64b`：

```c
static inline uint16_t float_to_uint(float x, float x_min, float x_max, uint8_t bits) {
    if (x < x_min) x = x_min;
    if (x > x_max) x = x_max;
    float span = x_max - x_min;
    return (uint16_t)(((x - x_min) / span) * (float)((1U << bits) - 1U));
}

static inline float uint_to_float(uint16_t x_int, float x_min, float x_max, uint8_t bits) {
    float span = x_max - x_min;
    return ((float)x_int) * span / (float)((1U << bits) - 1U) + x_min;
}
```

---

## 3. `DWT->CYCCNT` 精确步长 + 位掩码增强 PID

### 3.1 `DWT_GetDeltaT()`（无符号差分抗溢出 + 上限钳位防断点爆积分）
```c
float DWT_GetDeltaT(uint32_t *cnt_last) {
    volatile uint32_t cnt_now = DWT->CYCCNT;
    uint32_t diff = cnt_now - *cnt_last;
    *cnt_last = cnt_now;
    float dt = (float)diff / (float)SystemCoreClock;
    if (dt > 0.05f) dt = 0.001f; /* 断点单步恢复防积分爆炸 */
    return dt;
}
```

### 3.2 位掩码可组合 PID (`PID_Improvement_e`)
```c
typedef enum {
    PID_IMPROVE_NONE              = 0x00,
    PID_INTEGRAL_LIMIT            = 0x01, /* 积分限幅抗饱和 */
    PID_DERIVATIVE_ON_MEASUREMENT = 0x02, /* 微分先行，消除设定值阶跃冲击 */
    PID_TRAPEZOID_INTEGRAL        = 0x04, /* 梯形积分提升离散精度 */
    PID_OUTPUT_FILTER             = 0x10, /* 一阶低通输出滤波 */
    PID_CHANGING_INTEGRATION_RATE = 0x20, /* 变速积分防大误差超调 */
    PID_ERROR_HANDLE              = 0x80, /* 堵转/异常检测钩子 */
} PID_Improvement_e;
```
- **多圈展开与过零归一化**：`0..8191` 编码器差分判圈（`> 4096` / `< -4096`）；角度误差统一归一化至 $(-\pi, \pi]$；
- **底盘功率限制 (RLS)**：在线估计 $P \approx k_1 \tau^2 + k_2 \omega^2 + \tau\omega + P_0$，超限按统一系数 $\tau_{\text{cmd}} = \lambda \tau_{\text{des}}$ 缩放，维持合速度方向不畸变。

---

## 4. 集中式 `Daemon` 软狗表与轻量 Topic Pub/Sub

- **`Daemon` 注册表**：静态 `daemon_instances[]` + `DaemonRegister(reload, init, cb, owner)`；收包处调用 `DaemonReload(d)`，周期 `DaemonTask()` 递减计数，归零触发离线安全回调（清零电机输出/蜂鸣告警）；
- **固定槽 Pub/Sub**：当模块数 `> 6~8` 个时，单一 `SystemBlackboard_t` 变更会触发全工程重编译；引入 `PubRegister("topic", len)` / `SubRegister("topic", len)` 后，底盘、云台、发射、视觉完全解耦，零交叉 `#include`。

---

## 5. 协议解析状态机与现代 C++ 零堆驱动

- **接收侧**：DMA + IDLE + StreamBuffer + 字节状态机（`SOF -> Header -> CRC8 -> Payload -> CRC16`），抗粘包/半包；
- **发送侧**：裁判系统 Client UI 与低频遥测走独立限频发送队列，绝不阻塞 1 kHz 控制任务；
- **现代 C++ 范式**：
  - `Class_FSM` 封装 `enter() / update() / exit()`（适用于拨弹防卡弹回退、离线降级、上电自检）；
  - 宏裁剪配置头（`srml_config.h` 风格）或 YAML 代码生成（`XRobot`/`LibXR` 风格）控制 Flash/RAM 体积；
  - 强制 `-fno-exceptions -fno-rtti`，禁裸 `new`/`delete`。
