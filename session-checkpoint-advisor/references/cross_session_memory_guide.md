# Zero-Daemon Cross-Session Memory Guide (SQLite FTS5)

> 架构蒸馏自 `thedotmack/claude-mem` 的 **三层渐进式披露读路径 (`search -> timeline -> get`)**，去除了常驻 Bun worker 与向量服务，适配 16GB 内存与 Windows / Ubuntu 双系统。

---

## 1. 为何选零常驻 SQLite FTS5 而非整包安装 `claude-mem`

| 对比维度 | 原版 `claude-mem` | 本地 `session_memory_index.py` |
| :--- | :--- | :--- |
| **常驻内存开销** | Bun 后台 worker + 向量存储常驻 | **0 常驻进程**，按需执行即退出 |
| **IDE 兼容性** | 自动 Hook 主要针对独立 `agy` CLI | Windows / Ubuntu、`GUI` 与 `CLI` 通用 |
| **中文与编号检索** | 依赖外部 embedding / Chroma | `FTS5 unicode61` + CJK `LIKE` 混合兜底 |
| **敏感信息隔离** | 需额外配置拦截规则 | 写库前强过滤发票/`Internet/Messages` 并脱敏密钥/代理 URI/证件号 |
| **索引落盘位置** | `~/.claude-mem/claude-mem.db` | `~/.gemini/cache/session_memory/memory_fts.db`（Git 外） |

---

## 2. 三层渐进式披露读法（省 Token 核心）

1. **Tier-1 (`search`)**：仅返回 `id`、日期、领域、`~tokens` 估算与命中片段，避免把整份长对话塞进上下文。
2. **Tier-2 (`timeline`)**：围绕命中的 `#id` 展开前后 `±window` 条同时间轴文档，确认前后因果与版本演进。
3. **Tier-3 (`get`)**：仅在确定目标文档后，按 `--offset` 与 `--max-chars` 分片拉取脱敏正文。

---

## 3. 数据源与隐私脱敏规则

- **默认摄入源**：
  - `<workspace>/Daily_Communication/会话记录/Markdown_Transcripts/*.md`
  - `<workspace>/docs/*_SPEC.md`
  - `CROSS_SYSTEM_COMMUNICATION.md`（动态探测 `G:\Data\System_Conversation\` 或 `/media/secret/ZX1 512G/Data/System_Conversation/`）
  - 任意通过 `--extra-dir <DIR>` 传入的蒸馏归档仓（如 `OpenSource_Agent_Distillation_2026-12`）
- **硬跳过路径**：`比赛发票`、`报销`、`发票汇总`、`全物料凭证总汇`、`Internet/Messages`、`Raw_Sessions`、`tempmediaStorage`、`scratch`、`.venv`、`node_modules`、`browser_sandbox`。
- **入库前脱敏**：`PRIVATE KEY`、`AIza...`、`ghp_/github_pat_`、`sk-...`、`x-antigravity-csrf-token`、`vless/vmess/trojan/hy2/hysteria2/tuic/anytls://` URI、18 位身份证与 16–19 位银行卡号。

---

## 4. 重复蒸馏工作流

1. 新增会话归档或专题调研后，执行 `build --extra-dir <新归档目录>` 做 SHA-256 增量入库；
2. 用 `search "<关键词>"` 召回跨会话历史踩坑与决策；
3. 用 `export-digest --out <快照.md>` 输出按领域聚合的精简总账，作为下次集中蒸馏的输入基线。
