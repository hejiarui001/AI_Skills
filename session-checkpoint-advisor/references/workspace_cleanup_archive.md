# 删会话前全区批量提炼与归档 SOP (Pre-Delete Batch Digest)

当用户准备批量清理或删除当前工作区（文件夹）下的历史对话时，必须执行以下四步闭环，确保**核心演进脉络、未落盘文档与后续断点完全不丢失**：

## 1. 一键零 Token 批量提炼
运行跨会话提炼脚本，自动拉取当前 `projectId` 下的全部历史会话并抽取首问/末问/终态结论（跳过工具调用噪音）：
- **Windows**: `python "$env:USERPROFILE\.gemini\config\skills\session-checkpoint-advisor\scripts\summarize_workspace_sessions.py"`
- **Linux**: `python3 ~/.gemini/config/skills/session-checkpoint-advisor/scripts/summarize_workspace_sessions.py`

## 2. 物理资产与文档缺口交叉比对
将脚本输出与工作区现状交叉核对，重点排查 3 类缺口：
1. **Git 未提交变更**：`git status --short` 中新增或修改但未提交的模块/脚本；
2. **看板滞后**：`TASK.md` / `README.md` 的更新时间是否早于最新会话日期，是否漏记新子域或关键变更；
3. **跨会话挂起项**：用户明确说出“先不管了/下次再测”的未闭环事项。

## 3. 补全落盘与定心丸确认
- 向用户输出「**历史会话演进总表 + 3 项状态缺口**」，并主动询问是否先补全 `TASK.md` 再删除；
- 明确告知用户：删除 IDE 对话仅清理对话记录，本地工作区代码、外部私有目录（如 `E:\Internet\Messages\`）与远端配置 **100% 保留**。

## 4. 交付免探接力 Prompt
输出一段包含「工作区路径 + 各模块当前基线 + 外部私有目录 + 待续接方向」的紧凑 Prompt，供用户删完旧会话后在新会话中直接粘贴续接。

---

## 5. 云端私密库脱敏归档与本地 `brain/` 轻量化清理 SOP (v1.4 新增)

### 5.1 归档 (`Archive`) vs 删除 (`Delete`) 物理边界
- **IDE 归档 (`UpdateConversation` `archived: true`)**：仅从左侧默认列表隐藏，可逆恢复，但 **`~/.gemini/antigravity/brain/<id>` 原始目录仍 100% 占用本地磁盘**（含数百 MB 的临时 `.venv`、渲染 PNG 或预览 PDF）。
- **本地轻量化 (`DeleteConversation` + 孤儿 `brain/` 清理)**：先将人类可读对话轨迹持久化至云端私密 Git 库，再永久释放本地 `brain/` 数百 MB 存储。

### 5.2 先归档云端私密库、后选择性删除三铁律
1. **防巨型脏污与财务隐私越界**：运行 `Tools/export_conversations.py` 前，确认同步器已排除 `tempmediaStorage`、`scratch/.venv`、`.onnx`/`.dll` 及任何财务报销合成 PDF（`Raw_Sessions/` 由 `.gitignore` 严格排除，不入 Git）；
2. **Markdown 长卷脱敏断言**：推送 `Daily_Communication/会话记录/Markdown_Transcripts/*.md` 至私密库前，扫描确认无明文 SSH/sudo 密码、API Token，且 `02_Finance_Life/比赛发票/` 实体文件 `0` 追踪；
3. **分级勾选与不可逆确认门禁**：
   - **优先清理候选**：已归档至 Markdown 的巨型附件/临时环境会话（`>10MB`）、历史已同步旧会话、单轮 `git status` 巡检、未填目标的空接力桩与已结课作业会话；
   - **默认保留基线**：当前正在执行的会话（`ANTIGRAVITY_CONVERSATION_ID`）+ 各在研活跃域最新 1 场里程碑会话；
   - **强制人工审批**：输出精确的「拟删清单（ID / 标题 / 释放体积）+ 保留清单」，经用户明确批准后再调用 `ConversationService/DeleteConversation` 并清理未被 API 回收的残留 `brain/<id>` 文件夹。
