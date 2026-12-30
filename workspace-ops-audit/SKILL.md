---
name: workspace-ops-audit
version: 1.2.0
description: "工作区全区扫描与治理：体量/Python静检、Git缺失blob/pack修复、非Git整理与看板对齐。Trigger on: 全区扫描, 整理文件夹, 文档合并, 无用脚本清理, 工作区审计, git fsck。"
license: Apache-2.0
metadata:
  version: v1.2.0
  author: Antigravity
---

# 工作区全区扫描与资产治理 (Workspace Ops & Audit) v1.2

沉淀自 20 场全区扫描与工程整理实战，固化 **“体量盘点 → 静态编译与违规拦截 → 体积脱水确认 → 权威文档合并 → 看板自洁终验”** 五步闭环 SOP。

---

## 1. 五步标准治理流水线

1. **全区体量与资产扫描**：
   * **Linux**: `python ~/.gemini/config/skills/workspace-ops-audit/scripts/audit_workspace.py --path .`
   * **Windows**: `python "$env:USERPROFILE\.gemini\config\skills\workspace-ops-audit\scripts\audit_workspace.py" --path .`
   * 统计顶层子域体积、文件数与活跃脚本分布（自动跳过 `.git`/`.venv`/`node_modules` 内部细节扫描）。
2. **静态质量与红线排查**：
   * **Python 全量静检**：对活跃 `.py`/`.pyw` 执行内存 `compile()` 校验，要求 **0 语法错误**；
   * **桌面零入侵排查**：扫描一键生成 `.lnk`/`.desktop` 至系统桌面的违规脚本并清理（入口统一收敛至工程 `Tools/`/`Host/`）；
   * **脏污缓存清零**：清理散落的 `__pycache__`、`.tmp`、`.log`、`.bak`、`*.sync-conflict-*`、`~$*` 与残留 `index.lock`。
3. **体积脱水候选清单（先列清单后确认 & 上位机启动防护）**：
   * 识别废弃或可重建的 `.venv`、`dist/`、`build/`、重复 `_checkpoints` 及过期当日快照；
   * **严禁擅自删除**：必须列出各候选路径与占用体积，经用户确认后再执行删除；脱水双击型 PyQt5/GUI 上位机 `Host_App/.venv` 前，必须核验 `run_app.bat`/`.pyw` 是否具备自动环境回退或提示（防 `pythonw.exe` 缺库静默闪退），并绝对绕开财务发票隐私目录与在用运行环境。
4. **`docs/` 单一权威文档合并 (SSOT Consolidation)**：
   * 消除嵌套子目录 `docs/` 与历史过程补丁文档，将增量架构并入根权威 `docs/*_SPEC.md`；
   * 各子域 `README.md` 轻量化，统一回锚至根 `docs/` 与 `TASK.md`。
5. **看板原子更新、Git 对象库健检与 DoD 终验**：
   * 同步更新根目录及各域 `README.md`、`TASK.md` 与 `WORKSPACE_INDEX.md`；
   * 再次核验零缓存残留及 `.gitignore`/`.stignore` 完好；若遇 `.git/objects/pack/*.pack` 或历史 `blob` 缺失（`unable to read <sha>`），严禁重置工作树，通过仓外显式传代理 `clone --bare` 补齐缺失对象并执行 `git gc` 瘦身；清理过期 `0` 字节 `.git/index.lock`；对外部非 Git 目录（如 `E:\Internet`）执行“零删数据 + 顶层收敛 + 根 `README.md` 索引”无损整理。

---

## 2. 深度参考手册

* 📘 **全区治理细则与分域隔离边界**：查阅 [`references/workspace_audit_sop.md`](references/workspace_audit_sop.md)。
