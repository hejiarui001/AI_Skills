---
name: vps-proxy-ops
version: 1.1.0
description: "VPS 加固与 Mihomo 链式代理：sing-box REALITY、auth_user 围栏、Google-First 优选、ProxyJump 巡检与 DNS 防泄漏。Trigger on: vps, sing-box, reality, 链式代理, dialer-proxy, 机场优选, dns泄露。"
license: Apache-2.0
metadata:
  version: v1.1.0
  author: Antigravity
---

# VPS & Chain-Proxy Operations (v1.1)

沉淀自 RackNerd KVM (`Ubuntu 22.04` + `sing-box`) 与 `04_Proxy_Switcher` / `ChainProxy Studio` 实战，规范云端代理节点安全加固、多槽位围栏隔离、跳板日志巡检与客户端链式优选高可用架构。

---

## 1. 云端 VPS 安全加固与 `sing-box` 部署铁律

1. **零凭据落盘鉴权**：控制端严禁密码落盘或入 Prompt；Windows 后台弹窗使用 Win32 `OpenDesktopW("default")` 强置顶内存弹窗 + `SSH_ASKPASS` / `sudo -S` 内存管道。
2. **OS 与 SSH/UFW 收口**：
   - 清理 `snapd`/`lxd`，固化 `BBR + fq` 与 `16MB (16777216)` TCP 缓冲封顶防小内存 OOM；
   - SSH 强制 `PermitRootLogin no`、`PasswordAuthentication no`，仅放行 `id_ed25519`；UFW 默认拒绝入站，仅放行 `22/tcp (LIMIT)` 与 `443/tcp (ALLOW)`。
3. **非 root `sing-box` REALITY**：
   - 官方二进制 + SHA256 校验，无登录用户 `sing-box` + `CAP_NET_BIND_SERVICE` 监听 `443`；
   - REALITY 目标域名须从 VPS 实地测速择优（TLSv1.3 + `h2`），服务端启用 `sniff` + `bittorrent`/`ip_is_private` `reject` 硬熔断；
   - 多槽位（`UUID + ShortID`）开启服务端 `auth_user` 白名单围栏，客户端统一 `GLOBAL -> [DIRECT]` 与 `MATCH,DIRECT` 兜底。
4. **跨跳板聚合巡检**：客户端直连 VPS SSH 受本机代理或校园网干扰超时时，经内网边缘节点（如 `noc`）通过 `ProxyJump` 单次命令聚合拉取 `systemctl`/`journalctl`/连接状态，禁止轮询重试空耗。

---

## 2. 客户端 Mihomo 链式优选与 DNS 防泄漏

1. **命名管道并发解耦**：`threading.Semaphore(8)` + 指数退避微重试替代全局独占锁，避免 Windows 命名管道 `[Errno 22]` 碰撞。
2. **Google-First 双阶段验审**：CF 204 初筛后对 Top 候选实测 `Google 204` / `generativelanguage.googleapis.com`，剔除“通 CF 但 Google EOF”伪存活节点。
3. **两阶段 `dialer-proxy` 链式优选**：Stage 1 筛前置跳点，Stage 2 串联落地 VPS 核验出口 IP；TUN 模式注入目标 VPS `/32` 排除防回环。
4. **DNS 防泄漏与防自断网**：变更前后运行 `dns_guard.py` 审计境内/教育网 DNS（如校园网下发内网 DNS）泄漏；代理切换前核验控制端通信不被待改节点截断，Windows GUI 使用 `pythonw.exe` + `FreeConsole()` 驻留托盘。

---

## 3. 参考手册 (References)

* 📘 **VPS 加固、`sing-box` 围栏、`ProxyJump` 与 DNS 监控**：[`references/vps_singbox_hardening.md`](references/vps_singbox_hardening.md)
* 📘 **Mihomo 并发、链式优选与防泄漏模式**：[`references/chain_proxy_mihomo_patterns.md`](references/chain_proxy_mihomo_patterns.md)
