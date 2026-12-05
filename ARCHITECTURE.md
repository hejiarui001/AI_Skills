# Antigravity Skills Architecture & Domain Partitioning
# 技能库顶层架构设计与领域分区规范 (v4.0.0)

> **架构设计准则**：
> 1. **物理层解耦（Physical Stability）**：底层技能维持单层目录物理结构（`skills/<name>/SKILL.md`），入口正文严格 `< 80` 行，详尽 SOP 与案例下沉至 `references/`，严禁单端绝对路径硬编码；
> 2. **逻辑层矩阵（5 大领域 22 项技能）**：严格通过 `skills-navigator/scripts/check_skills_status.py` (`DOMAINS`) 与 `verify_release_gate.py` (`v2.0`) 实施四方一致强校验；
> 3. **无损演进（Zero-Breaking Evolution）**：所有历史拆分技能与原版全文均通过 Git Tags（如 `v1.1.0`、`v2.1.0-pre-slim`、`v3.3.0`）永久封存。

---

## 一、 经典三段式版本号演进规范 (Semantic Versioning Specification)

所有技能严格在 `SKILL.md` 的 YAML frontmatter 中声明 `version: MAJOR.MINOR.PATCH`（且 `metadata.version` 若存在须保持一致）：

1. **`MAJOR`**（重大/破坏性变更或跨套件合并重构）：如 `gcp-bigdata-suite` (`4.0.0`)、`embedded-engineering-master` (`2.0.0`)、`notebook-data-science` (`2.0.0`)；
2. **`MINOR`**（向下兼容的功能/SOP 新增或跨平台升级）：如 `routeros-network-master` (`1.4.0`)、`invoice-audit-master` (`1.11.0`)、`vps-proxy-ops` (`1.1.0`)、`pc-maintenance-master` (`2.4.0`)；
3. **`PATCH`**（缺陷修复、路径清理、文档润色）：如 `1.0.0` -> `1.0.1`。

---

## 二、 五大专业领域分区矩阵 (22 项技能)

### 分区 01：嵌入式与硬件全栈工程 (`01_Embedded_Hardware` · 5 项)
* [`embedded-engineering-master`](./embedded-engineering-master/SKILL.md)：端到端软硬件闭环编排、UCA/PIA 架构、MP2672A/CAN 开关选型与无 Office PDF 导出；
* [`embedded-stm32-rules`](./embedded-stm32-rules/SKILL.md)：STM32 工业编码军规、PIA 四层架构与静态门禁检查；
* [`cortex-m-pyocd`](./cortex-m-pyocd/SKILL.md)：ARM Cortex-M 硬件调试与 pyOCD 固件烧录；
* [`industrial-serial-agent`](./industrial-serial-agent/SKILL.md)：工业级串口（含蓝牙过滤）与 VOFA+ 遥测通道；
* [`easyeda-api`](./easyeda-api/SKILL.md)：嘉立创 EDA Pro 原理图、PCB 与封装自动化协同。

### 分区 02：系统管理与学术办公 (`02_System_Academic` · 6 项)
* [`everything-search`](./everything-search/SKILL.md)：基于 voidtools Everything 的本地全盘秒级检索；
* [`pc-maintenance-master`](./pc-maintenance-master/SKILL.md)：40 款运维兵器库、双系统租约交接、重装指南备份、同步冲突扫雷与多进程强杀；
* [`zotero-assistant`](./zotero-assistant/SKILL.md)：本地 Zotero 论文文献与芯片 Datasheet 只读索引；
* [`invoice-audit-master`](./invoice-audit-master/SKILL.md)：高校竞赛发票审计、27 赛季支付时间命名、立创同日明细表、凑单与 11 列总账；
* [`git-worklog-reporter`](./git-worklog-reporter/SKILL.md)：本地 Git 提交提取与高管级研发日报/周报生成；
* [`divergent-search-guide`](./divergent-search-guide/SKILL.md)：启发式发散搜索与多维社区实操调研导航。

### 分区 03：路由、VPS 代理与云端网关 (`03_Cloud_Sync_Gateway` · 4 项)
* [`routeros-network-master`](./routeros-network-master/SKILL.md)：RouterOS v7 运维、`192.168.8.x` 命脉防护、Bridge Horizon 隔离、WAN 审计、M710q Suricata IPS 联动与 PoLP；
* [`vps-proxy-ops`](./vps-proxy-ops/SKILL.md)：云端 VPS 安全加固、非 root `sing-box` REALITY 围栏、Mihomo 链式优选、`ProxyJump` 巡检与 DNS 防泄漏；
* [`p2p-streaming-master`](./p2p-streaming-master/SKILL.md)：EasyTier 国内高速 Mesh 专网、Moonlight/Sunshine 4K 串流与 230 发压测；
* [`google-sync-guard`](./google-sync-guard/SKILL.md)：实时代理探针、离线 WAL 缓存、断网熔断与唤醒重放网关。

### 分区 04：云原生大数据工程 (`04_GCP_Data_Cloud` · 1 项合集)
* [`gcp-bigdata-suite`](./gcp-bigdata-suite/SKILL.md)：统一整合原 BigQuery、GCS/gcsfuse、Composer/Airflow 2/3、dbt/Dataform/Dataflow/Spark/Bigtable 与 GCP ADC 治理五大套件（子域全文与脚本按目录保留于 `references/` 与 `scripts/`）。

### 分区 05：Agent 运行治理与元能力 (`05_Governance_Meta` · 6 项)
* [`skills-navigator`](./skills-navigator/SKILL.md)：技能总控台、22 项技能健康巡检、上游更新、清单修复与 `verify_release_gate.py` (`v2.0`)；
* [`session-checkpoint-advisor`](./session-checkpoint-advisor/SKILL.md)：0-Token 本地会话内省、精确锚点、二轮熔断、删前跨会话批量提炼与免探接力；
* [`workspace-ops-audit`](./workspace-ops-audit/SKILL.md)：工作区全区扫描、活跃 Python 编译静检、桌面违规拦截、`.venv/dist` 脱水、权威文档合并与看板对齐；
* [`notebook-data-science`](./notebook-data-science/SKILL.md)：机器学习建模评估与 Jupyter Notebook 交互式分析规约；
* [`accidental-data-loss-prevention`](./accidental-data-loss-prevention/SKILL.md)：高危破坏性操作（DROP / RM / DELETE）强制拦截确认；
* [`managing-python-dependencies`](./managing-python-dependencies/SKILL.md)：Python 虚拟环境（uv/Poetry/Pipenv/Conda/venv）隔离防污染守则。
