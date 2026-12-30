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
  - `ipv6: false`；对单节点 `proxies[]` 按需注入 `client-fingerprint: "chrome"`（**注意：Mihomo v1.19+ 已废弃顶层 `global-client-fingerprint`，顶层写入会触发内核告警**）；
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

## 8. CFPilot 纯 WS 大陆优选、全局 `Script.js` 防丢失与零中断调优 (v1.3 新增)
- **CFPilot 生产避坑规范**：
  1. **禁用 `XHTTP`，锁定纯 `VLESS + WebSocket`**：实测 `XHTTP (mode: packet-up)` 在浏览器高并发下频繁触发 `connect error: context canceled`（单次 0 字节 204 探针呈假阳性），而 `stream-one` 在 CF 未开 gRPC 时死锁；应在面板「入站配置」取消勾选 `VLESS + XHTTP` 并填入自定义数据面域名（SNI/Host），避免默认 `*.pages.dev` 轮换 `NXDOMAIN`。
  2. **中国大陆第一跳就近原则**：落地出口已固定在美西 VPS 时，CFPilot 手动优选 IP 仅决定“大陆 → Cloudflare 第一跳边缘入口”——应剔除欧洲（`FRA` 反向绕路）与美西直连高抖动 IP（`LAX` `600ms+`），收敛为**纯低延迟香港（`HKG` `310~400ms`、高稳态下行、跨多 IP 段）**，跨洋段交由 Cloudflare 骨干网承载。
- **全局 `Script.js` 防重导丢失与漫游 DNS 防死锁**：
  - 在 Clash Verge 中删除并重新导入订阅会销毁旧 `s*.js` 并重置为空模板；裸订阅含被污染的 `fallback` 与域名版 DoH，在大陆直连会触发 `dns resolve failed: couldn't find ip` 死锁。
  - **工程解**：在**全局扩展脚本 `Script.js`** 中按订阅特征（组名/节点特征）自动识别并接管加固：使用纯 IP 国内 DoH（`https://223.5.5.5/dns-query`），严禁单独写入离开实验室即失联的内网 DNS（如 `192.168.188.2`，必须配 `223.5.5.5` 并发兜底），并在 `GEOSITE,cn` 前置顶拦截 `UDP 443/3478/19302`（防 QUIC 晚高峰握手黑洞与 WebRTC 穿透泄漏）。
- **物理网卡旁路隔离实测 & Clash Verge `v2.6+` 零中断减负**：
  - **旁路实测**：校验/调试未激活订阅时，严禁直接切换在线主代理导致 AI 会话断联；应在临时目录拉起绑定物理网卡（如 `WLAN`）的独立端口 `verge-mihomo` 实例完成 `-t` 语法校验与 6~10 路并发 HTTPS 实测。
  - **UI 卡顿零中断治理**：Verge `v2.6+` 长期驻留卡顿主因是 WebView2 持续绘制流量贝塞尔曲线及后台高频全组测速；将 `url-test`/`fallback` 调为 `interval: 300, lazy: true`，通过生产命名管道发送 **`PATCH /configs` `{"log-level":"warning"}`** 热生效（禁发触发内核重载断流的 `PUT /configs`），日常托盘开启**「轻量模式」**即可零断网释放 ~600 MB WebView2 内存与 GPU 负载。

## 9. 多端托管订阅隔离、ECH 互斥、WebRTC 归零与校园网黑洞防误换 (v1.4 新增)
- **`ech-opts` 与 `client-fingerprint` 互斥铁律**：启用 `ech-opts: { enable: true }` 的代理节点**严禁同时配置 `client-fingerprint`**，否则触发 uTLS 握手冲突导致连接失败。
- **校园网 Cloudflare Anycast 黑洞定性与防误换门禁**：
  - 排查“节点全部报 error 但断掉后国内网站秒开（`223.5.5.5` ~27ms 零丢包）”时，先比对 NOC 24h 探针，警惕高校宽带出口对 CF Anycast 段的间歇性 4–8 分钟全段黑洞；
  - 批量测速替换订阅节点前，必须校验**候选池整体失败率**：若失败率 **`> 40%`**，说明处于出口波动/黑洞窗口，**严禁盲目覆盖现网订阅**。
- **Clash Verge 全局 `Script.js` 增强清单**：
  1. **WebRTC 彻底归零**：在通用分支与 CFPilot 分支的 `GEOSITE,cn` 之前，统一注入 **5 条 TCP + UDP STUN/TURN 拦截规则**（覆盖端口 `3478`、`3479`、`5349`、`19302` 及对应 `STUN/TURN` 特征），修改前必留 `.bak` 并经 `node -c` 与幂等断言校验；
  2. **Windows NCSI 直连 DoH & 假节点剔除**：补齐 NCSI 联网检测直连 DoH 防止系统托盘误报无网络；从 `url-test`/`fallback` 组自动过滤「剩余流量 / 套餐到期」类信息节点，消除启动 DNS 死锁；
  3. **运行态禁止直改**：严禁在 `clash-verge.exe` 运行时直接编辑 `profiles.yaml`（易被内存态覆写或引发配置损坏）。
- **公网订阅与本地容灾物理隔离**：
  - 机主专属订阅（`p01` / `VIP-Master-Primary`）与好友订阅（`f01~f10`）须从**本地归档分区、客户端卡片名、内部节点与测速组名**三层彻底隔离；
  - 第三方机场凭据仅允许在**本机全局 `Script.js`** 注入 `★防断自动容灾` 组（按 `★个人独享 → ★防断链式落地 → ★前置中转` 排序，`AI云边` 保持独立备用），**严禁写入 VPS 公网托管订阅**；好友端本地未做防泄露设置不影响机主内网与主链路，风险收敛于订阅链接防外泄（禁丢在线订阅转换站）。
- **Android `Clash Meta for Android` 对齐要点**：基于 `adb` 实测包名（区分主空间与「壶中界」工作资料 `user 10`）编写精准 `PROCESS-NAME` / 域规则；遇规则加载异常时检查并修复精简版 `GeoIP.dat`；含远程 `rule-providers` 的配置预检须预留约 `5s` 拉取 `.mrs` 规则集。
