# AI Skills - Antigravity Agent Professional Skills Repository
# Antigravity 智能体专业技能全量矩阵仓库 (v4.3.2 精炼架构版)

> **远端同步仓库**：`https://github.com/hejiarui001/AI_Skills.git`  
> **多端部署路径**：
> - **Windows 11**：`C:\Users\hejia\.gemini\config\skills\`
> - **Linux (Ubuntu)**：`~/.gemini/config/skills/`
> **架构设计准则**：22 大高内聚全场景专业技能（含跨平台相对链接与门禁 v2.0 四方强校验），涵盖嵌入式硬件全栈、系统运维、学术办公、路由代理网关、GCP 大数据与治理元能力。

---

## 零、 领域实战精炼教程体系 (Domain Master Tutorials & Skill Linkage)

本技能库实施 **“原子技能保持精炼锋利（< 80 行极低 Token 消耗执行单项武器），领域教程写透全景与联动（高密度沉淀领域流水线与实操心法）”** 的双向共生联动架构：

* 📖 **教程索引总览**：查阅 [docs/tutorials/README.md](./docs/tutorials/README.md)
  1. 🛠️ **嵌入式与硬件全栈**：[01_embedded_hardware_tutorial.md](./docs/tutorials/01_embedded_hardware_tutorial.md)
  2. 💻 **系统运维、科研学术与财务报销**：[02_system_academic_finance_tutorial.md](./docs/tutorials/02_system_academic_finance_tutorial.md)
  3. 🌐 **路由系统、VPS 代理、P2P 专网与串流**：[03_network_and_p2p_streaming_tutorial.md](./docs/tutorials/03_network_and_p2p_streaming_tutorial.md)
  4. 📊 **云原生大数据、数据流与治理**：[04_gcp_bigdata_engineering_tutorial.md](./docs/tutorials/04_gcp_bigdata_engineering_tutorial.md)
  5. 🧭 **Agent 运行治理、元能力与安全守则**：[05_agent_governance_and_meta_tutorial.md](./docs/tutorials/05_agent_governance_and_meta_tutorial.md)

---

## 一、 经典三段式版本号演进规范 (Semantic Versioning Specification)

所有技能均严格遵循经典三段式语义化版本号（`MAJOR.MINOR.PATCH`），按改动产生的影响程度进行版本跃迁：

| 版本段位 | 影响程度 | 触发场景与演进准则 | 典型案例 |
| :---: | :---: | :--- | :--- |
| **`MAJOR`**<br>(主版本号) | **重大影响 / 破坏性变更** | • 发生破坏性变更（Breaking Changes），调用接口/指令重构；<br>• 底层架构重构、总线契约更新、多技能合并提纯；<br>• 核心状态机或数据拓扑推倒重置。 | • `gcp-bigdata-suite`: `4.0.0` (五合一大套件)<br>• `embedded-engineering-master`: `2.3.0` (UCA/PIA 双轨总控) |
| **`MINOR`**<br>(次版本号) | **中度影响 / 功能性新增** | • 新增向下兼容的功能特性（Feature Additions）；<br>• 扩展支持新芯片/新架构/新运维闭环；<br>• 跨平台多操作系统适配升级。 | • `routeros-network-master`: `1.4.0` (WAN 审计 + M710q IPS)<br>• `invoice-audit-master`: `1.11.0` (支付时间命名 + 明细表)<br>• `vps-proxy-ops`: `1.1.0` (`ProxyJump` + DNS 泄露闭环) |
| **`PATCH`**<br>(修订号) | **轻微影响 / 补丁修复** | • 细节缺陷修复（Bug Fixes），不改变既有功能与调用接口；<br>• 路径跨平台化、元数据规范化、注释修正。 | • `easyeda-api`: `1.2.0`、`accidental-data-loss-prevention`: `1.0.0` |

---

## 二、 五大领域 22 大精炼技能矩阵清单

### 1. 嵌入式与硬件全栈工程 (Embedded & Hardware Suite - 5 项)
| 技能标识 | 当前版本 | 核心能力与架构定位 | 入口文档 |
| :--- | :---: | :--- | :--- |
| **`embedded-engineering-master`** | `2.6.0` | 端到端软硬件开发、UCA/PIA 总线、MP2672A/CAN 开关选型与无 Office 书签 PDF 导出 | [SKILL.md](./embedded-engineering-master/SKILL.md) |
| **`embedded-stm32-rules`** | `1.11.0` | STM32 工业编码军规、PIA 四层架构、ST7789/PyQt5 加固与 VOFA+ 联调规范 | [SKILL.md](./embedded-stm32-rules/SKILL.md) |
| **`easyeda-api`** | `1.2.0` | 嘉立创 EDA Pro (EasyEDA) 原理图/PCB/封装自动化与跨平台 Bridge | [SKILL.md](./easyeda-api/SKILL.md) |
| **`cortex-m-pyocd`** | `1.2.0` | ARM Cortex-M 探针调试、pyOCD 固件烧录、Under-Reset 解锁与全片擦除 (Win/Linux) | [SKILL.md](./cortex-m-pyocd/SKILL.md) |
| **`industrial-serial-agent`** | `1.2.0` | 工业级串口通信、BTHENUM 蓝牙过滤、帧收发与 VOFA+ 日志抓取 (COM/ttyUSB) | [SKILL.md](./industrial-serial-agent/SKILL.md) |

### 2. 系统管理与学术办公 (System, Academic & Utility Suite - 6 项)
| 技能标识 | 当前版本 | 核心能力与架构定位 | 入口文档 |
| :--- | :---: | :--- | :--- |
| **`invoice-audit-master`** | `1.14.2` | 高校发票审计、一凭证一项目合并、全量单源总账同步、数电票无损紧凑合页拼合与 11 列总账 | [SKILL.md](./invoice-audit-master/SKILL.md) |
| **`pc-maintenance-master`** | `2.4.0` | 系统体检、40 款兵器库、双系统租约交接、重装指南备份与多进程全树强杀 | [SKILL.md](./pc-maintenance-master/SKILL.md) |
| **`everything-search`** | `1.0.0` | voidtools Everything 本地全盘毫秒级极速检索与文件调阅 | [SKILL.md](./everything-search/SKILL.md) |
| **`zotero-assistant`** | `1.0.0` | Zotero 本地文献库只读检索、芯片 Datasheet 与学术元数据调阅 | [SKILL.md](./zotero-assistant/SKILL.md) |
| **`git-worklog-reporter`** | `1.0.0` | 本地 Git 提交提取与高管级研发日报/周报结构化撰写 | [SKILL.md](./git-worklog-reporter/SKILL.md) |
| **`divergent-search-guide`** | `1.0.0` | 启发式发散搜索、多维信息调研、社区实操穿透与时效交叉校验 | [SKILL.md](./divergent-search-guide/SKILL.md) |

### 3. 路由系统、VPS 代理与容灾网关 (Routing, VPS Proxy & Safety Gateway - 4 项)
| 技能标识 | 当前版本 | 核心能力与架构定位 | 入口文档 |
| :--- | :---: | :--- | :--- |
| **`routeros-network-master`** | `1.4.0` | MikroTik ROS v7 堡垒运维、Horizon 隔离、WAN 新连接审计、M710q Suricata IPS 与 PoLP | [SKILL.md](./routeros-network-master/SKILL.md) |
| **`vps-proxy-ops`** | `1.2.0` | 云端 VPS 加固、非 root `sing-box` REALITY、Clash Verge/Mihomo 防泄漏与 Linux 指纹对齐 | [SKILL.md](./vps-proxy-ops/SKILL.md) |
| **`p2p-streaming-master`** | `1.1.0` | EasyTier 国内 Mesh 专网、Moonlight 4K 串流、Linux `+x`/RPC 守护与 230 发阶梯压测 | [SKILL.md](./p2p-streaming-master/SKILL.md) |
| **`google-sync-guard`** | `1.0.0` | 实时网络探针、断网熔断、离线写前日志（WAL）与唤醒重放网关 | [SKILL.md](./google-sync-guard/SKILL.md) |

### 4. 云原生大数据工程 (GCP Cloud & BigData Suite - 1 项合集)
| 技能标识 | 当前版本 | 整合吸收的原套件 | 核心能力与架构定位 | 入口文档 |
| :--- | :---: | :--- | :--- | :--- |
| **`gcp-bigdata-suite`** | `4.0.0` | `bigquery-master`<br>`gcs-storage-suite`<br>`gcp-airflow-composer-suite`<br>`gcp-data-engineering`<br>`gcp-governance-assets` | **GCP 云原生大数据全栈中枢**：BigQuery/BQML/BigFrames/GQL、GCS/gcsfuse/IAM、Composer/Airflow 2/3、dbt/Dataform/Dataflow/Spark/Bigtable 与 ADC 治理 | [SKILL.md](./gcp-bigdata-suite/SKILL.md) |

### 5. Agent 运行治理与元能力 (Governance & Meta-Skills Suite - 6 项)
| 技能标识 | 当前版本 | 整合吸收的原技能 | 核心能力与架构定位 | 入口文档 |
| :--- | :---: | :--- | :--- | :--- |
| **`skills-navigator`** | `1.11.0` | `skill-repair` | 技能总控台、22 技能多维扫描、机器门禁 `v2.0`（含死链/SSOT 四方强校验）与修复 | [SKILL.md](./skills-navigator/SKILL.md) |
| **`session-checkpoint-advisor`** | `1.3.0` | - | 本地 0-Token 会话内省、二轮熔断、删前跨会话批量提炼与免探核准零延迟接力 | [SKILL.md](./session-checkpoint-advisor/SKILL.md) |
| **`workspace-ops-audit`** | `1.0.0` | - | 工作区全区扫描、活跃 Python 编译静检、`.venv/dist` 脱水、权威文档合并与看板对齐 | [SKILL.md](./workspace-ops-audit/SKILL.md) |
| **`notebook-data-science`** | `2.0.0` | `ml-best-practices`<br>`notebook-guidance` | **数据科学与交互式笔记本规范**：机器学习建模评估范式与 Jupyter Notebook 规约 | [SKILL.md](./notebook-data-science/SKILL.md) |
| **`accidental-data-loss-prevention`** | `1.0.0` | - | 高危破坏性操作防御机制（DROP / RM / DELETE 强制拦截确认） | [SKILL.md](./accidental-data-loss-prevention/SKILL.md) |
| **`managing-python-dependencies`** | `1.1.0` | - | Python 运行环境与依赖隔离治理、多包管理器探测与防全局污染守则 | [SKILL.md](./managing-python-dependencies/SKILL.md) |

---

## 三、 多操作系统部署与日常同步指南

### 1. Linux (Ubuntu) 端部署与拉取
```bash
# 若尚未安装，直接克隆到配置目录
git clone https://github.com/hejiarui001/AI_Skills.git ~/.gemini/config/skills

# 若已存在，拉取最新技能与全部版本标签
cd ~/.gemini/config/skills
git pull origin main --tags
```

### 2. Windows 11 端推送与更新
```powershell
cd "$env:USERPROFILE\.gemini\config\skills"
git pull origin main --tags
# 技能修改或新增后，先运行发布门禁校验再提交打标：
python skills-navigator\scripts\verify_release_gate.py --pre-tag
git add .
git commit -m "feat: [技能名] 升级至 vX.Y.Z"
git tag -a vX.Y.Z -m "..."
git push origin main; git push origin vX.Y.Z
```

---

## 四、 版本管理、原版保留与 GitHub Releases 归档

仓库采用 **Git 里程碑标签 + `CHANGELOG.md` + GitHub Actions 自动 Release** 三位一体架构：

1. **版本变更与原版删减对照台账**：详见 [CHANGELOG.md](./CHANGELOG.md)。
2. **关键里程碑 Git Tags**：
   * `v1.0.0` -> 初始 45 技能基线
   * `v1.1.0` -> 全局三段式语义化版本基线
   * `v2.0.0` -> 45 合 21 高内聚技能套件整合
   * `v2.1.0-pre-slim` -> 精简前完整原版快照（保留 `easyeda-api v1.1.64` 747 行等完整历史原文）
   * `v3.0.0` ~ `v3.3.0` -> 0-Token 内省/批量提炼、机器门禁、`description` 极限脱水与 `vps-proxy-ops`
   * `v4.0.0` -> 跨平台去硬编码与门禁 v2.0、5 项实战技能升级、新增 `workspace-ops-audit` 与 GCP 五合一 `gcp-bigdata-suite`
   * `v4.1.0` -> `invoice-audit-master v1.12.0`（散件电子元器件 `电子元件{型号}` 命名、Excel 中英文宽动态行高防截断标准与 `_错税号待重开` 隔离状态）
   * `v4.1.1` -> `invoice-audit-master v1.12.1`（补齐财务明细报表多发票卡片式合并与看板发票求和防漏算公式规范）
   * `v4.3.2` -> **`invoice-audit-master v1.14.2`（数电票红色监制章防丢失补丁：原件 0 修改红线 + 内存 `bake(annots=True, widgets=True)` 固化 `Stamp` 注释层 + `/Matrix` 同向无损叠加与红章目视抽检）**
   * `v4.3.1` -> `invoice-audit-master v1.14.1`（Batch 4 实战复盘补丁：拆票差集防漏与全量票号穿透断言、严禁截图非等比拉伸、专项用途清洗与 Windows 防句柄锁封存）
   * `v4.3.0` -> **`invoice-audit-master v1.14.0`（一凭证一项目与票证完全对应红线、PyMuPDF 数电票 `clean=False` 独立页眉子集化与 90° 同向紧凑合页、`openpyxl` 拆并-平移-重并防错规范）**
   * `v4.2.0` -> **`invoice-audit-master v1.13.0`（全量单源总账实时同步与 A 列核查状态保护、`比赛支付宝(申请人名)` 支付方式命名与 28 位支付宝订单号特征段路由校验）**
3. **本地一键回看历史原版（零上下文消耗）**：
   ```bash
   git show v3.3.0:bigquery-master/SKILL.md
   git show v2.1.0-pre-slim:easyeda-api/SKILL.md
   ```
4. **GitHub Releases 自动发布**：[`.github/workflows/release.yml`](./.github/workflows/release.yml) 监听 `v*` 标签推送，自动打包发布至 [GitHub Releases](https://github.com/hejiarui001/AI_Skills/releases)。
