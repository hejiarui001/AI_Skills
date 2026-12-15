---
name: vps-proxy-ops
version: 1.2.0
description: "VPS 加固与 Mihomo/Clash Verge 链式代理：sing-box REALITY、auth_user 围栏、Google-First 优选、ProxyJump 巡检与 DNS/指纹防泄漏。Trigger on: vps, sing-box, reality, 链式代理, dialer-proxy, 机场优选, dns泄露。"
license: Apache-2.0
metadata:
  version: v1.2.0
  author: Antigravity
---

# VPS & Chain-Proxy Operations (v1.2)

沉淀自 RackNerd KVM (`Ubuntu 22.04` + `sing-box`) 与双端 `04_Proxy_Switcher` / `ChainProxy Studio` 实战，规范云端代理加固、多槽位围栏、跳板日志巡检、链式优选与零泄漏指纹对齐。

---

## 1. 云端 VPS 安全加固与 `sing-box` 部署铁律

1. **零凭据落盘鉴权**：控制端严禁密码落盘或入 Prompt；Windows 后台弹窗使用 Win32 `OpenDesktopW("default")` 强置顶内存弹窗 + `SSH_ASKPASS` / `sudo -S` 内存管道。
2. **OS 与 SSH/UFW 收口**：清理 `snapd`/`lxd`，固化 `BBR + fq` 与 `16MB (16777216)` TCP 缓冲封顶防 OOM；SSH 强制 `PermitRootLogin no`、`PasswordAuthentication no`，仅放行 `id_ed25519`；UFW 仅放行 `22/tcp (LIMIT)` 与 `443/tcp (ALLOW)`。
3. **非 root `sing-box` REALITY**：官方二进制 + SHA256 校验，无登录用户 `sing-box` + `CAP_NET_BIND_SERVICE` 监听 `443`；REALITY 目标域名须实地测速择优（TLSv1.3 + `h2`），服务端启用 `sniff` + `bittorrent`/`ip_is_private` `reject`；多槽位开启 `auth_user` 白名单围栏，客户端统一 `GLOBAL -> [DIRECT]` 与 `MATCH,DIRECT`。
4. **跨跳板聚合巡检**：直连 VPS SSH 超时时，经内网边缘节点（如 `noc`）通过 `ProxyJump` 单次聚合拉取 `systemctl`/`journalctl`/连接状态，禁止轮询重试空耗。

---

## 2. 客户端 Mihomo / Clash Verge 链式优选与防泄漏

1. **命名管道并发解耦**：`threading.Semaphore(8)` + 指数退避微重试替代全局独占锁，避免 Windows 命名管道 `[Errno 22]` 碰撞。
2. **Google-First 双阶段验审**：CF 204 初筛后对 Top 候选实测 `Google 204` / `generativelanguage.googleapis.com`，剔除“通 CF 但 Google EOF”伪存活节点。
3. **两阶段 `dialer-proxy` 链式优选**：Stage 1 筛前置跳点，Stage 2 串联落地 VPS 核验出口 IP；TUN 模式注入目标 VPS `/32` 排除防回环。
4. **DNS 防泄漏与防自断网**：变更前后运行 `dns_guard.py` 审计境内/教育网 DNS 泄漏；切换前核验控制端通信不被截断，Windows GUI 使用 `pythonw.exe` + `FreeConsole()` 驻留托盘。
5. **Clash Verge `Script.js` 边界与测漏域防直连**：`tun.strict-route` / `tun.route-exclude-address` / `tun.dns-hijack` 由 UI (`config.yaml`) 独占接管，严禁写入全局 `Script.js`；`Script.js` 仅接管 `ipv6`、`global-client-fingerprint: chrome`、`dns`（动态 `#<Group>` 远端 DoH + `respect-rules: true`）与 `rules` 头部，且**必须置顶主流测漏域**（`browserleaks.com/org`、`ipleak.net`、`whoer.net`、`iphey.com`、`pixelscan.net`、`bash.ws`、`dnsleaktest.com` 等）至代理组与远端 DoH，防范 `geosite:cn` 误收录 `browserleaks.com` 导致真实 IP 直连暴露。
6. **Linux 零泄漏、同州指纹对齐与 `.deb` 升级防失联**：物理 Wi-Fi 用 `nmcli` 无断线关闭 IPv6 DNS 旁路与 DHCP 主机名广播；Chrome 通过 `/etc/opt/chrome/policies/managed/` 策略 + 独立 Profile 与进程级 `TZ=America/Los_Angeles LANG=en_US.UTF-8` 对齐落地节点同州时区（不改宿主机时区）；Clash Verge Linux `.deb` 升级必须在单条原子命令内依次执行 `dpkg -i` → `/usr/bin/clash-verge-service-install` → 重启客户端。

---

## 3. 参考手册 (References)

* 📘 **VPS 加固、`sing-box` 围栏、`ProxyJump` 与 DNS 监控**：[`references/vps_singbox_hardening.md`](references/vps_singbox_hardening.md)
* 📘 **Mihomo 并发、链式优选与 Clash Verge/Linux 防泄漏模式**：[`references/chain_proxy_mihomo_patterns.md`](references/chain_proxy_mihomo_patterns.md)
