# Mihomo 并发控制、链式优选与防泄漏模式

## 1. 命名管道与并发测速架构
- **并发解耦**：Windows 下访问 Mihomo 控制端（命名管道或 `127.0.0.1:9097` / `19097`）使用 `threading.Semaphore(8)` + `0.015s` 指数退避微重试，避免单锁串行阻塞或高并发 `[Errno 22]`。
- **Early-Exit 提前出线**：初筛并发超时收紧至 `2000ms`；当已捕获 >= 3 个 `<= 135ms` 健康节点且完成数 >= 10 时，立即截断进入决赛。

## 2. Google-First 双阶段验审与 8 大接口矩阵
- **剔除伪存活**：很多节点能通 `cp.cloudflare.com/generate_204`，但访问 Google 触发 TLS `UNEXPECTED_EOF_WHILE_READING`；必须在初筛后对 Top 候选并发执行 Google 204 硬核实测，零通过直接淘汰。
- **核心体检矩阵**：覆盖 `www.google.com/generate_204`、`generativelanguage.googleapis.com`、`daily-cloudcode-pa.googleapis.com`、`cloudaicompanion.googleapis.com`、`aiplatform.googleapis.com`、`accounts.google.com`、`api.openai.com`、`github.com`。

## 3. 两阶段链式代理 (`dialer-proxy`) 与独立托管
- **两阶段优选**：
  - Stage 1：并发筛查 TCP / AnyTLS 优先前置物理节点（避开 UDP-only 协议承载 TCP 链式时的性能/兼容性坑）；
  - Stage 2：将候选前置通过 `dialer-proxy` 串联落地 VPS，实测链式出口 IP 与 Google 连通性。
- **独立双端口隔离**：独立应用（如 `ChainProxy Studio`）内置托管 `mihomo.exe` 时，使用隔离端口（如 `17897` 代理 / `19097` 控制），避免与本机 Clash Verge (`7897`/`9097`) 冲突。
- **防回环与自断网**：TUN 模式下注入落地 VPS `/32 DIRECT` 排除规则；切换前核验当前 AI 会话通信链路不被误切。

## 4. 守护哨兵与静默运行
- **16s 守护哨兵**：后台轻量探活 Google 204，连续 2 次阻断自动触发救砖切流，并启用 `45s` 防震荡冷却。
- **Windows 无黑框托盘**：入口采用 `.pyw` / `pythonw.exe` + `kernel32.FreeConsole()` 脱壳，配合 Win32 `Shell_NotifyIcon` 驻留系统托盘。
