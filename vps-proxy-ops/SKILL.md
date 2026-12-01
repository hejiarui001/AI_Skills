---
name: vps-proxy-ops
version: 1.0.0
description: "云端 VPS 安全加固与 Mihomo 链式代理运维：sing-box REALITY 最小权限部署、auth_user 围栏、Google-First 链式优选与防泄漏自愈。Trigger on: vps, sing-box, reality, 链式代理, dialer-proxy, 机场优选, dns泄露。"
license: Apache-2.0
metadata:
  version: v1.0.0
  author: Antigravity
---

# VPS & Chain-Proxy Operations (v1.0.0)

沉淀自 RackNerd KVM (`Ubuntu 22.04` + `sing-box`) 与 `04_Proxy_Switcher` / `ChainProxy Studio` 实战，规范云端代理节点安全加固、多槽位围栏隔离与客户端链式优选高可用架构。

---

## 1. 云端 VPS 安全加固与 `sing-box` 部署铁律

1. **零凭据落盘鉴权**：控制端严禁密码落盘或入 Prompt；Windows 后台调用使用 Win32 `OpenDesktopW("default")` 强置顶内存弹窗 + `SSH_ASKPASS` / `sudo -S` 内存管道。
2. **OS 与 SSH/UFW 收口**：
   - 清理 `snapd`/`lxd`，固化 `BBR + fq` 与 16MB (`16777216`) TCP 缓冲封顶防小内存 OOM；
   - SSH 强制 `PermitRootLogin no`、`PasswordAuthentication no`，仅放行 `id_ed25519`；UFW 默认拒绝入站，仅放行 `22/tcp (LIMIT)` 与 `443/tcp (ALLOW)`。
3. **非 root `sing-box` REALITY**：
   - 官方二进制 + SHA256 校验，无登录系统用户 `sing-box` 配合 `CAP_NET_BIND_SERVICE` 监听 `443`；
   - REALITY 目标域名须从 VPS 实地测速择优（TLSv1.3 + `h2`），服务端启用 `sniff` + `bittorrent`/`ip_is_private` `reject` 硬熔断；
   - 外放多槽位（`UUID + ShortID`）开启服务端 `auth_user` 白名单围栏，客户端统一 `GLOBAL -> [DIRECT]` 与 `MATCH,DIRECT` 兜底。

---

## 2. 客户端 Mihomo 链式优选与高可用机制

1. **命名管道并发解耦**：使用 `threading.Semaphore(8)` + 指数退避微重试替代全局独占锁，避免 Windows 命名管道 `[Errno 22]` 碰撞。
2. **Google-First 双阶段验审**：Cloudflare 204 初筛后，必须对 Top 候选发起 `Google 204` / `generativelanguage.googleapis.com` 实测，剔除“通 CF 但 Google EOF”伪存活节点。
3. **两阶段 `dialer-proxy` 链式优选**：Stage 1 并发筛查 TCP/AnyTLS 优先前置跳点；Stage 2 串联落地 VPS 核验出口 IP 与真实连通性，TUN 模式注入目标 VPS `/32` 排除防回环。
4. **防自断网与静默运行**：代理变更前先核验控制端通信不被待改网卡/节点截断；Windows GUI 入口使用 `pythonw.exe` + `FreeConsole()` 脱壳并驻留托盘。

---

## 3. 参考手册 (References)

* 📘 **VPS 加固、`sing-box` 围栏与 DNS 监控**：[`references/vps_singbox_hardening.md`](file:///C:/Users/hejia/.gemini/config/skills/vps-proxy-ops/references/vps_singbox_hardening.md)
* 📘 **Mihomo 并发、链式优选与防泄漏模式**：[`references/chain_proxy_mihomo_patterns.md`](file:///C:/Users/hejia/.gemini/config/skills/vps-proxy-ops/references/chain_proxy_mihomo_patterns.md)
