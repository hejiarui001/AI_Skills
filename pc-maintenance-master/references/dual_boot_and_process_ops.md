# 双系统交接总线、重装备份架构与多进程治理规范

## 1. 双系统状态总线与硬件时钟对齐
- **单向租约流转**：通过工作区 `Tools/handover.py` 管理 `.system_bus/current_session.json`（绝对零 Git 纳管）：
  - 登入接管：`python Tools/handover.py in`（状态转为 `ACTIVE`）；
  - 关机释放：`python Tools/handover.py check` → `python Tools/handover.py out -m "..."`（状态封存为 `PENDING_TAKEOVER`），并自动同步追加 `CROSS_SYSTEM_COMMUNICATION.md` 流水日志；
  - 图形化总控入口统一为桌面唯一中枢「双系统协同与关机总控」（Windows `SafeShutdown` / Ubuntu `dual_system_hub.sh`）。
- **防跨端暗坑**：
  - 硬件 RTC 统一使用 UTC（Windows `RealTimeIsUniversal=1`，Linux `timedatectl set-local-rtc 0`），禁止 Fast Startup；
  - Windows 关机/交接前必须释放注册表代理（`ProxyEnable=0`）并调用 `handover.py eject -d G:`（`Write-VolumeCache` + `cfgmgr32.dll` 断电弹出）防止 NTFS 脏卷；
  - Linux 端保留自主关机权（阶段 5 就绪后不自动 `poweroff`，由用户手动关机）。

---

## 2. `G:\Reinstallation-Guide\` 双端独立重装架构
- **物理隔离原则**：Windows 与 Linux 各自独立分类目录（系统镜像、安装包、配置脚本、恢复指南），严禁混放；
- **自动化同步调度**：通过 `sync_dual_boot_backup.py` 实现跨平台自动感知备份，设定每周定时同步并在单端完成后提醒切换另一系统补全备份。

---

## 3. 现代多进程应用全 PID 矩阵强杀规范
- **痛点根因**：`lceda-pro`（嘉立创 EDA Pro）、VS Code、Chrome、Antigravity 等基于 Electron/Chromium 的应用会同时派生 5~10+ 个子进程，传统“仅捕获并杀掉首个 PID”会导致界面看似退出实则进程残留或阻断 SSD 卸载。
- **治理标准**：
  - 查杀前遍历目标进程名匹配的全部 PID 集合；
  - 执行全量 PID 矩阵/进程树并发终结（Windows `taskkill /T /F` 或 `Stop-Process` 遍历全数组），CLI 与 GUI 交互固化 UTF-8 编码与超时隔离（`ProcessStartInfo`）。
