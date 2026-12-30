# AI Skills - Antigravity Agent Professional Skills Repository
# Antigravity 智能体专业技能全量矩阵仓库 (v4.8.0 精炼架构版)

> **远端同步仓库**：`https://github.com/hejiarui001/AI_Skills.git`  
> **多端部署路径**：
> - **Windows 11**：`C:\Users\hejia\.gemini\config\skills\`
> - **Linux (Ubuntu)**：`~/.gemini/config/skills/`
> **架构设计准则**：24 大高内聚全场景专业技能（含跨平台相对链接与门禁 v2.2 七重强校验），涵盖嵌入式硬件全栈、系统运维、学术办公、个人站点、路由代理网关、GCP 大数据与治理元能力。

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

## 二、 五大领域 24 大精炼技能矩阵清单

### 1. 嵌入式与硬件全栈工程 (Embedded & Hardware Suite - 5 项)
| 技能标识 | 当前版本 | 核心能力与架构定位 | 入口文档 |
| :--- | :---: | :--- | :--- |
| **`embedded-engineering-master`** | `2.10.0` | 端到端软硬件开发、24V同步Buck/双主控SPI握手/IPEX参考地、UCA/PIA/FreeRTOS、按需3D外壳与无 Office PDF | [SKILL.md](./embedded-engineering-master/SKILL.md) |
| **`embedded-stm32-rules`** | `1.12.0` | STM32 工业编码军规、PIA/FreeRTOS 硬规约、RM CAN注册聚合、DWT+增强PID、静态审查与 VOFA+ 联调 | [SKILL.md](./embedded-stm32-rules/SKILL.md) |
| **`easyeda-api`** | `1.4.0` | 嘉立创 EDA Pro A4 分区原理图、50 mil 严格 0-DRC、多团队隐私边界与全板网表电气体检 | [SKILL.md](./easyeda-api/SKILL.md) |
| **`cortex-m-pyocd`** | `1.2.0` | ARM Cortex-M 探针调试、pyOCD 固件烧录、Under-Reset 解锁与全片擦除 (Win/Linux) | [SKILL.md](./cortex-m-pyocd/SKILL.md) |
| **`industrial-serial-agent`** | `1.2.0` | 工业级串口通信、BTHENUM 蓝牙过滤、帧收发与 VOFA+ 日志抓取 (COM/ttyUSB) | [SKILL.md](./industrial-serial-agent/SKILL.md) |

### 2. 系统管理与学术办公 (System, Academic & Utility Suite - 7 项)
| 技能标识 | 当前版本 | 核心能力与架构定位 | 入口文档 |
| :--- | :---: | :--- | :--- |
| **`invoice-audit-master`** | `1.14.2` | 高校发票审计、一凭证一项目合并、全量单源总账同步、数电票无损紧凑合页拼合与 11 列总账 | [SKILL.md](./invoice-audit-master/SKILL.md) |
| **`pc-maintenance-master`** | `2.6.0` | 系统体检、内存/WebView2/Chrome治理、PowerToys BOM、凭据分工、EventID 225 弹出与 Android ADB 排障 | [SKILL.md](./pc-maintenance-master/SKILL.md) |
| **`everything-search`** | `1.0.0` | voidtools Everything 本地全盘毫秒级极速检索与文件调阅 | [SKILL.md](./everything-search/SKILL.md) |
| **`zotero-assistant`** | `1.0.0` | Zotero 本地文献库只读检索、芯片 Datasheet 与学术元数据调阅 | [SKILL.md](./zotero-assistant/SKILL.md) |
| **`git-worklog-reporter`** | `1.0.0` | 本地 Git 提交提取与高管级研发日报/周报结构化撰写 | [SKILL.md](./git-worklog-reporter/SKILL.md) |
| **`divergent-search-guide`** | `1.0.0` | 启发式发散搜索、多维信息调研、社区实操穿透与时效交叉校验 | [SKILL.md](./divergent-search-guide/SKILL.md) |
| **`astro-site-ops`** | `1.0.0` | Astro 5 个人静态站研发与发布：Pagefind/Mermaid、Canvas 休闲区、Pages CMS、单仓库 PAT 与 Actions 验收 | [SKILL.md](./astro-site-ops/SKILL.md) |

### 3. 路由系统、VPS 代理与容灾网关 (Routing, VPS Proxy & Safety Gateway - 4 项)
| 技能标识 | 当前版本 | 核心能力与架构定位 | 入口文档 |
| :--- | :---: | :--- | :--- |
| **`routeros-network-master`** | `1.6.0` | MikroTik ROS v7.25+ 运维、大陆安全重评估与纵深收口、假卡卸载、Horizon、Suricata 热重载与 PoLP | [SKILL.md](./routeros-network-master/SKILL.md) |
| **`vps-proxy-ops`** | `1.4.0` | 云端 VPS 加固、CF mTLS 隐身、DPAPI 一键授权、双栈防送中、多端订阅隔离与 WebRTC/DNS 防泄漏 | [SKILL.md](./vps-proxy-ops/SKILL.md) |
| **`p2p-streaming-master`** | `1.1.0` | EasyTier 国内 Mesh 专网、Moonlight 4K 串流、Linux `+x`/RPC 守护与 230 发阶梯压测 | [SKILL.md](./p2p-streaming-master/SKILL.md) |
| **`google-sync-guard`** | `1.0.0` | 实时网络探针、断网熔断、离线写前日志（WAL）与唤醒重放网关 | [SKILL.md](./google-sync-guard/SKILL.md) |

### 4. 云原生大数据工程 (GCP Cloud & BigData Suite - 1 项合集)
| 技能标识 | 当前版本 | 整合吸收的原套件 | 核心能力与架构定位 | 入口文档 |
| :--- | :---: | :--- | :--- | :--- |
| **`gcp-bigdata-suite`** | `4.0.0` | `bigquery-master`<br>`gcs-storage-suite`<br>`gcp-airflow-composer-suite`<br>`gcp-data-engineering`<br>`gcp-governance-assets` | **GCP 云原生大数据全栈中枢**：BigQuery/BQML/BigFrames/GQL、GCS/gcsfuse/IAM、Composer/Airflow 2/3、dbt/Dataform/Dataflow/Spark/Bigtable 与 ADC 治理 | [SKILL.md](./gcp-bigdata-suite/SKILL.md) |

### 5. Agent 运行治理与元能力 (Governance & Meta-Skills Suite - 7 项)
| 技能标识 | 当前版本 | 整合吸收的原技能 | 核心能力与架构定位 | 入口文档 |
| :--- | :---: | :--- | :--- | :--- |
| **`skills-navigator`** | `1.14.0` | `skill-repair` | 技能总控台、24 技能多维扫描、机器门禁 `v2.2`（七重强校验含 `references/*.md` 死链扫描）与修复 | [SKILL.md](./skills-navigator/SKILL.md) |
| **`session-checkpoint-advisor`** | `1.5.0` | - | 0-Token 会话内省、二轮熔断、零常驻 SQLite FTS5 跨会话记忆检索与脱敏归档清理 | [SKILL.md](./session-checkpoint-advisor/SKILL.md) |
| **`workspace-ops-audit`** | `1.2.0` | - | 工作区全区扫描、活跃 Python 静检、Git 缺失 `blob`/`.pack` 修复、`git gc`、非 Git 目录无损整理与文档合并 | [SKILL.md](./workspace-ops-audit/SKILL.md) |
| **`engineering-debug-verify`** | `1.0.0` | - | 蒸馏自 `superpowers`：交付前五步实证门禁、四阶段根因追踪、约束块与双阶段审查 | [SKILL.md](./engineering-debug-verify/SKILL.md) |
| **`notebook-data-science`** | `2.0.0` | `ml-best-practices`<br>`notebook-guidance` | **数据科学与交互式笔记本规范**：机器学习建模评估范式与 Jupyter Notebook 规约 | [SKILL.md](./notebook-data-science/SKILL.md) |
| **`accidental-data-loss-prevention`** | `1.2.0` | - | 高危操作防御与 ARTEX 式 `command_guardrail.py` 三级预检（含 `systemctl reload caddy` 与 `profiles.yaml` 直写硬拒） | [SKILL.md](./accidental-data-loss-prevention/SKILL.md) |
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
   * `v4.1.0` ~ `v4.3.2` -> `invoice-audit-master v1.12.0 ~ v1.14.2`（`电子元件{型号}`、全量单源总账同步、支付宝 28 位订单号路由、数电票 `clean=False` + `bake(annots=True)` 红章固化与原件 0 修改红线）
   * `v4.4.0` -> `vps-proxy-ops v1.2.0` & `p2p-streaming-master v1.1.0`（吸收 Linux 端零 DNS 泄漏、美西同州指纹对齐、`.deb` 服务补装与 EasyTier `+x`/RPC 守护）
   * `v4.5.0` -> **139 场会话复盘与八大技能系统升级 + 七重门禁 `v2.1`**（VPS 原生 IPv6/WARP 防送中双栈分流与 CFPilot 全局脚本、ROS 扩容假卡 CID 卸载与 AdGuard 双栈分流、嘉立创 EDA A4 分区 `50 mil` 0-DRC、24V 同步 Buck 与 SMT 载流铜条/立创 BOM 核验、16GB 内存/Bitwarden 管道保护与 `EventID 225` 弹出取证、Git 缺失 `.pack` 修复及会话云端私密库脱敏归档轻量化）
   * `v4.6.0` -> **8 大开源 Agent 蒸馏**（新增 `engineering-debug-verify`、`session-checkpoint-advisor` 零常驻 SQLite FTS5、`accidental-data-loss-prevention` ARTEX 三级护栏、按需 `sculta-3d`）
   * `v4.7.0` -> **RoboMaster 开源架构 & FreeRTOS + STM32 硬规约蒸馏**（`embedded-stm32-rules v1.12.0` RTOS/RM 手册与静态审查扩展、`embedded-engineering-master v2.9.0`）
   * `v4.8.0` -> **12-20 ~ 12-30 22 场会话全景复盘 + 门禁 `v2.2` + `description` 瘦身**（新增 `astro-site-ops v1.0.0`，升级 `vps-proxy-ops`/`routeros-network-master`/`embedded-engineering-master`/`easyeda-api`/`pc-maintenance-master`/`workspace-ops-audit`/`accidental-data-loss-prevention`/`skills-navigator` 8 项技能，沉淀 CF mTLS、per-host DPAPI、大陆安全重评估、双主控体检与 EasyEDA 隐私边界）
3. **本地一键回看历史原版（零上下文消耗）**：
   ```bash
   git show v3.3.0:bigquery-master/SKILL.md
   git show v2.1.0-pre-slim:easyeda-api/SKILL.md
   ```
4. **GitHub Releases 自动发布**：[`.github/workflows/release.yml`](./.github/workflows/release.yml) 监听 `v*` 标签推送，自动打包发布至 [GitHub Releases](https://github.com/hejiarui001/AI_Skills/releases)。
