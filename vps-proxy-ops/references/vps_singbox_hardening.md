# VPS 加固、`sing-box` 围栏与 DNS 泄露防护手册

## 1. 控制端零落盘内存鉴权
- **Win32 桌面穿透**：后台子进程弹窗前调用 `OpenDesktopW("default", 0, False, 0x01FF)` + `SetThreadDesktop(h_desk)`，配合 `SetProcessDpiAwareness` 与 `topmost`，避免弹窗被 Session 隔离吞没。
- **凭据生命周期**：密码仅驻留内存完成 SSH/REST/sudo 握手后立即释放；严禁写入临时文件、环境变量或日志。

## 2. 三阶段安全加固标准流程
1. **Stage 1（OS 与内核）**：卸载 `snapd`/`lxd`，升级内核并固化 `/etc/sysctl.d/99-vps-tuning.conf`：
   - `net.core.default_qdisc = fq`
   - `net.ipv4.tcp_congestion_control = bbr`
   - 小内存主机（<= 1GB RAM）将 TCP `rmem`/`wmem` 上限封顶 `16777216` (16MB) 防 OOM。
2. **Stage 2（UFW 与 SSH 收口）**：
   - `/etc/ssh/sshd_config.d/00-antigravity-hardening.conf`：`PermitRootLogin no`、`PasswordAuthentication no`、`KbdInteractiveAuthentication no`、`AllowUsers <agent_user>`；
   - UFW：`default deny incoming`，仅放行 `22/tcp (LIMIT IN)` 与 `443/tcp (ALLOW IN)`（直连 REALITY 裸露基线；若前挂 Cloudflare 源站隐身，按第 6 节收口为 `cf-only-443` 仅放行 CF `15 IPv4 + 7 IPv6` 网段），部署后必须做外网正反例测试。
3. **Stage 3（官方 `sing-box` + REALITY）**：
   - 仅从 GitHub Releases 拉取官方二进制并校验 SHA256；以系统用户 `sing-box` (`CAP_NET_BIND_SERVICE`) 托管于 systemd；
   - 从 VPS 实地测速候选伪装域名（要求 `TLSv1.3` + `h2` + `HTTP 200` + 低 RTT），反向证伪时从本机发起无 ShortID TLS 1.3 探针，核验返回真实目标证书链；
   - 若 VPS 为纯 IPv4 架构，禁用 `sing-box` IPv6 解析/出站，避免日志刷屏 `cannot assign requested address`。

## 3. 多槽位隔离与防滥用围栏
- **服务端**：启用 `sniff`，强制 `bittorrent` 与 `ip_is_private` 走 `reject`；对外分享槽位（`reserved-peer-*`）配置 `auth_user` 路由规则，仅放行白名单域名与 DoH，其余流量 `reject`。
- **客户端**：统一锁死 `GLOBAL -> [DIRECT]` 防止误开全局吸干流量，下载器/BT/国内进程直连，`MATCH,DIRECT` 兜底；敏感配置与节点账本仅存外部私有目录（如 `E:\Internet\Messages\`），严禁入 Git。
- **DNS 泄露守护**：定期检查本机网卡 DNS、IPv6 绑定状态与代理分流规则，异常时触发桌面置顶告警。

## 4. `ProxyJump` 跳板巡检与 DNS 泄露闭环 (v1.1 新增)
- **跳板单次聚合采集**：本机经代理直连 VPS SSH 易受路由切换或校园网干扰，推荐先确认内网跳板（如 `noc` -> `VPS:443` 连通），再通过一次 `ssh -J <jump_host> <vps>` 聚合输出 `sing-box` 状态、`journalctl -n 80 --no-pager` 与错误统计，避免多轮零碎 SSH 会话触发超时或风控。
- **教育网/内网 DNS 泄露排查 (`dns_guard.py`)**：
  1. 巡检出口 IP 符合落地节点（如 `23.238.22.145`）但仍检测到境内/教育网 DNS 时，优先核查物理网卡/WSL 虚拟网卡是否继承了 DHCP 下发的境内 DNS、IPv6 DNS 未接管或 Mihomo `dns.nameserver-policy` / `fake-ip` 绕过；
  2. 巡检报告与快照严格落盘至外部私有目录（如 `E:\Internet\Messages\RackNerd_VPS\audits\`），严禁写入工作区或入 Git。

## 5. Google 动态 GeoIP“送中”解封与原生 IPv6 / WARP 双栈精细分流 (v1.3 新增)
- **故障机理**：Google 采用基于终端遥测（手机 GPS/国内 Wi-Fi BSSID/`zh-CN`）的独立动态 GeoIP 库。高复用机房 IPv4（如 `AS36352`）乃至 Cloudflare WARP 共享 IPv4（`104.28.x.x`）常在 `ipinfo.io` / YouTube 仍显示 `US` 时被 Google 标记为 `CN/HK`（`hkredirect`），导致 AI Studio / Gemini API / Antigravity 报 `HTTP 400 User location is not supported (FAILED_PRECONDITION)`。
- **双轨纯净 US IPv6 出站架构**：
  1. **首选 — 机房免费原生 `/64 IPv6` 直出**（如 RackNerd LA DC-03 工单免费申请，SolusVM 核准网关与前缀）：
     - 传统镜像（无 `netplan`）写入 `/etc/network/interfaces` 并 `ifquery` 校验；清除 `/etc/sysctl.conf` 禁用项，在 `/etc/sysctl.d/99-vps-tuning.conf` 固化 `accept_ra = 0` 与 `use_tempaddr = 0`；
     - 核验 UFW `IPV6=yes`、`default deny incoming`，双栈仅放通 `22/tcp (LIMIT)`、`443/tcp` 及受控落地端口，并在 `sing-box` 保留全局入站 `::/0` 兜底 `reject`。
  2. **冷备 / 纯 IPv4 母鸡兜底 — `sing-box` 原生用户态 WireGuard `warp-ep`**：
     - 不装宿主机 `warp-cli`、不改内核路由与 UFW，直接在 `sing-box` `endpoints` 配置 `warp-ep`（`mtu: 1280`，经 IPv4 `162.159.192.1:2408` 隧道取专用美西 `2a09:bac...` IPv6 出口）。
- **精细双栈分流与预检防覆盖门禁**：
  - 全局默认 `dns.strategy = "ipv4_only"`（必须向既有 `dns.servers` 追加 `dns-local`，严禁整块覆盖既有 `dns` 键），普通网页与 `www.google.com` 搜索保持原生 IPv4 `direct`（规避共享 `/64` IPv6 或 WARP 触发搜索验证码）；
  - 仅对 Google AI / Gemini（14 域）、YouTube（6 域）、OpenAI / ChatGPT（4 域）下发 `action: "resolve", strategy: "prefer_ipv6"` 指向原生 IPv6 `direct`（或 `warp-ep`）；外放槽位 `reserved-peer-*` 严格限制在 `auth_user` 白名单子集内不越界；
  - **预检与脚本联动**：生产切换前必在 `/tmp` 起独立端口 `sing-box` 实例，用 `https://www.cloudflare.com/cdn-cgi/trace`（勿用对 WARP 限流 `429` 的 `ipinfo.io`）与 AI Studio 实测通过后再原子替换；`manage_peers.py` 增删槽位时必须检测并保留双栈分流规则，防止重置回单栈模板。

## 6. Cloudflare + 源站 mTLS 隐身架构、DPAPI 一键授权与代理隧道 (v1.4 新增)
- **源站彻底收敛与双向 mTLS**：
  1. Caddy 仅监听 `127.0.0.1:8443`，配置 `auto_https off`（关闭 `80` 端口）与 `admin off`；启用 Cloudflare Authenticated Origin Pulls 双向 mTLS 强校验，无客户端证书直连源站直接拒连 (`rc=56`)；
  2. UFW 将 `443/tcp` 严格锁定为 Cloudflare 官方 `15 IPv4 + 7 IPv6` 网段（`cf-only-443` 规则共 22 条），直连源站 `80/443/8443/2053/2083/2087/2096` 公网探测全部 `TIMEOUT`，仅保留 `22/tcp (LIMIT)`；
  3. **`admin off` 重启避坑**：`systemctl reload caddy` 必定失败；修改 Caddyfile 须使用 `setsid nohup` 脱离终端执行「配置校验 → 重启 → 双端探活验证 → 失败自动回滚」原子脚本。
- **Cloudflare 边缘安全与响应头核验**：
  - 启用 `Full (strict)` + `TLS 1.3` + `Always Use HTTPS` + `ECH` + 6 端口 Origin Rule（`443/2053/2083/2087/2096/8443`）+ WAF (`protect-sub-endpoint`) + `DNSSEC DS`（验证 `AD=True`）；
  - 补齐权威 DNS `SPF`（`TXT v=spf1 -all`）与 `_dmarc`（`TXT v=DMARC1; p=reject;`）；
  - **HSTS 常见误配**：若 Edge Certificates 的 `Max Age Header` 停在 `0 (Disable)`，边缘仅返回 `x-content-type-options: nosniff` 而**不会发送 `Strict-Transport-Security`**，须设为 `6 months (15552000/15768000)` + `Include subdomains`（暂不勾 `Preload`）；
  - **WAF 探测 UA 陷阱**：访问订阅端点须显式携带 `clash-verge/v2.6.0` 或 `ClashMetaForAndroid/2.11.39.Meta`；在 VPS 拉取 CF 官方 IP 段必须用 `curl -fsSL`（Python 默认 UA 会触发 `403`）。
- **per-host Windows DPAPI 一键确认托管与代理隧道**：
  - 遵循分层凭据分工：SSH 密钥统一走 Bitwarden 审批；API Token 与各主机 `sudo` 密码（如 VPS、ThinkCentre NOC、CF 只读 Token）使用 **per-host Windows DPAPI** 加密存储（独立密文路径 + 独立应用熵，隔离于外部 `E:\Internet\Messages\` 目录，零明文落盘、不碰 Bitwarden 本体，支持 `--clear-sudo` / `--clear-noc` / `--clear-token` 覆写清除）；弹窗提供「确认授权 / 手动输入 / 拒绝」一键交互；
  - 控制端 `vps_ssh.py` / `ssh_proxy_tunnel.py` 默认经本地 `127.0.0.1:7897` HTTP CONNECT 转发 SSH（支持 `VPS_SSH_PROXY` 覆写，代理未监听时自动回退直连）。
- **`inspect_vps.py` `warn` 级别日志噪声分类**：
  - 生产 `sing-box` 运行在 `log_level: warn`（配合 `journald 150M / 14day`）时，不记录 `INFO` 单连接明细，巡检须提示级别语义而非误报“无合法连接”；
  - 将非故障噪声拆解为 `mux_eof`、`ws_close`、`dns_fail`（`NXDOMAIN`/`empty result`/`SERVFAIL`）、`dial_timeout` 四类计数，仅保留真正的未分类 `ERROR` 与 `reject` 告警；公网直连 `443` 超时自动标注为 `cf-only-443 物理阻断预期表现`。
