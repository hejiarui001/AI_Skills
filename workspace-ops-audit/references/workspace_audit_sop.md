# 工作区全区治理细则与分域隔离边界 (Workspace Audit SOP)

## 1. 分域治理特殊红线

| 目标工作区 / 子域 | 核心结构规范 | 严禁越界红线 |
| :--- | :--- | :--- |
| **`01_Embedded_Hardware`** | 遵循 `Firmware/`、`Host/`、`Tools/Firmware/`、`docs/` 四权分立；`docs/HARDWARE_SPEC.md` 与 `SOFTWARE_SPEC.md` 为单一权威 | 禁止保留重复的 `archive_backup` 多重 `_checkpoints` 副本；清理 MDK 冗余前核对 CMake/Keil 双构建链路 |
| **`02_Finance_Life`** | 保留 `比赛发票/` 与 `scratch/archived_data/` 归档边界，核对 `README.md` / `TASK.md` | **绝对零 Git 纳管**，严禁 `git add` 发票、截图或明细表；严禁误删原赛季凭证或 `打印资料/` |
| **`05_Network_Development`** | 子域脚本精简，权威规范收敛至根目录 `docs/`（`ROUTEROS_OPS_SPEC.md`、`PROXY_SWITCHER_SPEC.md`、`P2P_STREAMING_SPEC.md`、`VPS_OPS_SPEC.md`） | 巡检日志与日报强制外置至 `E:\Internet\Messages\`，严禁落入工作区；变更路由脚本前必留 `verify_remote_safety.py` |
| **`04_System_Automation`** | `_output/` 仅保留最新健康报告与周报/里程碑，清理过期单日诊断快照 | 检查 `.stignore` 对 `.git`、`.system_bus`、`*.sync-conflict-*` 与发票目录的隔离有效性 |

---

## 2. 文档合理合并与脚本去重准则

1. **文档合并四步法**：
   - 盘点目标域全部 `.md` 文件的修改时间与主题重叠度；
   - 将零散优化总结（如 `optimization_phase_*_summary.md`）或子目录 `docs/*.md` 的有效结论并入模块根权威 `docs/<MODULE>_SPEC.md`；
   - 删除被吸收的碎片文件与空 `docs/` 嵌套目录；
   - 子模块 `README.md` 仅保留“目录职责 + 启动命令 + 指向根 `docs/` 的链接”。
2. **脚本分类与清理准则**：
   - 将散落脚本区分为：`常驻运维/入口脚本`（保留）、`被引用工具模块`（保留）、`一次性迁移/排查脚本`（归档至 `scratch/archived_data/` 或经用户确认删除）；
   - 删除任何 `Tools/` 包装脚本或 `.bat`/`.sh` 前，必须全区 `rg` 检索引用关系，确保不破坏现有快捷方式或定时任务。

---

## 3. 交付自洁检查清单 (DoD)

- [ ] 全量活跃 `.py`/`.pyw` 内存 `compile()` 0 错误；
- [ ] 全区（不含 `.venv`/`.git`）`__pycache__`、`.tmp`、`.log`、`*.sync-conflict-*`、`~$*` 数量为 0；
- [ ] 无向 `Desktop` / `~/桌面` 写入文件或快捷方式的未授权脚本；
- [ ] `README.md` 与 `TASK.md` 更新日期、资产体量及脚本清单与磁盘实态 100% 一致。
