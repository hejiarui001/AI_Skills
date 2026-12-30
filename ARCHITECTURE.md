# Antigravity Skills Architecture & Domain Partitioning
# 技能库顶层架构设计与领域分区规范 (v4.8.0)

> **架构设计准则**：
> 1. **物理层解耦（Physical Stability）**：底层技能维持单层目录物理结构（`skills/<name>/SKILL.md`），入口正文严格 `< 80` 行，详尽 SOP 与案例下沉至 `references/`，严禁单端绝对路径硬编码；
> 2. **逻辑层矩阵（5 大领域 24 项技能）**：严格通过 `skills-navigator/scripts/check_skills_status.py` (`DOMAINS`) 与 `verify_release_gate.py` (`v2.2`) 实施七重强校验（含 `references/*.md` 死链与根文档版本强对齐）；
> 3. **无损演进（Zero-Breaking Evolution）**：所有历史拆分技能与原版全文均通过 Git Tags（如 `v1.1.0`、`v2.1.0-pre-slim`、`v3.3.0`）永久封存。

---

## 一、 经典三段式版本号演进规范 (Semantic Versioning Specification)

所有技能严格在 `SKILL.md` 的 YAML frontmatter 中声明 `version: MAJOR.MINOR.PATCH`（且 `metadata.version` 若存在须保持一致）：

1. **`MAJOR`**（重大/破坏性变更或跨套件合并重构）：如 `gcp-bigdata-suite` (`4.0.0`)、`embedded-engineering-master` (`2.0.0`)、`notebook-data-science` (`2.0.0`)；
2. **`MINOR`**（向下兼容的功能/SOP 新增或跨平台升级）：如 `routeros-network-master` (`1.4.0`)、`invoice-audit-master` (`1.11.0`)、`vps-proxy-ops` (`1.1.0`)、`pc-maintenance-master` (`2.4.0`)；
3. **`PATCH`**（缺陷修复、路径清理、文档润色）：如 `1.0.0` -> `1.0.1`。

---

## 二、 五大专业领域分区矩阵 (24 项技能)

### 分区 01：嵌入式与硬件全栈工程 (`01_Embedded_Hardware` · 5 项)
* [`embedded-engineering-master`](./embedded-engineering-master/SKILL.md)：端到端软硬件编排、24V 同步 Buck/双主控 SPI 握手/IPEX 参考地、立创 BOM 核验、UCA/PIA/FreeRTOS、按需 `sculta` 3D 外壳与无 Office PDF 导出；
* [`embedded-stm32-rules`](./embedded-stm32-rules/SKILL.md)：STM32 工业编码军规、PIA/FreeRTOS 八大硬规约、RM `CANRegister`/MIT/DWT+PID 范式与静态门禁检查（含 RTOS/C++ 扫描）；
* [`cortex-m-pyocd`](./cortex-m-pyocd/SKILL.md)：ARM Cortex-M 硬件调试与 pyOCD 固件烧录；
* [`industrial-serial-agent`](./industrial-serial-agent/SKILL.md)：工业级串口（含蓝牙过滤）与 VOFA+ 遥测通道；
* [`easyeda-api`](./easyeda-api/SKILL.md)：嘉立创 EDA Pro A4 分区原理图、50 mil 严格 0-DRC、多团队隐私边界与全板网表电气体检。

### 分区 02：系统管理与学术办公 (`02_System_Academic` · 7 项)
* [`everything-search`](./everything-search/SKILL.md)：基于 voidtools Everything 的本地全盘秒级检索；
* [`pc-maintenance-master`](./pc-maintenance-master/SKILL.md)：40 款兵器库、16GB 内存/WebView2/Chrome 治理、PowerToys UTF-8 BOM、Bitwarden/DPAPI 凭据分工、`EventID 225` 弹出与 Android ADB 排障；
* [`zotero-assistant`](./zotero-assistant/SKILL.md)：本地 Zotero 论文文献与芯片 Datasheet 只读索引；
* [`invoice-audit-master`](./invoice-audit-master/SKILL.md)：高校竞赛发票审计、一凭证一项目、数电票 `bake()` 红章无损拼合、全量单源总账与 11 列总账；
* [`git-worklog-reporter`](./git-worklog-reporter/SKILL.md)：本地 Git 提交提取与高管级研发日报/周报生成；
* [`divergent-search-guide`](./divergent-search-guide/SKILL.md)：启发式发散搜索与多维社区实操调研导航；
* [`astro-site-ops`](./astro-site-ops/SKILL.md)：Astro 5 个人静态站研发与发布（Pagefind/Mermaid、Canvas 休闲区、Pages CMS、单仓库 Fine-Grained PAT 原地发帖与 GitHub Actions 验收）。

### 分区 03：路由、VPS 代理与云端网关 (`03_Cloud_Sync_Gateway` · 4 项)
* [`routeros-network-master`](./routeros-network-master/SKILL.md)：RouterOS v7.25+ 运维、`192.168.8.x` 命脉防护、大陆安全重评估与纵深收口、扩容假卡卸载、Horizon 隔离、Suricata 热重载与 PoLP；
* [`vps-proxy-ops`](./vps-proxy-ops/SKILL.md)：云端 VPS 加固、CF mTLS 隐身、per-host DPAPI 一键授权、双栈防送中、多端订阅隔离与 WebRTC/DNS 防泄漏；
* [`p2p-streaming-master`](./p2p-streaming-master/SKILL.md)：EasyTier 国内高速 Mesh 专网、Moonlight/Sunshine 4K 串流与 230 发压测；
* [`google-sync-guard`](./google-sync-guard/SKILL.md)：实时代理探针、离线 WAL 缓存、断网熔断与唤醒重放网关。

### 分区 04：云原生大数据工程 (`04_GCP_Data_Cloud` · 1 项合集)
* [`gcp-bigdata-suite`](./gcp-bigdata-suite/SKILL.md)：统一整合原 BigQuery、GCS/gcsfuse、Composer/Airflow 2/3、dbt/Dataform/Dataflow/Spark/Bigtable 与 GCP ADC 治理五大套件（子域全文与脚本按目录保留于 `references/` 与 `scripts/`）。

### 分区 05：Agent 运行治理与元能力 (`05_Governance_Meta` · 7 项)
* [`skills-navigator`](./skills-navigator/SKILL.md)：技能总控台、24 项技能健康巡检、上游更新、清单修复与 `verify_release_gate.py` (`v2.2` 七重强门禁，含 `references/*.md` 死链扫描)；
* [`session-checkpoint-advisor`](./session-checkpoint-advisor/SKILL.md)：0-Token 本地会话内省、二轮熔断、零常驻 SQLite FTS5 跨会话记忆索引与脱敏归档轻量化清理；
* [`workspace-ops-audit`](./workspace-ops-audit/SKILL.md)：工作区全区扫描、活跃 Python 静检、Git 缺失 `blob`/`.pack` 修复、`git gc` 瘦身、非 Git 目录无损整理与权威文档合并；
* [`engineering-debug-verify`](./engineering-debug-verify/SKILL.md)：蒸馏自 `obra/superpowers`，固化五步实证交付门禁、四阶段根因追踪、`Global Constraints` 约束块与双阶段审查；
* [`notebook-data-science`](./notebook-data-science/SKILL.md)：机器学习建模评估与 Jupyter Notebook 交互式分析规约；
* [`accidental-data-loss-prevention`](./accidental-data-loss-prevention/SKILL.md)：高危操作防御与 ARTEX 式 `command_guardrail.py` 三级命令预检（`DENY_HARD` 含 `systemctl reload caddy` 与运行中 Clash Verge `profiles.yaml` 直写拦截 / `REQUIRE_APPROVAL` / `ALLOW`）；
* [`managing-python-dependencies`](./managing-python-dependencies/SKILL.md)：Python 虚拟环境（uv/Poetry/Pipenv/Conda/venv）隔离防污染守则。
