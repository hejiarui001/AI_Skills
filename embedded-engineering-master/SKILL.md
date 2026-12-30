---
name: embedded-engineering-master
version: 2.10.0
description: "STM32/ESP32全栈嵌入式与电源编排：引脚/24V同步Buck/双主控/CAN/立创BOM核验与UCA/PIA闭环。Trigger on: 全链路开发, 端到端调通, 电源模块设计, BOM核验, 板子死机排查。"
license: Apache-2.0
metadata:
  version: v2.10.0
  author: Antigravity
---

# 嵌入式软硬件全栈工程大师 (Embedded Engineering Master) v2.10

端到端嵌入式研发编排中枢：打通 **原理图/器件选型核查 -> 分级架构与双端契约 -> 无头编译 -> 探针烧录 -> 串口/上位机联调 -> 卫生审计与文档/快照归档** 全链路闭环。

---

## 1. 架构自主分级判定 (Autonomous Tiering)

接手工程时先行探测芯片资源并输出三行判定报备：
* **模式 A — 极简紧凑 / PIA 分层 (C99)**：`Flash <= 64KB, RAM <= 16KB` 或纯粹外设板卡。扁平 `App/BSP` 或 PIA 4 层 (`Firmware/{App,Module,Service,BSP}`)，零 `malloc`、零虚表，协作式时间片调度 + VOFA+ `JustFloat`。
* **模式 B — 综合组件模式 UCA (C++17/20)**：`Flash >= 128KB, RAM >= 32KB` 或异构双核/无线网联。5 层组件隔离（`modules/` 禁含 HAL 头文件便于宿主机单测），见 [`references/uca_architecture_spec.md`](references/uca_architecture_spec.md)；含 OSAL + PAL、Blackboard 状态总线、责任链策略引擎、矩阵 **Break-Before-Make** 死区与短路微脉冲探测、三合一协议（遥测/ParamTree/RPC）。

---

## 2. 六阶段全链路标准作业程序 (6-Stage Master Pipeline)

### 阶段 1：硬件图纸、供电、选型与时钟核验 (Hardware Grounding)
1. 阅读工程 `docs/HARDWARE_SPEC.md`、`docs/SOFTWARE_SPEC.md` 或调用 [`easyeda-api`](../easyeda-api/SKILL.md) 核查物理位号、GPIO 复用、极性与多通道防短路互斥。
2. **PMIC 供电域与 I2C 物理下电铁律**：
   * 对 MP2672/BQ 等充电管理 IC，I2C NACK 先核实 `VIN` / `BATT` 是否供电（仅接 ST-Link 3.3V 未上电必 NACK）及 `CV`/模式引脚配置；
   * **MP2672A 纯电池供电陷阱**：MP2672A 内部数字内核与 I2C 仅由外部 `IN`（Type-C 5V）供电域维持；**未接外部输入仅靠电池供电时 I2C 物理下电绝对无法挂载**（切勿尝试用电池电阻分压反灌 `IN` 引脚，以免与充电输入通道短路），需系统侧直读电量计或改用支持纯电池待机通信的独立路径架构。
3. **差分总线开关、24V 大电流同步 Buck 与立创 BOM 核验**：
   * **CAN 120Ω 终端开关**：浮地差分信号禁直接用 3.3V 模拟开关/单 MOS（首选光电 MOS 继电器，次选 `LM74502DDFR` + 背靠背 N-MOS）；时钟对齐“BOM 晶振丝印 ∩ `.ioc` `HSE_VALUE` ∩ PLL 寄存器”，修改必固化 `.ioc`；
   * **24V 中大功率同步降压（5~10A，如 `MPS MP9928GF`）与免费 4 层 `1oz` 载流**：锁单前必核原厂 **OPN 封装后缀**（`MP9928GF` 外露 `TSSOP-20EP` 好手焊 vs `GL` `QFN-20`）、`VCC2` 耐压（5V 输出回接提效，12V/19V 输出必须接地）与 `SENSE` 共模上限（`<=28V`，`2512 3W` 合金阻置 `L1` 后 + 开尔文 `1nF` 差分滤波）；入口遵循 **`2410` 125V 一次性慢熔保险丝（严禁 24V/120W 用低压自恢复 PPTC！）→ 双向 `SMCJ28CA` → P-MOS 防反接 → 固态+MLCC+液态铝电解热插拔阻尼**；`6.8μH@10A` 饱和电流须升档 **`1770`** 合金电感，免费 4 层 `1oz` 板大电流干道采用**多层过孔并铜 + SMT 镀锡紫铜载流条（分段开钢网）**替代手工开窗堆锡；
   * **立创商城 (`Cxxxxxx`) 穿透防串行**：逐行交叉校验 C 码实际品类、三位 EIA 容值码（防 `332=3.3nF` 误当 `33nF` 差 10 倍）及实装封装列同步（如 `1770` / 插件固态 `D8x12 P=3.5mm`），多表工程 BOM `.xlsx` 默认取消置顶 `freeze_panes` 防遮挡，详见 [`references/hardware_selection_and_doc_export.md`](references/hardware_selection_and_doc_export.md)。
4. **双主控 (`STM32 + ESP32-S3`) 硬件体检、SPI 握手与射频净空辨析**：
   * 核验原生 USB `D+/D-` 极性（`ESP32-S3` `IO19=D- / IO20=D+`，`STM32` `PA11=DM / PA12=DP`）；16-Pin Type-C 正反插分连双机（`A6/A7` 与 `B6/B7` 独立）或单 C+Hub 权衡；双机硬件 SPI（`STM32 Master <-> ESP32-S3 Slave`）须留至少 1 根 `LINK_ESP_RDY` 握手脚（避开 `IO35-37` PSRAM、`IO0/3/45/46` Strapping、`IO19/20` USB）；
   * `ESP32-S3-WROOM-1U`（IPEX 外接天线）下方**禁挖空**，须保留完整 `GND` 参考地平面；`EN` 分压核算计入内部 `1MΩ` 下拉与齐纳钳位；立创板对板连接器须核实公母配对同系列与塑胶高度。

### 阶段 2：双端契约与固件工程 (Contract & Firmware)
1. **契约先行与原子同步**：UI 模式（`UiMode_t`）、遥测帧与控制指令先在中央黑板/通信头文件显式定义；MCU 与 PyQt5 上位机改动必须在同一迭代同步交付，物理清零旧轮播与容错残留。
2. **编码军规、FreeRTOS 硬规约与 RM 总线范式**：遵循 [`embedded-stm32-rules`](../embedded-stm32-rules/SKILL.md)（单文件 `<=400` 行、`<=0` 动态内存、`9-Clock` I2C 自愈、`ST7789` DMA 分片；FreeRTOS 工程强制 TIM6/7 时基、NVIC `>=5` `FromISR`、`vTaskDelayUntil` 与 `>=30%` 栈水位；多电机采用 `CANRegister` 回调路由与 4 合 1 帧聚合）。

### 阶段 3：跨平台无头编译 (Headless Build)
* **Keil MDK-ARM**：`UV4.exe -b <proj>.uvprojx -j0`（动态探测 `$env:KEIL_ROOT` 或通用路径，严禁硬编码）；ArmClang 6 注意 `-fshort-enums -fshort-wchar` 与 V5.06 `armlink` 备选。
* **Modern CMake (CubeCLT / GCC)**：优先探测 `$env:STM32CLT_PATH`、`PATH` 或 `/opt/st/stm32cubeclt`，运行 `cmake -B build -G Ninja && cmake --build build`。
* **ESP-IDF**：`idf.py build` 并核查 app 分区余量。全部目标要求 **0 Error(s), 0 Warning(s)**。

### 阶段 4：硬件探针与固件烧录 (Flash & Verify)
联动 [`cortex-m-pyocd`](../cortex-m-pyocd/SKILL.md)（STM32）或 `esptool.py`（ESP32）探测硬件并烧录校验；若遇休眠或 SWD 锁死使用 `pyocd flash -M under-reset`。

### 阶段 5：串口遥测与联调 (Serial Telemetry & Host Launch)
联动 [`industrial-serial-agent`](../industrial-serial-agent/SKILL.md)（`list --exclude-bt` 自动跳过 `BTHENUM` 蓝牙虚拟口，`capture`/`send` 抓包校验帧率与电压/传感器遥测，必要时配合 VOFA+ 验证）。

### 阶段 6：自洁交付审计与快照归档 (DoD Gate)
1. **目录与卫生校验**：清除散落 `.log`/`.tmp`，确保 `docs/`、`Firmware/`、`Host/`、`Tools/Firmware/` 四权分立，严禁未获用户授权在桌面生成 `.lnk`/`.desktop`；硬件选型大手册如需无 Office 导出带书签 PDF，采用 `pandoc + Chrome --headless=new`。
2. **自动化健康检查与快照**：运行 `python Tools/check_project_health.py` 与 [`embedded_checkpoint.py`](../embedded-stm32-rules/scripts/embedded_checkpoint.py)，同步更新 `docs/SOFTWARE_SPEC.md` 与 `README.md`。

---

## 3. 子技能调度路由

| 专项任务 | 调用子技能 |
| :--- | :--- |
| 原理图/PCB/BOM 读取与修改 | [`easyeda-api`](../easyeda-api/SKILL.md) |
| STM32 代码审计、PIA 重构与踩坑手册 | [`embedded-stm32-rules`](../embedded-stm32-rules/SKILL.md) |
| 调试器探测、烧录、全片擦除与解锁 | [`cortex-m-pyocd`](../cortex-m-pyocd/SKILL.md) |
| COM/ttyUSB 扫描、协议收发与日志抓取 | [`industrial-serial-agent`](../industrial-serial-agent/SKILL.md) |
| 按需 3D 外壳/结构建模（`sculta` WASM/MCP） | [`references/sculta_3d_enclosure_ondemand.md`](references/sculta_3d_enclosure_ondemand.md) |
| FreeRTOS + STM32 时基/NVIC/同步/栈水位 | [`freertos_stm32_hardening.md`](../embedded-stm32-rules/references/freertos_stm32_hardening.md) |
| RM CAN 注册聚合/MIT/DWT+PID/Daemon/PubSub | [`rm_control_and_bus_patterns.md`](../embedded-stm32-rules/references/rm_control_and_bus_patterns.md) |
