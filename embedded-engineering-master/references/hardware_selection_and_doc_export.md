# 硬件架构陷阱、差分开关选型与无 Office 书签 PDF 导出手册

## 1. MP2672A 纯电池供电域隔离陷阱
- **物理机制**：MP2672A 内部数字逻辑与 I2C 接口的供电轨（`VCC`/数字核）依赖外部 `IN`（Type-C 5V）输入建立；当仅由电池供电且无外部输入时，芯片数字核与 I2C 处于下电关闭态，不仅指示灯不亮，I2C 挂载也必然 NACK。
- **反例警示**：严禁用电池通过电阻分压接入 `IN` 引脚试图“自启动”，`IN` 为充电功率输入端口，反灌或分压不仅无法建立有效升压/功率逻辑，还会导致环流短路与芯片损坏。
- **工程解**：
  1. 电池侧电量/状态监测改用独立供电的电量计（如 INA226 / BQ27441）直接挂系统 `3.3V`；
  2. 或改用支持升压/反向 OTG、且允许纯电池态保留 I2C 通信的电源路径管理芯片（如 BQ25895 / MP2651 等）。

---

## 2. CAN 总线 120Ω 终端电阻切换选型矩阵
- **物理约束**：`CAN_H` / `CAN_L` 为浮地差分信号，共模电压范围宽（标准至少 `-2V ~ +7V`，工业/车载瞬态更高）。普通 `3.3V/5V` 单电源模拟开关或单颗 MOSFET 会因体二极管或内部 ESD 钳位二极管导通而破坏差分波形。
- **推荐优先级**：
  1. **首选 — 光电 MOS 继电器 (PhotoMOS / 固态继电器)**：内部 LED 光隔 + 背靠背双 MOSFET，天然支持**无极性双向导通**、电气隔离耐压高、无机械触点抖动、MCU GPIO 串限流电阻即可直驱；选型关注低导通电阻 $R_{on}$（$\le 1\sim 2\Omega$，可配 `118Ω` 电阻串联凑足 `120Ω`）与低输出结电容 $C_{out}$（高速 CAN-FD 必核）。
  2. **次选 — `LM74502DDFR` + 背靠背 N-MOSFET**：宽压（`3.2V~65V`）高侧开关控制器驱动背靠背 N-MOS 双向阻断，BOM 需 4 颗料（控制器 + 电荷泵电容 `C_VCAP` + 2 颗 N-MOS）且非电气隔离，需核对 `VS` 启动电压（$\ge 3.9V$）与负共模瞬态下 $V_{GS}$ 裕量。

---

## 3. 无 LibreOffice 时导出带大纲书签的可点击 PDF
- **适用场景**：Windows/Linux 环境未安装 LibreOffice (`soffice`) 或需绕过 Word COM `ExportAsFixedFormat` 卡死，导出超大型器件分类矩阵（`.docx` -> `.pdf`）。
- **标准链路（4~6 秒完成）**：
  1. `pandoc input.docx -o out.html --from docx --to html5 --standalone --toc --toc-depth=2`
  2. 注入自定义 A4 密集表格打印 CSS（去除静态 Word 目录残留、修复窄列挤压、`thead { display: table-header-group; }` 表头跨页重复、`tr { break-inside: avoid; }` 行防截断）；
  3. 调用无头 Chrome：`chrome.exe --headless=new --disable-gpu --generate-pdf-document-outline --print-to-pdf=out.pdf out.html`；
  4. 用 `pymupdf` (`fitz`) 校验左侧大纲书签数、正文内链可点击数及断链数为 0。
