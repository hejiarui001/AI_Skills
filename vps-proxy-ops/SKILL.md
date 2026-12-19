---
name: vps-proxy-ops
version: 1.3.0
description: "VPS 加固与 Mihomo/Clash Verge 链式代理：sing-box REALITY、原生IPv6/WARP防送中分流、CFPilot优选与DNS/指纹防泄漏。Trigger on: vps, sing-box, reality, 链式代理, cfpilot, 送中, dns泄露。"
license: Apache-2.0
metadata:
  version: v1.3.0
  author: Antigravity
---

# VPS & Chain-Proxy Operations (v1.3)

沉淀自 RackNerd KVM (`Ubuntu 22.04` 双栈 + `sing-box`)、`CFPilot` 与双端 `04_Proxy_Switcher` / `ChainProxy Studio` 实战，规范云端加固、防送中双栈分流、链式优选与零中断防泄漏运维。

---

## 1. 云端 VPS 安全加固与 `sing-box` 部署铁律

1. **零凭据落盘鉴权**：控制端严禁密码落盘或入 Prompt；Windows 后台弹窗使用 Win32 `OpenDesktopW("default")` 强置顶内存弹窗 + `SSH_ASKPASS` / `sudo -S` 内存管道。
2. **OS 与 SSH/UFW 收口**：清理 `snapd`/`lxd`，固化 `BBR + fq` 与 `16MB (16777216)` TCP 缓冲封顶防 OOM；SSH 强制 `PermitRootLogin no`、`PasswordAuthentication no`，仅放行 `id_ed25519`；UFW 仅放行 `22/tcp (LIMIT)` 与 `443/tcp (ALLOW)`。
3. **非 root `sing-box` REALITY**：官方二进制 + SHA256 校验，无登录用户 `sing-box` + `CAP_NET_BIND_SERVICE` 监听 `443`；REALITY 目标域名须实地测速择优（TLSv1.3 + `h2`），服务端启用 `sniff` + `bittorrent`/`ip_is_private` `reject`；多槽位开启 `auth_user` 白名单围栏，客户端统一 `GLOBAL -> [DIRECT]` 与 `MATCH,DIRECT`。
4. **跨跳板聚合巡检**：直连 VPS SSH 丢包/超时时，经内网节点（如 `noc`）`ProxyJump` 或借道在用中转代理单次聚合拉取 `systemctl`/`journalctl`/连接状态，禁止轮询空耗。
5. **Google 动态 GeoIP 防“送中”双栈精细分流**：廉价机房 IPv4（及共享 WARP IPv4）易被 Google 判为 CN/HK 触发 `400 FAILED_PRECONDITION`；保持 `sing-box` 全局 `dns.strategy: "ipv4_only"`（向既有 `dns.servers` 追加 `dns-local` 防覆写）与常规网页/Google 搜索走原生 IPv4 `direct`（防 `/64` 或 WARP 人机验证），仅对 Google AI / Gemini / Antigravity / YouTube / ChatGPT 域名集下发 `action: "resolve", strategy: "prefer_ipv6"` 走**原生 `/64` IPv6 `direct`**（`accept_ra=0, use_tempaddr=0`，UFW `IPV6=yes` 双栈收口，入站 `::/0` 兜底 `reject`）或用户态 WireGuard **`warp-ep` (`mtu: 1280`) 专用 IPv6** 冷备；上线前必在 `/tmp` 隔离实例用 `cdn-cgi/trace` 预检并联动槽位脚本防路由覆盖。

---

## 2. 客户端 Mihomo / Clash Verge 链式优选与防泄漏

1. **命名管道并发解耦**：`threading.Semaphore(8)` + 指数退避微重试替代全局独占锁，避免 Windows 命名管道 `[Errno 22]` 碰撞。
2. **Google-First 双阶段验审**：CF 204 初筛后对 Top 候选实测 `Google 204` / `generativelanguage.googleapis.com`，剔除“通 CF 但 Google EOF”伪存活节点。
3. **两阶段 `dialer-proxy` 链式优选**：Stage 1 筛前置跳点，Stage 2 串联落地 VPS 核验出口 IP；TUN 模式注入目标 VPS `/32` 排除防回环。
4. **DNS 防泄漏与防自断网**：变更前后运行 `dns_guard.py` 审计境内/教育网 DNS 泄漏；切换前核验控制端通信不被截断，Windows GUI 使用 `pythonw.exe` + `FreeConsole()` 驻留托盘。
5. **Clash Verge 全局 `Script.js` 防丢边界、Mihomo v1.19+ 指纹与测漏域防护**：
   * `tun.strict-route` / `route-exclude-address` / `dns-hijack` 由 UI (`config.yaml`) 独占，禁入 `Script.js`；**移除 Mihomo v1.19+ 已废弃的顶层 `global-client-fingerprint`，改为单节点注入 `client-fingerprint: chrome`**；
   * 订阅删除重导会清空专属 `s*.js`（致裸配置国内域名 DoH 死锁），须按节点/组特征将加固逻辑（纯 IP 国内 DoH `https://223.5.5.5/dns-query` + 禁用无兜底内网 DNS、拦截 QUIC/STUN `UDP 443/3478/19302`、置顶 `browserleaks.*`/`ipleak.net`/`whoer.net`/`iphey.com`/`pixelscan.net`/`bash.ws`/`dnsleaktest.com` 防 `geosite:cn` 误直连）收敛入**全局 `Script.js`**；
   * **CFPilot 规范 & 零中断调优**：禁用 `XHTTP`（防并发 `context canceled`），仅下发纯 `VLESS+WS` + 自定义数据面域名 SNI + 大陆就近纯 `HKG` 优选入口；测试未激活配置须绑物理网卡（`WLAN`）起临时隔离 `mihomo` 实例，在线减负走命名管道 `PATCH /configs`（`log-level: warning`）+ `interval: 300, lazy: true` + **轻量模式**（释放 ~600MB WebView2）。
6. **Linux 零泄漏、同州指纹对齐与 `.deb` 升级防失联**：物理 Wi-Fi 用 `nmcli` 无断线关闭 IPv6 DNS 旁路与 DHCP 主机名广播；Chrome 通过 `/etc/opt/chrome/policies/managed/` 策略 + 独立 Profile 与进程级 `TZ=America/Los_Angeles LANG=en_US.UTF-8` 对齐落地节点同州时区（不改宿主机时区）；Clash Verge Linux `.deb` 升级必须在单条原子命令内依次执行 `dpkg -i` → `/usr/bin/clash-verge-service-install` → 重启客户端。

---

## 3. 参考手册 (References)

* 📘 **VPS 加固、`sing-box` 围栏、`ProxyJump` 与 DNS 监控**：[`references/vps_singbox_hardening.md`](references/vps_singbox_hardening.md)
* 📘 **Mihomo 并发、链式优选与 Clash Verge/Linux 防泄漏模式**：[`references/chain_proxy_mihomo_patterns.md`](references/chain_proxy_mihomo_patterns.md)
