---
name: pc-maintenance-master
version: 2.6.0
description: "Windows运维与40款兵器库：内存/WebView2/PowerToys BOM、凭据分工、双系统交接与EventID 225。Trigger on: 清理电脑, 内存优化, 硬件监控, sync conflict, 双系统交接, 弹出G盘。"
license: Apache-2.0
metadata:
  version: v2.6.0
  author: Antigravity
---

# PC Maintenance Master (个人电脑维护与全栈工具箱管家) v2.6

专为当前主机（华为 MateBook / i5-13420H / 16GB / Windows 11 + Ubuntu 双系统）定制的系统运维、深度诊断、跨端同步防雪崩、双系统租约交接与 40 款工具箱集成管家。

---

## 1. 核心安全守则与红线规则

1. **🔒 核心进程/授权管道保护 & 多进程全树强杀**：
   * 严禁停用/查杀华为 `RemotePC_Service` / `RemotePC.exe`、SolidWorks `lmgrd.exe`，以及托管全局 **`\\.\pipe\openssh-ssh-agent`** 与生物识别解锁桥接的 **`Bitwarden` 桌面端**（误杀会导致 Git/VPS/ROS 免密 SSH 全面断链）；
   * 清理历史退出的 Antigravity 孤儿 sidecar / `multicall schedule` 进程树；现代 Electron / WebView2 多进程应用（`lceda-pro`、VS Code、`rayburst` 等）严禁仅杀首 PID，必须按**全部 PID 矩阵 / 进程树**并发终结。
2. **🛡️ 16GB 内存 `Commit Charge` 治理、跨端防雪崩与 `EventID 225` 安全弹出**：
   * **WebView2 & Chrome 瘦身**：Clash Verge 开启托盘**「轻量模式」**零断网释放 ~600MB WebView2；PowerToys 保留 `0MB` 右键工具（`File Locksmith`/`PowerRename`/`图像大小调整器`），关闭不常用常驻快捷键模块（`命令面板`/`速览`/`快捷键指南`）与资源管理器 `.md`/Monaco 预览；Chrome 开启原生 `Memory Saver=Maximum` + 禁 `Preload pages`，以 MV3 `uBlock Origin Lite` 替代重型 JS 拦截器，低频插件统一降权为 **`Site access: On click`**；C 盘紧张时按需 `uv cache clean`；
   * **跨端与 SSD `EventID 225` 取证弹出**：Syncthing 固化 `ignorePerms="true"`、`<maxConflicts>0</maxConflicts>`、`<modTimeWindowS>2</modTimeWindowS>`；双系统切换走 `Tools/handover.py`，关机置 `ProxyEnable=0` 并安全弹出 `G:` 盘——若遇 `CR_REMOVE_VETOED (23)`，检索 Windows `System` 日志 **`Kernel-PnP EventID 225`** 定位真实占用句柄进程树（高频元凶如后台自启 `rayburst.exe` + `aria2-next.exe`），核验无活动传输后整树关闭再弹出。
3. **🔧 PowerToys UTF-8 BOM 修复、个人凭据分工与 Android ADB 排障**：
   * PowerToys `settings.json` 若混入 UTF-8 BOM (`EF BB BF`) 会致 `LightSwitch` 等开关每次重启复位，须转无 BOM UTF-8 后重启进程；
   * **凭据托管分工**：SSH 密钥统一走 `Bitwarden` 审批，API Token / 宿主机 `sudo` 按场景选用 Windows DPAPI 密文托管一键确认；Android `adb offline` 与工作资料（壶中界 `user 10`）风控排查见参考手册。
4. **🚫 桌面零入侵红线**：严禁未获明确指令向桌面（`Desktop` / `~/桌面`）写入任何快捷方式或临时文件。

---

## 2. 核心诊断与运维 SOP (Scripts)

| 操作场景 | 调度脚本 | 关键参数与行为说明 |
| :--- | :--- | :--- |
| **一键性能诊断** | `scripts/system_diagnose.ps1` | CPU/RAM 负载、磁盘剩余、热点进程排查 |
| **安全垃圾清理** | `scripts/clean_temp_junk.ps1` | 默认清理 TEMP/缓存；`-DeepPreview` 预览安全白名单 |
| **跨端冲突扫雷** | `scripts/sync_conflict_audit.py` | `--path <dir> [--clean]` 秒级扫除 `.sync-conflict-*`、`index.lock` 与 `__pycache__` |
| **安全态势巡检** | `scripts/security_audit.ps1` | `-Deep` 联动 `autoruns` 与 `tcpview` 输出自启与外联 |
| **全量兵器快速启动** | `scripts/launch_sysinternals.ps1` | `-Tool <工具名>` 模糊直启；`-List` 输出全量纳管清单 |

---

## 3. 深度参考手册

* 📘 **40 款纳管兵器库完整清单与路径映射**：[`references/tools_inventory.md`](references/tools_inventory.md)
* 🔄 **双系统交接总线、重装指南备份与多进程强杀规范**：[`references/dual_boot_and_process_ops.md`](references/dual_boot_and_process_ops.md)
