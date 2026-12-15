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

## 5. Clash Verge Rev UI 字段边界与 `geosite:cn` 测漏域防护
- **UI 独占字段禁入 `Script.js`**：`tun.strict-route`、`tun.route-exclude-address`、`tun.dns-hijack` 由 Clash Verge UI (`config.yaml`) 独占接管；若写入全局扩展脚本 `Script.js` 会被内核/UI 丢弃并产生告警。`Script.js` 仅应接管：
  - `ipv6: false`、`global-client-fingerprint: chrome`；
  - `dns`（动态识别 `MATCH` 出口组名并拼装 `#<Group>` 远端 DoH + `respect-rules: true` + `nameserver-policy`）；
  - `rules` 头部置顶补丁规则。
- **`geosite:cn` 误收录 `browserleaks.com` 陷阱**：实测 `geosite.dat` 的 `cn` 集合包含 `browserleaks.com`，若未在 `rules` 头部显式置顶代理，访问该站会命中 `GeoSite(cn) -> DIRECT` 直接暴露国内宽带真实 IP（而 DNS 探针却全走美国远端 DoH，极易造成误判）。必须在 `Script.js` 头部规则与 `nameserver-policy` 中强制将以下测漏域指向代理组与远端 DoH：
  - `browserleaks.com`、`browserleaks.org`、`ipleak.net`、`whoer.net`、`iphey.com`、`pixelscan.net`、`bash.ws`、`dnsleaktest.com`。

## 6. Linux 物理网卡防 IPv6 旁路与浏览器进程级指纹隔离
- **无断线清除 IPv6 DNS 旁路与主机名广播**：
  - `nmcli connection modify "<conn>" ipv6.method disabled ipv4.dhcp-send-hostname no`
  - `nmcli device reapply <iface>`（清除 `fe80::` IPv6 DNS 旁路，同时保留静态 IP 如 `192.168.8.2/24` 且不改 MAC，避免 SSH/会话闪断）。
- **Chrome 企业级防泄漏策略**（`/etc/opt/chrome/policies/managed/antigravity_privacy.json`）：
  - 固化 `WebRtcIPHandling: "disable_non_proxied_udp"`、`BuiltInDnsClientEnabled: false`、`DnsOverHttpsMode: "off"`、`NetworkPredictionOptions: 2`、`DefaultGeolocationSetting: 2`、`QuicAllowed: false`。
- **进程级美西同州时区对齐（不改宿主机北京时间）**：
  - 通过独立 `--user-data-dir`、`.desktop` 覆写或隔离启动脚本（如 `04_Proxy_Switcher/启动美西纯净浏览器.sh`）传入 `--proxy-server=http://127.0.0.1:7897`、`--host-resolver-rules="MAP * ~NOTFOUND , EXCLUDE 127.0.0.1"` 与 `env TZ=America/Los_Angeles LANG=en_US.UTF-8`；
  - 保持浏览器时区与落地 VPS 所在州（如 RackNerd LA `California`）严格一致，避免跨州时区差（如 `America/Anchorage` 差 1 小时）触发风控扣分。

## 7. Clash Verge Linux `.deb` 无损升级防失联范式
- **机制陷阱**：Clash Verge `.deb` 的 `prerm` 脚本会执行 `clash-verge-service-uninstall`，但 `postinst` **不会自动重装系统服务**，直接安装升级会导致 TUN/系统服务失效断网。
- **原子升级链路**：
  1. 节点单线程限速时，使用多线程 Range 分片并发下载官方 `.deb` 并执行 SHA256 校验；
  2. 在单条原子指令内依次完成：`sudo dpkg -i <pkg>.deb && sudo /usr/bin/clash-verge-service-install`，随后携带桌面环境变量重启 `clash-verge`。
