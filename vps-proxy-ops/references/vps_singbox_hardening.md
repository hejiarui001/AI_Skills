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
   - UFW：`default deny incoming`，仅放行 `22/tcp (LIMIT IN)` 与 `443/tcp (ALLOW IN)`，部署后必须做外网正反例测试。
3. **Stage 3（官方 `sing-box` + REALITY）**：
   - 仅从 GitHub Releases 拉取官方二进制并校验 SHA256；以系统用户 `sing-box` (`CAP_NET_BIND_SERVICE`) 托管于 systemd；
   - 从 VPS 实地测速候选伪装域名（要求 `TLSv1.3` + `h2` + `HTTP 200` + 低 RTT），反向证伪时从本机发起无 ShortID TLS 1.3 探针，核验返回真实目标证书链；
   - 若 VPS 为纯 IPv4 架构，禁用 `sing-box` IPv6 解析/出站，避免日志刷屏 `cannot assign requested address`。

## 3. 多槽位隔离与防滥用围栏
- **服务端**：启用 `sniff`，强制 `bittorrent` 与 `ip_is_private` 走 `reject`；对外分享槽位（`reserved-peer-*`）配置 `auth_user` 路由规则，仅放行白名单域名与 DoH，其余流量 `reject`。
- **客户端**：统一锁死 `GLOBAL -> [DIRECT]` 防止误开全局吸干流量，下载器/BT/国内进程直连，`MATCH,DIRECT` 兜底；敏感配置与节点账本仅存外部私有目录（如 `E:\Internet\Messages\`），严禁入 Git。
- **DNS 泄露守护**：定期检查本机网卡 DNS、IPv6 绑定状态与代理分流规则，异常时触发桌面置顶告警。
