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

---

## 4. Git 对象库缺失 `.pack` 无损恢复与 GUI 上位机脱水防护 (v1.1 新增)

1. **`.git/objects/pack/*.pack` 丢失无损修复规约**：
   - **症状**：工作区文件完好，但 `git commit` / `git status` 报错 `unable to read <sha>`，`objects/pack/` 下仅余 `.idx`/`.rev` 而缺失 `.pack` 数据包。
   - **标准无损恢复（不触碰未提交工作树文件）**：
     1. 运行 `git fsck` 确认缺失范围并 `git ls-remote origin` 核验远端分支可达；
     2. 在仓外临时目录执行裸克隆（**关键：仓内 `.git/config` 的 `http.proxy` 不会自动继承到仓外命令，必须显式附带 `-c http.proxy=http://127.0.0.1:7897`**）：
        `git -c http.proxy=http://127.0.0.1:7897 clone --bare <remote_url> <temp_bare_dir>`
     3. 将裸仓 `objects/pack/*.{pack,idx}` 补拷回工作区 `.git/objects/pack/`，清理失效 `multi-pack-index`（如有），复跑 `git fsck` 通过后正常提交并删除临时裸仓。
2. **双击型 GUI 上位机 (`.pyw` / `run_app.bat`) `.venv` 脱水防闪退门禁**：
   - 对 `01_Embedded_Hardware` 或 `05_Network_Development` 下的 GUI 应用执行 `.venv` 体积脱水前，须核查其 `.bat` 启动器（须为 `CRLF` 且无括号内 `::` 中文注释）是否显式依赖该 `.venv`：由于 `pythonw.exe` 无控制台，缺少 `PyQt5`/`python-can` 等第三方包会在首行 `import` 静默退出（用户体感“双击无反应”），脱水后须在 `TASK.md`/`README.md` 标明使用前重建 `.venv` 指引或在 `.bat` 保留缺环境弹窗提示。

---

## 5. Git 缺失 blob 定向修复、`git gc` 瘦身与外部非 Git 目录无损整理 (v1.2 新增)
1. **缺失历史 `blob` 定向注入与 `git gc` 对象压缩**：
   - 若 `git fsck` 仅报告少量历史 `blob` 缺失，可在仓外临时裸克隆（显式传 `-c http.proxy=http://127.0.0.1:7897`）后，用 `git cat-file -p <sha>` 定向提取并注入主仓 `git hash-object -w`（或补齐对应 pack），复跑 `git fsck` 清零缺失项；
   - 对象库长期碎片化时（如松散对象数千 / 多重 pack），在无并发 git 进程后执行 `git gc` 无损重打包并清理过期临时裸仓（实测曾将 `.git` 由 `1.82 GB` 压降至 `0.83 GB`）。
2. **过期 `0` 字节 `.git/index.lock` 安全清理**：确认无运行中的 `git` 进程且锁文件为 `0 B`、时间戳过期后再删除，严禁暴力删活跃写入锁。
3. **外部非 Git 目录无损整理范式（如 `E:\Internet`）**：
   - 保持**零删除业务数据文件**（仅移除迁移后确认为空的遗留目录），将分散顶层目录按职能收敛整合，并补建根目录 `README.md` 索引表记录目录映射与原路径对照，确保所有自动化脚本引用不断链。
