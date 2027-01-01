---
name: session-checkpoint-advisor
version: 1.5.1
description: "会话回退与跨会话记忆：0-Token内省、二轮熔断、FTS5检索与脱敏归档清理。Trigger on: 回退, 会话太长, 重开会话, 清理对话, 归档会话, 历史记忆, rewind, checkpoint。"
license: Apache-2.0
metadata:
  version: v1.5.1
  author: Antigravity
---

# Session Checkpoint & Rewind Advisor (v1.5.1)

实现 **“0 Token 本地会话内省 + 二轮空转主动熔断 + 零常驻跨会话 FTS5 记忆 + 免探核准接力”** 闭环。

> **职责边界**：`meta_skill` (`ms`) 负责技能资产索引与跨端分发；本技能专注 Antigravity 会话回退与跨会话 FTS5 记忆检索。

---

## 1. 回退内省四步闭环 (Rewind SOP)

1. **零 Token 本地内省**（先提示：回退仅清模型记忆，本地代码/容器/固件 100% 留存）：
   - `python -B ~/.gemini/config/skills/session-checkpoint-advisor/scripts/analyze_checkpoint.py`（Win 用 `$env:USERPROFILE\.gemini\config\skills\...`）
2. **锚点定位与二轮熔断**：引用 `Txx [HH:MM]: "原话..."` 指示回退锚点；连续 `>= 2` 轮无效试错立即熔断。
3. **双维门禁**：确认已落盘文件与 `docs/*_SPEC.md`、`git stash save "pre-rewind"`、留意后台 task 会被中止、确认 `7897` 代理活跃。
4. **免探接力 Prompt**：含 Git 状态时间戳印章、SSOT 文档指针、脱敏外部凭据指针、死路黑名单与唯一目标。

---

## 2. 删前批量提炼、云端私密库脱敏归档与本地轻量化

严格区分 **UI 归档 (`archived=true`，仍占磁盘)** 与 **物理删除 (`DeleteConversation` + 清理 `brain/<id>`)**：
1. 运行 `scripts/summarize_workspace_sessions.py` 比对 `git status` / `TASK.md` 缺口；
2. 运行工作区 `Tools/export_conversations.py`（跳过 `scratch/.venv`/`tempmediaStorage`/敏感报销 PDF，脱敏校验后推 `Markdown_Transcripts/*.md`）；
3. 联动 `accidental-data-loss-prevention` 列清拟删/拟留与预计释放 MB，获显式授权后再删；
4. 按需交付免探接力 Prompt。

---

## 3. 零常驻跨会话记忆索引 (SQLite FTS5 渐进式披露)

蒸馏自 `claude-mem` 的 `search -> timeline -> get` 三层读路径，**0 常驻后台进程**、DB 隔离于 `~/.gemini/cache/session_memory/memory_fts.db`：
```bash
# 增量构建（自动脱敏并跳过发票与 Internet/Messages）
python -B ~/.gemini/config/skills/session-checkpoint-advisor/scripts/session_memory_index.py build --extra-dir "<归档目录>"
# Tier-1 检索 / Tier-2 时间轴 / Tier-3 分片正文 / 导出蒸馏快照
python -B ~/.gemini/config/skills/session-checkpoint-advisor/scripts/session_memory_index.py search "<关键词>" --limit 10
python -B ~/.gemini/config/skills/session-checkpoint-advisor/scripts/session_memory_index.py timeline <doc_id> --window 3
python -B ~/.gemini/config/skills/session-checkpoint-advisor/scripts/session_memory_index.py get <doc_id> --max-chars 3000
python -B ~/.gemini/config/skills/session-checkpoint-advisor/scripts/session_memory_index.py export-digest --out "<snapshot.md>"
```

---

## 4. 深度参考实战库

* 📘 **跨会话 FTS5 记忆架构与重蒸馏指南**：[`references/cross_session_memory_guide.md`](references/cross_session_memory_guide.md)
* 📘 **实战暗坑与 9 大认知铁律**：[`references/ground_truth_lessons.md`](references/ground_truth_lessons.md)
* 📘 **决策树与场景对照表**：[`references/checkpoint_decision_tree.md`](references/checkpoint_decision_tree.md)
* 📘 **破局重生 Prompt 模板库**：[`references/prompt_templates.md`](references/prompt_templates.md)
* 📘 **删会话前批量提炼归档 SOP**：[`references/workspace_cleanup_archive.md`](references/workspace_cleanup_archive.md)
