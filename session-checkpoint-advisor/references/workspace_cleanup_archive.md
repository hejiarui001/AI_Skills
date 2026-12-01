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
