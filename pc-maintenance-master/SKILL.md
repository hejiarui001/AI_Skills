---
name: pc-maintenance-master
version: 2.4.0
description: "Windows 系统运维与 40 款兵器库：内存/垃圾清理、硬件监控、双系统交接与同步冲突扫雷。Trigger on: 清理电脑, 内存优化, 硬件监控, sync conflict, 双系统交接, 电脑卡顿。"
license: Apache-2.0
metadata:
  version: v2.4.0
  author: Antigravity
---

# PC Maintenance Master (个人电脑维护与全栈工具箱管家) v2.4

专为当前主机（华为 MateBook / i5-13420H / 16GB / Windows 11 + Ubuntu 双系统）定制的系统运维、深度诊断、跨端同步防雪崩、双系统租约交接与 40 款工具箱集成管家。

---

## 1. 核心安全守则与红线规则

1. **🔒 核心进程保护 & 多进程全树强杀**：
   * 严禁停用/查杀华为 `RemotePC_Service` / `RemotePC.exe` 与 SolidWorks `lmgrd.exe`；
   * 现代 Electron / 多进程应用（`lceda-pro`、VS Code、Chrome 等）清理或关机拦截时，严禁仅杀首个 PID，必须按**全部 PID 矩阵 / 进程树**并发终结。
2. **🛡️ 备份优先、跨端同步防雪崩与双系统交接**：
   * 自启项修改前必备份注册表；清理仅限 `$env:TEMP`、`CrashDumps`、`INetCache` 等无状态缓存；
   * Syncthing 必须固化 `ignorePerms="true"`、`<maxConflicts>0</maxConflicts>`、`<modTimeWindowS>2</modTimeWindowS>`；
   * 双系统切换严格走状态总线（`Tools/handover.py in/out/check`），关机释放系统代理（`ProxyEnable=0`）并安全刷盘弹出外置 SSD；系统安装包与重装指南遵循 `G:\Reinstallation-Guide\` 双端物理独立架构。
3. **🚫 桌面零入侵红线**：严禁未获明确指令向桌面（`Desktop` / `~/桌面`）写入任何快捷方式或临时文件。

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
