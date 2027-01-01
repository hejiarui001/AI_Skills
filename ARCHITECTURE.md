# Antigravity Skills Architecture & Domain Partitioning
# 技能库顶层架构设计与领域分区规范 (v5.0.0)

> **架构设计准则**：
> 1. **唯一权威源 + `meta_skill` 控制面**：`~/.gemini/config/skills/` 为唯一人工维护的 `SKILL.md` 权威源（SSOT），由 `meta_skill` (`ms` v0.4.1，Windows 暂锁定 `v0.4.1` 规避 `v0.4.2` `publication.rs` 只读 `sync_all` `os error 5` 回归) 负责全局 SQLite + Git 索引、混合检索与跨端按需分发（默认零常驻 MCP）；
> 2. **物理层解耦（Physical Stability）**：底层技能维持单层目录物理结构（`skills/<name>/SKILL.md`），入口正文严格 `< 80` 行，详尽 SOP 下沉至 `references/`，严禁单端绝对路径硬编码；
> 3. **逻辑层矩阵（4 大领域 20 项活跃技能 + 2 项冷库）**：严格通过 `skills-navigator/scripts/check_skills_status.py` (`DOMAINS`) 与 `verify_release_gate.py` (`v2.3.0`) 实施七重强校验；
> 4. **无损演进（Zero-Breaking Evolution）**：历史删除/冷库与原版全文均永久封存于 Git Tags（`v2.1.0-pre-slim`、`v3.3.0`、`v4.8.0`），冷库技能置于 `E:\Tools\Cold_Skills\`（零常驻 Token）。

---

## 一、 经典三段式版本号演进规范 (Semantic Versioning Specification)

所有技能严格在 `SKILL.md` 的 YAML frontmatter 中声明 `version: MAJOR.MINOR.PATCH`（且 `metadata.version` 若存在须保持一致）：

1. **`MAJOR`**（重大/破坏性变更或控制面重构）：如 `skills-navigator` (`2.0.0`)、`embedded-engineering-master` (`2.0.0`)；
2. **`MINOR`**（向下兼容的功能/SOP 新增或规则融合）：如 `accidental-data-loss-prevention` (`1.3.0`)、`engineering-debug-verify` (`1.1.0`)、`managing-python-dependencies` (`1.2.0`)；
3. **`PATCH`**（缺陷修复、路径清理、边界说明微调）：如 `session-checkpoint-advisor` (`1.5.1`)。

---

## 二、 四大专业领域分区矩阵 (20 项活跃技能)

### 分区 01：嵌入式与硬件全栈工程 (`01_Embedded_Hardware` · 5 项)
* [`embedded-engineering-master`](./embedded-engineering-master/SKILL.md)：端到端软硬件编排、24V 同步 Buck/双主控 SPI 握手/IPEX 参考地、立创 BOM 核验、UCA/PIA/FreeRTOS、按需 `sculta` 3D 外壳与无 Office PDF 导出；
* [`embedded-stm32-rules`](./embedded-stm32-rules/SKILL.md)：STM32 工业编码军规、PIA/FreeRTOS 八大硬规约、RM `CANRegister`/MIT/DWT+PID 范式与静态门禁检查；
* [`cortex-m-pyocd`](./cortex-m-pyocd/SKILL.md)：ARM Cortex-M 硬件调试与 pyOCD 固件烧录；
* [`industrial-serial-agent`](./industrial-serial-agent/SKILL.md)：工业级串口（含蓝牙过滤）与 VOFA+ 遥测通道；
* [`easyeda-api`](./easyeda-api/SKILL.md)：嘉立创 EDA Pro A4 分区原理图、50 mil 严格 0-DRC、多团队隐私边界与全板网表电气体检。

### 分区 02：系统管理与学术办公 (`02_System_Academic` · 5 项)
* [`everything-search`](./everything-search/SKILL.md)：基于 voidtools Everything 的本地全盘秒级检索；
* [`pc-maintenance-master`](./pc-maintenance-master/SKILL.md)：40 款兵器库、16GB 内存/WebView2/Chrome 治理、PowerToys UTF-8 BOM、Bitwarden/DPAPI 凭据分工、`EventID 225` 弹出与 Android ADB 排障；
* [`zotero-assistant`](./zotero-assistant/SKILL.md)：本地 Zotero 论文文献与芯片 Datasheet 只读索引；
* [`invoice-audit-master`](./invoice-audit-master/SKILL.md)：高校竞赛发票审计、一凭证一项目、数电票 `bake()` 红章无损拼合、全量单源总账与 11 列总账（独立封闭业务资产）；
* [`astro-site-ops`](./astro-site-ops/SKILL.md)：Astro 5 个人静态站研发与发布（Pagefind/Mermaid、Canvas 休闲区、Pages CMS、单仓库 Fine-Grained PAT 原地发帖与 GitHub Actions 验收）。

### 分区 03：路由、VPS 代理与组网 (`03_Cloud_Sync_Gateway` · 3 项)
* [`routeros-network-master`](./routeros-network-master/SKILL.md)：RouterOS v7.25+ 运维、`192.168.8.x` 命脉防护、大陆安全重评估与纵深收口、扩容假卡卸载、Horizon 隔离、Suricata 热重载与 PoLP；
* [`vps-proxy-ops`](./vps-proxy-ops/SKILL.md)：云端 VPS 加固、CF mTLS 隐身、per-host DPAPI 一键授权、双栈防送中、多端订阅隔离与 WebRTC/DNS 防泄漏；
* [`p2p-streaming-master`](./p2p-streaming-master/SKILL.md)：EasyTier 国内高速 Mesh 专网、Moonlight/Sunshine 4K 串流与 230 发压测。

### 分区 04：Agent 运行治理与元能力 (`04_Governance_Meta` · 7 项)
* [`skills-navigator`](./skills-navigator/SKILL.md)：联动 `meta_skill` (`ms`) 控制面、发布门禁 `verify_release_gate.py` (`v2.3.0`)、健康巡检与修复；
* [`session-checkpoint-advisor`](./session-checkpoint-advisor/SKILL.md)：0-Token 本地会话内省、二轮熔断、零常驻 SQLite FTS5 跨会话记忆索引与脱敏归档轻量化清理；
* [`workspace-ops-audit`](./workspace-ops-audit/SKILL.md)：工作区全区扫描、活跃 Python 静检、Git 缺失 `blob`/`.pack` 修复、`git gc` 瘦身、非 Git 目录无损整理与权威文档合并；
* [`engineering-debug-verify`](./engineering-debug-verify/SKILL.md)：蒸馏自 `superpowers` + `ECC` 审查/安全清单：五步实证交付门禁、四阶段根因追踪、约束块与双阶段审查；
* [`accidental-data-loss-prevention`](./accidental-data-loss-prevention/SKILL.md)：高危操作防御与 ARTEX+ECC `command_guardrail.py` (`v1.2.0`) 三级预检（含密钥字面量硬拒、`--no-verify` 审批与 AgentShield 只读审计）；
* [`managing-python-dependencies`](./managing-python-dependencies/SKILL.md)：Python 虚拟环境隔离、`uv` 解释器显式钉死（`--python 3.12`）与防全局污染守则；
* [`graphify`](./graphify/SKILL.md)：Tree-sitter 本地静态代码知识图谱（`<80L` 精炼入口，原版全文下沉 `references/`）。

---

## 三、 冷库归档与历史移除说明

* **零常驻冷库（`E:\Tools\Cold_Skills\`）**：`gcp-bigdata-suite`、`google-sync-guard`（按需 `ms index` 检索，平时 0 Token）。
* **直接删除（历史快照在 Git Tag `v4.8.0`）**：`notebook-data-science`、`divergent-search-guide`、`git-worklog-reporter`（及 `~/.claude/skills/easyeda-api` 重复副本）。
