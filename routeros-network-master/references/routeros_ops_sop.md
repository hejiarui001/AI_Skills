# RouterOS 关键排障标准作业程序 (SOP) 与脚本手册

本文档承载 `routeros-network-master` 技能的深层网络排障作业程序（SOP）、RouterOS 终端脚本及特定协议治理方案。

---

## SOP-01: MicroSD 卡 CID 鉴伪、扩容假卡安全卸载与 FAT32 自愈 (v1.5 升级)
* **故障特征**：系统日志突发 `file operation error`、`AutoBackup: SD Card write failed!`，磁盘出现幽灵损坏目录项或 `-EIO` 只读锁。
* **第一步 — 底层 CID 真伪核验（必做前置门禁）**：
  - 检查 `/disk/print detail` 中的硬件 `model`、`serial` 与实际可用块特征：
  - **扩容/假冒卡红线**（如现网查获 `model="asdfg 11/2026"`、`serial="0x00000012"`）：断电后扩容卡 NAND 地址回绕会永久破坏 FAT32 目录表！**绝对严禁对其执行 `ext4` 格式化、重新挂载或重新启用 The Dude**；必须立即：
    1. 停用 Dude（监控统一收敛至边缘节点 `noc`）：`/dude/set enabled=no`；
    2. 安全卸载假卡槽位：`/disk/set [find slot="sd1-part1"] mount-filesystem=no`；
    3. 将每日 `04:00` 备份脚本切换为板载 Flash 固定文件名原地覆写：`flash/AutoBackup-Emergency.{backup,rsc}`（合计约 `49 KiB`，占 `~1.9 MiB` 剩余 Flash `<3%`），配合 `noc` 每日 `03:00` 异地拉取 `/export` 形成零磨损双保险，直至更换正品高耐久工业卡。
* **第二步 — 确认正品高耐久卡后的 FAT32 恢复流程（RouterOS v7.25+ 语法）**：
  1. 停止依赖进程并剥离高频写库：`/dude/set enabled=no`；`/user-manager/database/set db-path=flash/user-manager5`；
  2. 执行格式化（**注意：RouterOS `v7.25.x` 已移除旧 `/disk/format-drive`，统一使用 `/disk/format`**）：`/disk/format [find slot="sd1-part1"] file-system=fat32`；
  3. 验证读写正常后再按需挂载非高频归档目录。

---

## SOP-02: 双轨自动化容灾备份部署
* **设计标准**：首选 MicroSD 卡，降级保板载 Flash，严防因外置介质脱机导致系统无备份。

```routeros
# Dual-Path Auto-Backup Script
:local dateStr [/system clock get date];
:local fileName ("AutoBackup-" . $dateStr);
:do {
    /system backup save name=("sd1-part1/backup/" . $fileName);
    /export file=("sd1-part1/backup/" . $fileName);
    :log info ("DualBackup: Successfully saved to SD card (" . $fileName . ")");
} on-error={
    :log warning ("DualBackup: SD card write failed, falling back to Flash!");
    /system backup save name=("flash/" . $fileName);
    /export file=("flash/" . $fileName);
}
```

---

## SOP-03: MobaXterm 与终端 SSH 语法报错清除
* **故障特征**：SSH 终端登录时弹出 `bad command name m (line 1 column 1)`。
* **根因**：MobaXterm 勾选了“Auto-detect terminal size”，在连接初期发送了转义探针 `ESC[6n`，被 RouterOS CLI 解释为命令报错。
* **治理方案**：进入 Session Settings -> Terminal settings -> 禁用自动探针与增强终端模式。

---

## SOP-04: The Dude 轮询鉴权失败风暴治理
* **故障特征**：Dude 服务突发每 5 秒生成一条 `login failure for user admin from 127.0.0.1 via local` 日志，塞满存储日志。
* **治理方案**：
  ```routeros
  /dude/set default-agent-user=admin default-agent-password=""
  /dude/agent/reset
  ```

---

## SOP-05: Tailscale P2P 直连与 Clash TUN 深度解绑
* **治理标准**：
  1. RouterOS 开启 UPnP 并在防火墙放通 STUN UDP `3478` 与默认 WireGuard UDP `41641`；
  2. Clash Verge 切换网络堆栈至 `mixed`，禁用 `gvisor` 对本地 UDP 源端口的双重重打包；
  3. 运行 `check_p2p_mesh.py` 核验 Android 平板与 PC 间的 `direct: true` 直连状态。

---

## SOP-06: 校园网/宽带 IPv6 无前缀委派 (PD) 路由限制诊断
* **故障特征**：PPPoE 下发了单个 `/64` 地址，但下级局域网设备无法通过 DHCPv6-PD 获取公网 IPv6 前缀。
* **治理方案**：在 RouterOS 启用 NDP 代理与 IPv6 Relay，或切换为 IPv6 NAT66 模式穿透局域网。

---

## SOP-07: 工业级最小权限控制 (PoLP) 与自动化运维账号 IAM 固化
* **核心原则**：严禁向用户索要或提议赋予 `full` 组等全量管理员权限；自动化运维必须收敛在专用受限组。
* **RouterOS `agent-operator` 组规约**：
  1. **组策略配置**：
     ```routeros
     /user/group/add name=agent-operator policy=ssh,read,write,test,sensitive,api,rest-api
     ```
  2. **权限白名单与黑名单对照**：
     * **放行 (Whitelist)**：`ssh,read,write,test,sensitive,api,rest-api`（满足 REST API 状态采集、`/export` 配置导出与受限指令执行）；
     * **剥离 (Blacklist)**：`!local,!telnet,!ftp,!reboot,!policy,!winbox,!password,!web,!sniff,!romon`（阻断硬重启、用户组修改、敏感密码哈希读取与网络抓包）；
  3. **备份权限边界治理**：
     * `/system/backup/save` 在 RouterOS v7 中因包含全系统用户密码哈希，执行必须具备 `password` 或 `policy` 策略，故 `agent-operator` 执行时会报 `not enough permissions (9)`；
     * 严禁通过将账号提升至 `full` 组来消除该报错；
     * 自动化备份统一调用 `/export file=...` 导出纯文本配置脚本（受 `sensitive` 放行支持），具备 100% 灾难恢复能力且不触碰系统密码哈希；
     * 若必须生成二进制 `.backup` 镜像，必须交由 RouterOS 原生计划任务（Scheduler 以管理员身份触发）或由网络管理员手动登录生成。


---

## SOP-08: 网桥从属端口二层 Horizon 隔离与规则失效审计
* **故障特征**：
  1. 在三层 Filter 配置端口隔离规则（如 `in-interface=ether2 out-interface=ether3 action=drop`），但数据包依然可以二层互通或计数器显示 `0 packets`；
  2. 规则被系统标记为红字或 `invalid: true`，报错 `use master instead (bridge-lan)`。
* **根因**：物理端口加入 Bridge 后三层属性被剥夺；且同网桥流量被交换芯片硬件卸载（Hw-Offload）直接二层线速交换，根本不上送 CPU 内核三层协议栈。
* **治理标准流程**：
  1. **二层硬件隔离生效**：
     ```routeros
     /interface/bridge/port/set [find interface=ether2] horizon=10
     /interface/bridge/port/set [find interface=ether3] horizon=10
     ```
  2. **三层从属口语法修复**：
     将所有在 `/ip firewall filter` 中直接指定物理从属口的规则，统一修正为 `in-interface=bridge-lan` 搭配 `src-address=<目标IP>`；
  3. **清理失效规则**：移除原三层无用的 L3 跨网桥端口双向丢弃规则；
  4. **运行全量健康断言**：运行自动化巡检，确认全表 `invalid: true` 数量彻底归零。

---

## SOP-09: WAN 新连接审计链 (wan-new-input)、M710q 硬件镜像 IPS 联动与三端容灾闭环

* **防火墙与链路收敛要点**：
  1. **废弃冗余机制**：清理失效 `pppoe-server`、冗余特定口 `NAT` 及高误报的 Port Knocking；禁用 Mangle 手工 `Clamp-MSS-for-PPPoE`，回归 PPPoE 动态 MTU/MSS 协商；
  2. **WAN 新连接审计 (`wan-new-input`)**：在 `input` 链对 `connection-state=new` 跳入 `wan-new-input`，依次配置可信管理列表 `Trusted_WAN_Mgmt`、ICMP 限速、两阶段二次确认 PSD 探测（如门限 `35/50` 防误杀）与末尾 `WAN drop` 兜底；
  3. **管理服务与账号收口**：`/ip/service` (`ssh`/`www`/`winbox`/`api`) 白名单收紧至受控管理网段（`192.168.188.0/24, 192.168.8.0/24`）并保持 The Dude `127.0.0.1` 回环；`antigravity` 账号（所属 `agent-operator` 权限组）`address` 绑定来源网段与单把 `ed25519` 公钥。
* **M710q 边缘节点 (`/opt/00~04`) 与 Suricata IPS 联动**：
  1. **目录标准化**：边缘节点统一收敛为 `/opt/00_infrastructure`、`01_networking`（含 `suricata/`）、`02_monitoring`、`03_dev_workspaces`、`04_data_backups`，清理过期遗留目录与家目录临时脚本；
  2. **硬件镜像与自动同步**：RouterOS 开启 `switch1` 端口镜像（`ether1 -> ether4`）送入 M710q 旁路网卡；`suricata` 联动 `ips_ros_sync.py`（变更前必先 `--dry-run` 校验）自动将高危攻击源写入 ROS 黑名单；
  3. **跨节点跳板采集**：当客户端经代理直连外网不稳定时，优先通过边缘节点执行单次聚合 SSH 采集，避免循环探测超时；
  4. **三端异地容灾**：主路由 `04:00`（正品 SD 卡归档，或假卡卸载态下原地覆写 `flash/AutoBackup-Emergency.{backup,rsc}`）→ M710q 拉取（`03:00`）+ 本地轻量快照（`03:10`，`backup.sh` 须 `--exclude` 大型 `syncthing/data` 与 Suricata 历史日志）→ 控制端 `pull_offsite_backup.py` 冷备至 `E:\Internet\Messages\05_Offsite_Backups\`。

---

## SOP-10: 边缘节点 AdGuard 双栈校园网分流、Vaultwarden 封口与只读离线故障快照 (v1.5 新增)
* **主备旁路 DNS 与防 IPv6 绕过**：
  1. 主路由 `/ip/dhcp-server/network` 下发主备 DNS `192.168.188.2, 192.168.188.1`（保障 M710q 维护重启时内网秒级回退主路由不断网）；
  2. 同步设置 `/ipv6/nd set [find] advertise-dns=no`，防止双栈终端直连公共 IPv6 DNS 绕过 AdGuard 过滤。
* **`AdGuardHome.yaml` 语法陷阱与防误杀白名单**：
  1. **强制单引号红线**：在 `upstream_dns:` 顶部配置校园网校内域名分流时，**必须加单引号**（如 `'[/edu.cn/]211.85.192.7'`）；裸写 `[/edu.cn/]` 会被 YAML 解析器识别为流式数组导致容器启动失败；
  2. **40 万级规则防误杀**：针对云存储/小程序/滑块验证码误封，在 `user_rules` 用高精度 `@@||domain^` 放行（如华为云 `obs.*.myhuaweicloud.com`/`grs.dbankcloud.*`、微信 `szlong.weixin.qq.com`/`wxa.wxs.qq.com`、网易易盾/阿里云滑块、`clientservices.googleapis.com`）；客户端开 Mihomo 代理时，`direct-nameserver` 若填入 `192.168.188.2` 必须并列 `223.5.5.5` 兜底，防止携机离开实验室断网。
* **Vaultwarden 注册封口铁律**：Caddy HTTPS 网关对齐 `DOMAIN` 并确认用户完成注册（核查 SQLite 主库 + WAL 日志 `users >= 1`）后，立即切换 `SIGNUPS_ALLOWED=false` 重建容器并向注册接口发反向探针（确认返回 `HTTP 400`）。
* **Windows 免密跳板与 100% 只读离线快照 (`offline_diag_snapshot.py`)**：
  - 从 Windows 调用 OpenSSH 免密连 `noc` 若遇系统/Bitwarden `ssh-agent` 拒签，显式附加 `-o IdentityAgent=none -i ~/.ssh/id_ed25519`（连主路由再跳 `ssh -n -i ~/.ssh/id_ros antigravity@192.168.188.1`）；
  - 断电移机或疑似故障时优先运行 `offline_diag_snapshot.py`（双通道只读采集本机网络栈 + `noc`/REST 兜底，自动将密钥字段脱敏为 `<REDACTED>` 并输出至 `E:\Internet\Messages\01_RouterOS_Reports\`）。

---

## SOP-11: 大陆环境脆弱性重评估、ROS/NOC 纵深收口与 Suricata 热重载 (v1.6 新增)
* **中国大陆 + 校园网真实环境重评估门禁**：
  - 全网扫描输出通用漏洞项后，严禁盲目照搬“一刀切关停/加严”清单；必须结合大陆运营商/高校 CERNET 出口（无公网 IPv4、GFW 主动探测、P2P/EasyTier 需求）重新定级为「真风险优先执行 / 可选收口 / 明确保留」，由用户逐项确认后再变更，防止误关运维通道或导致自锁。
* **账号与权限组精确辨析（防误报配置漂移）**：
  - RouterOS 唯一自动化运维**用户名**为 `antigravity`（绑定 `id_ros` Ed25519 公钥），其所属受限**权限组**为 `agent-operator`（非用户名）；审计脚本与文档核对时须区分两者，避免误判为“账号不一致”。
* **RouterOS 纵深收口清单（改前后必跑 `verify_remote_safety.py`）**：
  1. 补齐最小 **IPv6 防火墙**规则（默认拒入站非建立连接，仅放通 ICMPv6/DHCPv6 必要项）；
  2. 将 `neighbor discovery` 与 `mac-server`（MAC-WinBox/MAC-Telnet）收紧至受控内网接口列表；
  3. **SNMP 允许源 IP** 由 `/24` 网段收紧为单机 **`192.168.188.2/32`**（仅允许 ThinkCentre NOC / Zabbix 只读采集）；
  4. 清理 `/ip/service winbox` 白名单中过期的动态拨号公网 IP（如历史 PPPoE `/32`）。
* **ThinkCentre NOC (`192.168.188.2`) 加固与运维联动**：
  1. SSH 启用 **`PermitRootLogin no`**（方案 A），统一切换为 `antigravity` + `id_ed25519` 私钥免密登录，并同步指导改造用户的 **MobaXterm** 会话登录配置；
  2. `sudo` 凭据走 per-host Windows DPAPI 加密托管（独立密文 `.noc_sudo.dpapi` 与独立应用熵，隔离于 `E:\Internet\Messages\02_Network_Audit\`，支持 `--clear-noc` 清除）；
  3. Suricata 规则更新优先使用 **Unix socket 热重载**（避免重启丢包中断旁路监控）。
