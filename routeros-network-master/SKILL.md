---
name: routeros-network-master
version: 1.5.0
description: "MikroTik RouterOS v7 运维：192.168.8.x 命脉防护、假卡CID鉴伪卸载、Bridge Horizon、AdGuard/Suricata 联动与 PoLP。Trigger on: routeros, ros, mikrotik, 巡检路由, horizon, suricata, adguard, 远程防失联。"
license: Apache-2.0
metadata:
  version: v1.5.0
  author: Antigravity
---

# RouterOS & Edge NOC Master Suite (v1.5)

覆盖 MikroTik RouterOS (v7.25+) 架构运维、扩容假卡 CID 鉴伪与 Flash 灾备、二层硬件端口隔离 (Bridge Horizon)、WAN 新连接审计、M710q 边缘节点（Suricata IPS / AdGuard 双栈分流 / Vaultwarden）联动与 `192.168.8.x` 远程命脉保护。

---

## 1. 核心铁律（硬核防护红线）

1. **远程命脉通道最高保护**：`ether2`（`192.168.8.x` 二级网关）为唯一远程控制命脉。任何防火墙/路由/NAT 变更须置顶放行 `ether2`，且变更前后**强制执行 `verify_remote_safety.py` 五层探活自检**；
2. **SD 卡写损耗隔离与扩容假卡 CID 鉴伪铁律**：MIPS 架构严禁将 SQLite WAL 高频写库置于外置 MicroSD；若底层 CID 核验（如异常 `model`/`serial`）或断电后 NAND 地址回绕破坏 `sd1-part1` FAT32 目录项，**严禁格为 `ext4`、重新挂载或启用 The Dude**，必须执行 `/disk/set [find slot="sd1-part1"] mount-filesystem=no` 安全卸载并停用 Dude（监控收敛至 `noc`），将每日 `04:00` 备份切为板载 Flash 固定名原地覆写（`flash/AutoBackup-Emergency.{backup,rsc}` ~49KiB `<3%` 余量）配合 `noc` `03:00` 异地 `/export` 拉取；`v7.25+` 正品卡格式化统一用 `/disk/format`（旧 `/disk/format-drive` 已移除）；
3. **P2P 穿透与 TUN 仲裁**：TUN 代理须切至 `mixed` 或 `system` 堆栈，杜绝 `gvisor` 重打包引发 UDP 源端口漂移；
4. **PoLP 最小权限红线**：运维账号收敛在 `agent-operator`（`ssh,read,write,test,sensitive,api,rest-api`），封死 `!reboot,!policy,!password,!sniff,!winbox,!web` 并收紧 `address`；备份优先 `/export`；
5. **二层硬件端口隔离与零失效门禁**：同网桥从属口禁止用 L3 IP Filter 假隔离，强制配置二层 **Bridge Port Horizon** (`horizon=10`)；L3 匹配改用主网桥 (`bridge-lan`) + IP；巡检强制拦截 `invalid == true` 与 `packets == 0` 假阳性；
6. **WAN 审计、边缘 IPS 联动与三端容灾**：
   * `input` 链采用 `wan-new-input` 新连接审计链 + 两阶段 PSD 防误杀（`35/50`），淘汰 Port Knocking 与手工 `Clamp-MSS-for-PPPoE`（回归 PPPoE 动态协商）；`/ip/service` 收紧至受控内网；
   * `switch1` 硬件端口镜像（`ether1 -> ether4`）对接 M710q（`/opt/00~04` 五层规范目录）Suricata + `ips_ros_sync.py`；主路由 DHCP 下发主备 DNS（`192.168.188.2, 192.168.188.1`）并设 `/ipv6/nd advertise-dns=no` 防旁路，`AdGuardHome.yaml` 校园网分流 `'[/edu.cn/]...'` **必须加单引号**，Vaultwarden 注册验收后立即锁死 `SIGNUPS_ALLOWED=false`；
   * Windows 免密 SSH 连 `noc` 遇 Agent 拒签时传 `-o IdentityAgent=none -i ~/.ssh/id_ed25519`；断网/移机优先用 `offline_diag_snapshot.py` 100% 只读脱敏采集快照至 `E:\Internet\Messages\`。

---

## 2. 内置辅助工具链与意图映射

| 脚本 / 意图 | 核心功能与调用方法 |
| :--- | :--- |
| **`verify_remote_safety.py`** | 远程命脉五层探活（ARP/Ping/DNS/HTTP/Port）：`python scripts/verify_remote_safety.py` |
| **`diagnose_routeros.py`** | ROS 状态、SD 卡健康与内存巡检：`python scripts/diagnose_routeros.py` |
| **`check_p2p_mesh.py`** | P2P 穿透、DERP 中继与 Direct 诊断：`python scripts/check_p2p_mesh.py` |
| **排障 / 端口隔离 / IPS / AdGuard** | 查阅下方 `references/` 手册（含 SOP-01~10、离线只读快照与跳板巡检规范） |

---

## 3. 深度参考手册

* 📘 **标准排障 SOP 手册 (SOP-01 ~ SOP-10)**：[`references/routeros_ops_sop.md`](references/routeros_ops_sop.md)
* ⚡ **二层硬件卸载与端口隔离避坑手册**：[`references/hardware_offload_vs_firewall_pitfalls.md`](references/hardware_offload_vs_firewall_pitfalls.md)
* 🌐 **P2P 串流与穿透架构**：[`references/ROUTEROS_P2P_GUIDE.md`](references/ROUTEROS_P2P_GUIDE.md)
