---
name: vps-proxy-ops
version: 1.4.0
description: "VPS加固与Mihomo/Verge链式代理：sing-box/CF mTLS、双栈防送中、DPAPI授权与防泄漏。Trigger on: vps, sing-box, reality, 链式代理, cfpilot, 送中, dns泄露。"
license: Apache-2.0
metadata:
  version: v1.4.0
  author: Antigravity
---

# VPS & Chain-Proxy Operations (v1.4)

沉淀自 RackNerd KVM (`Ubuntu 22.04` 双栈 + `sing-box`)、`CF mTLS`、`CFPilot` 与双端 `04_Proxy_Switcher` / `ChainProxy Studio` 实战，规范云端加固、源站隐身、DPAPI 授权、多端订阅与零中断防泄漏运维。

---

## 1. 云端 VPS 安全加固与 `sing-box` 部署铁律

1. **零凭据落盘与分层授权**：SSH 密钥统一走 Bitwarden 审批；API Token / Host `sudo` 采用 per-host Windows DPAPI 密文托管（独立路径+应用熵，隔离于 `E:\Internet\Messages\`，零明文落盘、不碰 Bitwarden，支持 `--clear-*`），后台弹窗走 Win32 `OpenDesktopW("default")` 强置顶内存弹窗。
2. **OS 与 SSH/UFW 收口**：清理 `snapd`/`lxd`，固化 `BBR + fq` 与 `16MB (16777216)` TCP 缓冲封顶防 OOM；SSH 强制 `PermitRootLogin no`、`PasswordAuthentication no`，仅放行 `id_ed25519`；UFW 默认拒入并双栈同步收口。
3. **非 root `sing-box` REALITY**：官方二进制 + SHA256 校验，无登录用户 `sing-box` + `CAP_NET_BIND_SERVICE` 监听 `443`；REALITY 目标域名须实地测速择优（TLSv1.3 + `h2`），启用 `sniff` + `bittorrent`/`ip_is_private` `reject`；多槽位开启 `auth_user` 白名单围栏，客户端统一 `GLOBAL -> [DIRECT]` 与 `MATCH,DIRECT`。
4. **CF + 源站 mTLS 隐身与运维铁律**：Caddy 仅听 `127.0.0.1:8443`（`auto_https off` / `admin off`）+ CF Authenticated Origin Pulls 双向 mTLS + UFW `cf-only-443`（锁定 CF 15v4+7v6 段）；CF 启用 `Full (strict)` + `TLS 1.3` + `ECH` + 6 端口 Origin Rule + WAF UA + `DNSSEC`/`SPF (v=spf1 -all)`/`DMARC (p=reject)`/`HSTS`（警惕 `max-age=0` 仅发 `nosniff`）；`admin off` 下禁 `reload` 改 `setsid nohup` 重启+双验证回滚；VPS 拉取 CF IP 用 `curl -fsSL`；`inspect_vps.py` 适配 `log_level: warn` 噪声分类。
5. **跨跳板聚合与代理隧道**：控制端直连 VPS SSH 默认经 `127.0.0.1:7897` HTTP CONNECT（未监听回退直连），丢包时经内网 `noc` `ProxyJump` 单次聚合拉取状态；禁轮询空耗。
6. **Google 动态 GeoIP 防“送中”双栈精细分流**：保持 `sing-box` 全局 `dns.strategy: "ipv4_only"`（追加 `dns-local` 防覆写）与常规搜索走 IPv4 `direct`，仅对 Google AI / Gemini / Antigravity / YouTube / ChatGPT 下发 `prefer_ipv6` 走原生 `/64` IPv6 `direct`（`accept_ra=0, use_tempaddr=0`，入站 `::/0` `reject`）或 `warp-ep` (`mtu: 1280`) 冷备；上线前必在 `/tmp` 用 `cdn-cgi/trace` 预检。

---

## 2. 客户端 Mihomo / Clash Verge 链式优选与防泄漏

1. **命名管道并发解耦**：`threading.Semaphore(8)` + 指数退避微重试替代全局独占锁，避免 Windows 命名管道 `[Errno 22]` 碰撞。
2. **Google-First 双阶段验审与校园网黑洞门禁**：CF 204 初筛后实测 `Google 204` / `generativelanguage.googleapis.com`；CF 候选池失败率 `>40%`（校园网 Anycast 黑洞）严禁盲替现网订阅。
3. **两阶段 `dialer-proxy` 链式优选**：Stage 1 筛前置跳点，Stage 2 串联落地 VPS 核验出口 IP；TUN 模式注入目标 VPS `/32` 排除防回环。
4. **DNS / WebRTC 防泄漏与多端订阅隔离**：变更前后运行 `dns_guard.py` 审计境内 DNS 泄漏；`ech-opts: { enable: true }` 节点禁与 `client-fingerprint` 共存（uTLS 冲突）；`p01` 本人专属与 `f01~f10` 好友订阅三层隔离；第三方机场凭据仅本地注入 `★防断自动容灾`，严禁写入 VPS 公网订阅；Android `Clash Meta` 按实测包名分流并修复精简 `GeoIP.dat`。
5. **Clash Verge 全局 `Script.js` 防丢边界、Mihomo v1.19+ 指纹与测漏域防护**：
   * `tun.strict-route` / `route-exclude-address` / `dns-hijack` 由 UI 独占禁入 `Script.js`；禁在 `clash-verge.exe` 运行时直改 `profiles.yaml`；**移除顶层 `global-client-fingerprint`，改单节点 `client-fingerprint: chrome`**；
   * 在**全局 `Script.js`** 统一注入纯 IP 国内 DoH、NCSI 直连 DoH、5 条 TCP+UDP STUN/TURN 规则（`3478/3479/5349/19302`）归零 WebRTC、`QUIC` 拦截、剔除“剩余流量/到期”假节点，并置顶 `browserleaks.*`/`ipleak.net`/`whoer.net`/`iphey.com`/`pixelscan.net`/`bash.ws`/`dnsleaktest.com` 防误直连；
   * **CFPilot & 零中断调优**：禁 `XHTTP` 锁纯 `VLESS+WS` + 大陆纯 `HKG` 优选入口；测试未激活配置须绑物理网卡（`WLAN`）起隔离实例，在线减负走 `PATCH /configs` + `interval: 300, lazy: true` + **轻量模式**。
6. **Linux 零泄漏、同州指纹对齐与 `.deb` 升级防失联**：物理 Wi-Fi 用 `nmcli` 无断线关 IPv6 DNS 旁路与 DHCP 主机名；Chrome 走企业策略 + 进程级 `TZ=America/Los_Angeles LANG=en_US.UTF-8`；`.deb` 升级须原子执行 `dpkg -i` → `/usr/bin/clash-verge-service-install` → 重启客户端。

---

## 3. 参考手册 (References)

* 📘 **VPS 加固、`sing-box` 围栏、CF mTLS、DPAPI 与 DNS 监控**：[`references/vps_singbox_hardening.md`](references/vps_singbox_hardening.md)
* 📘 **Mihomo 并发、链式优选、多端订阅隔离与防泄漏模式**：[`references/chain_proxy_mihomo_patterns.md`](references/chain_proxy_mihomo_patterns.md)
