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

---

## 4. 16GB 内存 `Commit Charge` 深度治理与 `Bitwarden` 授权管道保护 (v2.5 新增)
- **`Bitwarden` 桌面端禁杀红线**：当 Windows 原生 `ssh-agent` 服务处于 `Disabled` 且 Bitwarden 开启 `sshAgentEnabled=true` 时，系统全局 `\\.\pipe\openssh-ssh-agent` 命名管道及 Chrome Windows Hello 生物识别解锁均由 Bitwarden 桌面端承载；内存优化时必须保留其托盘常驻与自启，防止 Git SSH / VPS / RouterOS 免密鉴权断裂。
- **四层无损内存压降手册（实测释放 `2.0~2.5 GB` 提交内存）**：
  1. **孤儿进程树清扫**：优先排查父 IDE 实例退出后残留的孤儿 sidecar / `multicall schedule` 及关联 `conhost` 进程组；
  2. **`msedgewebview2` 隐形黑洞治理**：多款桌面软件各自拉起独立 WebView2 内核（常达 20+ 进程 / `1.5GB+`）：Clash Verge 底层 `verge-mihomo` 由系统服务独立托管，托盘开启**「轻量模式」**可不断网立省 ~600MB；闲置时退出 `GoogleDriveFS`/`rayburst`；关闭 PowerToys 资源管理器中的 `.md` 与 `Monaco` 预览窗格；
  3. **PowerToys 0MB 常驻分级**：右键触发型模块（`File Locksmith`、`PowerRename`、`图像大小调整器`）平时 `0 MB` 常驻可全留；全局热键常驻型模块（`命令面板 ~173MB`、`快捷键指南`、`速览 Peek`、`颜色选择器`）按需关闭，调完立即关掉设置窗口释放 ~300MB UI 内存；
  4. **Chrome MV3 与 `On click` 降权**：开启 `chrome://settings/performance` 原生 **`Memory Saver = Maximum`** 并关闭 **`Preload pages`**（卸载冗余 `Auto Tab Discard`）；外观设为 `Device` 跟随系统深浅色；用基于原生 C++ `declarativeNetRequest` 的 **`uBlock Origin Lite`**（仅 0~25MB）替换 ~200MB+ 的重型 JS 广告拦截器；将 `Dark Reader`、`Zotero Connector`、`cat-catch`、划词翻译等插件的 `Site access` 由 `On all sites` 改为 **`On click`**（平时 0 注入开销）。C 盘空间吃紧时可配合 `uv cache clean` 释放 ~1GB 级包缓存。

---

## 5. 外置 UAS SSD (`G:` / `ZX1 512G`) `EventID 225` 阻断取证与弹出自愈 (v2.5 新增)
- **故障机理**：调用 `cfgmgr32.dll` 断电弹出 UAS 移动固态盘返回 `CR_REMOVE_VETOED (23)` / `veto_type=6` 时，仅凭表面报错无法获知具体占用进程。
- **标准取证与处置流水线**：
  1. 检索 Windows `System` 事件日志中 `ProviderName="Microsoft-Windows-Kernel-PnP"` 的 **`EventID 225`** 记录（匹配目标 USB 实例 ID 或卷 GUID），精准提取拦截弹出的进程路径与 PID；
  2. **高频阻断元凶**：开机自启的后台下载器（如 `rayburst.exe --autostart` 及其子进程 `aria2-next.exe`，占历史阻断 90%）或停留在 `G:\` 目录的资源管理器窗口；
  3. 核验对应进程无活跃远端传输或未保存写入后，按**完整进程树**关闭占用程序，等待 `350ms` 句柄释放后再次调用刷盘弹出，验证 `Test-Path G:\ == False`。

---

## 6. PowerToys UTF-8 BOM 修复、Bitwarden/DPAPI 凭据分工与 Android ADB/工作资料排障 (v2.6 新增)
- **PowerToys 模块开关重启失效根因（UTF-8 BOM）**：
  - 当 `%LOCALAPPDATA%\Microsoft\PowerToys\settings.json` 首字节为 `EF BB BF`（`239,187,191`，如被 PowerShell 5.1 `Out-File -Encoding utf8` 误写入）时，JSON 解析器会静默丢弃部分开关配置，导致 `LightSwitch` 等模块每次重启都需手动重开；
  - 修复流程：备份原文件 → 以 **UTF-8 无 BOM** 重写（确认首字节为 `123` 即 `{`）并写入目标开关 → 重启 `PowerToys` 进程验证生效。
- **个人凭据分层托管基线**：
  - **SSH 私钥/免密登录**：统一走 **`Bitwarden` 桌面端** `openssh-ssh-agent` 管道与生物识别审批；
  - **API Token / 各主机 `sudo` 密码**：按场景选用 **per-host Windows DPAPI** 当前用户加密托管（独立密文文件 + 独立应用熵，隔离于外部私有目录，弹窗一键「确认授权 / 手动输入 / 拒绝」，不触碰 Bitwarden 本体）。
- **Android ADB `offline` 与工作资料（壶中界 `user 10`）排查**：
  1. `adb devices` 报 `offline` 时依次排查：① 解锁手机确认「允许 USB 调试」授权弹窗；② 切换 USB 模式为「传输文件」或重插线；③ 开关一次开发者选项 USB 调试，排查厂商 PC 套件（如 Vivo 办公套件）抢占端口；
  2. 银行类（如农业银行）与含反作弊/人脸签到机制的校园应用（如学习通）内置环境检测，迁入 Android 工作资料（`user 10`）易被误判为多开/分身导致风控拦截或闪退，建议保留在主空间 `user 0`。
