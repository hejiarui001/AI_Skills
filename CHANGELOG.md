# AI Skills Changelog & Version Archive

> **仓库地址**：`https://github.com/hejiarui001/AI_Skills`  
> **Releases 页面**：`https://github.com/hejiarui001/AI_Skills/releases`  
> **设计原则**：正文 `SKILL.md` 保持最小 Token 负荷；历史原版全文与阶段快照通过 **Git Tags + GitHub Releases + 本台账** 永久封存，按需毫秒级调阅、零日常上下文开销。

---

## [v5.0.0] - 2027-01-01 (接入 `meta_skill` SSOT 控制面 + `ECC` 安全/审查拆借 + 技能库瘦身至 20 项)

**Tag**: `v5.0.0` (待人工复核后打标推送) | **迁入压缩 (1 项)**: `graphify` (`1.0.0`, 897L→`<80L`) | **移入冷库 (2 项)**: `gcp-bigdata-suite`, `google-sync-guard` (`E:\Tools\Cold_Skills\`) | **删除 (3 项 + 1 重复)**: `notebook-data-science`, `divergent-search-guide`, `git-worklog-reporter`（及 `~/.claude/skills/easyeda-api`） | **升级 (5 项)**: `skills-navigator` (`1.14.0 -> 2.0.0`)、`accidental-data-loss-prevention` (`1.2.0 -> 1.3.0`)、`engineering-debug-verify` (`1.0.0 -> 1.1.0`)、`managing-python-dependencies` (`1.1.0 -> 1.2.0`)、`session-checkpoint-advisor` (`1.5.0 -> 1.5.1`)

<details open>
<summary>🧭 确立 `Dicklesworthstone/meta_skill` (`ms` v0.4.1) 统一控制面、合入 `affaan-m/ECC` 精选规则、清零 `~/.claude/skills/` 冗余副本</summary>

* **`meta_skill` (`ms` v0.4.1) 控制面落地**：SHA256 校验预编译 Windows x64 包后部署至 `~/.local/bin/ms.exe`（Windows 锁定 `v0.4.1`，规避上游 `v0.4.2` `publication.rs` 对只读句柄调用 `sync_all()` 触发 `os error 5` 回归），全局初始化关闭外网遥测/自动同步（`auto_check=false`, `cm=false`, `ru=false`, `agent_mail=false`），`skill_paths.global` 唯一指向 `~/.gemini/config/skills/`，保持 `mcp_config.json` 零常驻 MCP。
* **清理重复与冷归档**：移除 `~/.claude/skills/easyeda-api`（746L 重复）与 3 项通用低价值技能；将 `gcp-bigdata-suite` 与 `google-sync-guard` 无损移入冷库 `E:\Tools\Cold_Skills\`（零常驻 Token）；全量快照留存于 Git Tag `v4.8.0` 及 `G:\Data\Backups\skills_pre_metaskill_20270101\`。
* **`graphify` (`v1.0.0`) 精炼迁入**：原 897L `SKILL.md` 下沉为 `references/full_workflow_guide.md` 并修复相对链接，新增 `<80L` 主入口，移除 `~/.claude/skills/graphify` 臃肿副本并更新 `~/.claude/CLAUDE.md`。
* **`ECC` (`affaan-m/ECC`) 精选拆借（未跑全量安装脚本、未改全局 Hook）**：
  - `accidental-data-loss-prevention` (`v1.3.0`) / `command_guardrail.py` (`v1.2.0`) 新增 `DENY_SECRET_LEAK_IN_CMD`（硬拒明文 API Token 字面量）与 `APPROVE_GIT_NO_VERIFY`（拦截 `--no-verify` 绕过 Hook）；矩阵文档补入 AgentShield 只读审计命令；
  - `engineering-debug-verify` (`v1.1.0`) 新增 `references/ecc_review_security_checklist.md`；
  - 完成 `~/.claude/` AgentShield 只读基线扫描（`B / 78/100`，Secrets `100`、Hooks `100`、MCP `100`）。
* **门禁与职责对齐**：`skills-navigator` (`v2.0.0`) 与 `verify_release_gate.py` (`v2.3.0`) 对齐 4 领域 20 项技能并新增 `ms_cli_available` 探针；`managing-python-dependencies` (`v1.2.0`) 增补 Windows `uv` LTS `--python 3.12` 钉死规则；`session-checkpoint-advisor` (`v1.5.1`) 明确与 `ms` 的分工边界。`invoice-audit-master` (`v1.14.2`) 保持 100% 独立零改动。

</details>

---

## [v4.8.0] - 2026-12-30 (12-20 ~ 12-30 22 场会话复盘 · 新增 `astro-site-ops` + 八大技能升级 + 门禁 `v2.2` & 描述瘦身)

**Tag**: `v4.8.0` | **新增技能 (1 项)**: `astro-site-ops` (`1.0.0`) | **升级技能 (8 项)**: `vps-proxy-ops` (`1.3.0 -> 1.4.0`)、`routeros-network-master` (`1.5.0 -> 1.6.0`)、`embedded-engineering-master` (`2.9.0 -> 2.10.0`)、`easyeda-api` (`1.3.0 -> 1.4.0`)、`pc-maintenance-master` (`2.5.0 -> 2.6.0`)、`workspace-ops-audit` (`1.1.0 -> 1.2.0`)、`accidental-data-loss-prevention` (`1.1.0 -> 1.2.0`)、`skills-navigator` (`1.13.0 -> 1.14.0`)

<details open>
<summary>🚀 沉淀 CF mTLS 隐身、DPAPI 分层授权、大陆安全重评估、双主控硬件体检、EasyEDA 隐私边界、Astro 5 个人站与门禁 v2.2</summary>

* **新增 `astro-site-ops` (`v1.0.0`)**：沉淀 `06_Personal_Website`（Astro 5 + Pagefind + KaTeX + Mermaid + Pages CMS + Canvas `/arcade/` + GitHub Pages）架构基线、本地构建/搜索核验、单仓库 Fine-Grained PAT 原地发帖、EasyEDA 隐私联动与 GitHub Actions 验收清单。
* **`vps-proxy-ops` (`v1.4.0`)**：沉淀 Caddy `127.0.0.1:8443` (`auto_https off` / `admin off` + `setsid nohup` 回滚) + CF Authenticated Origin Pulls 双向 mTLS + UFW `cf-only-443`（15v4+7v6，同步澄清 Stage 2 基线边界）、CF `ECH` / 6 端口 Origin Rule / WAF UA / `DNSSEC`/`SPF`/`DMARC`/`HSTS`（警惕 `max-age=0` 仅发 `nosniff`）、`inspect_vps.py` `warn` 噪声分类、per-host Windows DPAPI 一键确认托管、`127.0.0.1:7897` SSH 代理隧道、`ech-opts` 与 `client-fingerprint` uTLS 互斥、校园网 CF Anycast 黑洞 `>40%` 防误换门禁、WebRTC 5 条 TCP+UDP STUN/TURN 规则、NCSI 直连 DoH、假节点剔除、`p01` / `f01~f10` 三层隔离及 Android `Clash Meta` 包名规则与精简 `GeoIP.dat`。
* **`routeros-network-master` (`v1.6.0`)**：新增 `SOP-11` 大陆/校园网脆弱性重评估门禁、明确区分用户名 `antigravity` 与权限组 `agent-operator`（同步修正 `SOP-09` 历史表述）、ROS 纵深收口（最小 IPv6 防火墙、`neighbor`/`mac-server` 限内网、SNMP 缩至 `192.168.188.2/32`、清理拨号公网 `winbox` 旧白名单）、ThinkCentre NOC `PermitRootLogin no` + MobaXterm 改造、Suricata Unix socket 热重载与 per-host DPAPI `sudo` 托管。
* **`embedded-engineering-master` (`v2.10.0`)**：沉淀 `STM32 + ESP32-S3` 双主控硬件体检（USB `D+/D-` 极性、16-Pin Type-C 正反插分连双机 vs Hub、双机 SPI `LINK_ESP_RDY` 握手脚与 ESP32-S3 禁区脚、`WROOM-1U` IPEX 外接天线下方保留完整 `GND` 参考地、`EN` 分压计入 `1MΩ` 内部下拉与钳位、立创 B2B 公母配对与高度核验）。
* **`easyeda-api` (`v1.4.0`)**：新增多团队隐私边界（默认禁读硬件团队私有工程，仅公开授权清单并标注 `CERN-OHL-S v2` 等开源协议）与全板网表电气体检流程。
* **`pc-maintenance-master` (`v2.6.0`)**：新增 PowerToys `settings.json` UTF-8 BOM 导致 `LightSwitch` 等模块重启复位修复、Bitwarden/DPAPI 个人凭据分工基线，以及 Android `adb offline` 与工作资料（壶中界 `user 10`）风控排查要点。
* **`workspace-ops-audit` (`v1.2.0`)**：补充 Git 缺失历史 `blob` 仓外定向注入与 `git gc` 压缩瘦身、过期 0 字节 `.git/index.lock` 安全清理，以及外部非 Git 目录“零删数据 + 顶层收敛 + 根索引 `README.md`”无损整理范式。
* **`accidental-data-loss-prevention` (`v1.2.0`)**：`command_guardrail.py v1.1.0` 新增 `vps` 域与 2 条 `DENY_HARD` 规则（拦截 `admin off` 源站 `systemctl reload caddy` 与直写运行中 Clash Verge `profiles.yaml`），自检扩至 `35/35`。
* **`skills-navigator` (`v1.14.0`)、门禁 `v2.2.0` 与全库精炼**：`verify_release_gate.py v2.2.0` 纳入全库 `references/*.md` 相对死链扫描；无损精炼 12 项技能 `description` 回收 `~450 B` 常驻预算；全库扩至 24 项，同步更新 `DOMAINS`、`prompt_matrix.md`、`README.md`（补齐 `v4.6~v4.8` 里程碑）、`ARCHITECTURE.md` 与 `docs/tutorials/`，并统一 `LF` 换行。

</details>

---

## [v4.7.0] - 2026-12-20 (RoboMaster 开源架构 & FreeRTOS + STM32 生产硬规约蒸馏 · 静态审查器扩展)

**Tag**: `v4.7.0` | **升级技能 (2 项)**: `embedded-stm32-rules` (`1.11.0 -> 1.12.0`)、`embedded-engineering-master` (`2.8.0 -> 2.9.0`)

<details open>
<summary>⚙️ 吸收 RM 社区 7 大标杆架构（`basic_framework` / `Meta-Embedded-NG` / `RoboWalker` / `SRML` / `sp_middleware` / `LibXR` / `PID&INS`）与 FreeRTOS 8 大硬规约</summary>

* **`embedded-stm32-rules` (`v1.12.0`)**：
  - 新增 [`references/freertos_stm32_hardening.md`](embedded-stm32-rules/references/freertos_stm32_hardening.md)：固化 `TIM6/7` 时基分离、`NVIC_PRIORITYGROUP_4` 双区红线（`<5` 禁 OS API）、静态内存优先、`TaskNotification` / `StreamBuffer` / `Mutex` 同步阶梯、`vTaskDelayUntil` 绝对周期、`configCHECK_FOR_STACK_OVERFLOW=2` 与 FPU Lazy Stacking、临界区延迟、STM32H7 D-Cache/MPU 与 C++ `-fno-exceptions -fno-rtti`；
  - 新增 [`references/rm_control_and_bus_patterns.md`](embedded-stm32-rules/references/rm_control_and_bus_patterns.md)：沉淀 `CANRegister` 回调路由 + `void *id` 反向归属指针、DJI 4 合 1 `sender_assignment` 帧聚合、达妙 DM4310 MIT `float_to_uint` 定点打包、`DWT_GetDeltaT()` + 位掩码 `PID_Improvement_e`、多圈过零与 RLS 功率缩放、集中式 `Daemon` 软狗表、固定槽 Pub/Sub 及 `Class_FSM` 零堆模式；
  - 升级 `scripts/check_c_embedded_rules.py`：新增 ISR 内非 `FromISR` FreeRTOS API 与 Mutex 拦截、控制环 `vTaskDelay` 漂移告警、C++ 裸 `new`/`delete` 与异常关键字检测，并内置 `--self-test` 单测套件（12 项用例）。
* **`embedded-engineering-master` (`v2.9.0`)**：
  - 在阶段 2 编码军规与第 3 节路由表接入 FreeRTOS 硬规约与 RM 总线/控制参考手册，保持正文 `<70` 行。
* **外部留存六维解剖 SOP**：
  - 在 `G:\Data\Windows\Documents\01_Embedded_Hardware\Embedded_Repo_Anatomy_And_Distillation_SOP.md` 建立后续工程投喂解剖清单、评分卡片与 7 大参考仓库台账。

</details>

---

## [v4.6.0] - 2026-12-20 (8 大开源 Agent 项目全景蒸馏 · 新增 `engineering-debug-verify` + 四大技能升级 + 零常驻 FTS5 记忆 & ARTEX 三级护栏)

**Tag**: `v4.6.0` | **新增技能 (1 项)**: `engineering-debug-verify` (`1.0.0`) | **升级技能 (4 项)**: `session-checkpoint-advisor` (`1.4.0 -> 1.5.0`)、`accidental-data-loss-prevention` (`1.0.0 -> 1.1.0`)、`embedded-engineering-master` (`2.7.0 -> 2.8.0`)、`skills-navigator` (`1.12.0 -> 1.13.0`)

<details open>
<summary>🧠 蒸馏吸收 `superpowers` / `claude-mem` / `ARTEX` / `sculta` 高价值原语，保持零常驻内存与前缀精简</summary>

* **新增 `engineering-debug-verify` (`v1.0.0`)**（蒸馏自 `obra/superpowers`）：
  - 固化交付前五步实证门禁 (`Identify -> Run -> Read -> Verify -> Claim`)、四阶段根因追踪（衔接二轮熔断）、`Global Constraints` 约束块及双阶段审查 (`Spec Compliance -> Code Quality`)，深度手册下沉至 `references/superpowers_distilled_playbook.md`。
* **升级 `session-checkpoint-advisor` (`v1.5.0`)**（蒸馏自 `thedotmack/claude-mem`）：
  - 新增零常驻跨会话记忆脚本 `scripts/session_memory_index.py`（SQLite `FTS5 unicode61` + 中文 `LIKE` 混合兜底），实现 `search -> timeline -> get` 三层渐进式披露与 `export-digest` 蒸馏快照；DB 隔离在 `~/.gemini/cache/session_memory/memory_fts.db`，强制跳过发票与 `Internet/Messages` 并执行凭据/代理/证件号脱敏。
* **升级 `accidental-data-loss-prevention` (`v1.1.0`)**（蒸馏自 `BaaRai/ARTEX`）：
  - 新增确定性预检脚本 `scripts/command_guardrail.py`（`32/32` 自检通过），落地 `DENY_HARD` (exit `2`) / `REQUIRE_APPROVAL` (exit `1`) / `ALLOW` (exit `0`) 三级护栏矩阵，涵盖 `192.168.8.x`/`ether2` 命脉、PoLP 越权、`RemotePC_Service`/`lmgrd`/`Bitwarden`、发票原件、未授权写桌面与高危 SQL/云/Git/硬件操作。
* **升级 `embedded-engineering-master` (`v2.8.0`)**（按需接入 `wrong-nebula/sculta`）：
  - 新增 `references/sculta_3d_enclosure_ondemand.md`，配合工作区 `01_Embedded_Hardware/Tools_Sculta_3D/`（`sculta-3d 0.4.7` WASM CLI，`npx.cmd` 跨平台封装，默认不写入全局 `mcp_config.json`）。
* **升级 `skills-navigator` (`v1.13.0`) 与 SSOT 同步**：
  - 全库扩展至 23 项技能，同步更新 `DOMAINS`、`prompt_matrix.md`、`README.md`、`ARCHITECTURE.md` 与治理教程；完整复盘与可重复蒸馏 SOP 归档于 `G:\Data\Windows\Documents\04_System_Automation\OpenSource_Agent_Distillation_2026-12\`。

</details>

---

## [v4.5.0] - 2026-12-18 (全量 139 场会话与 24 版本全景复盘 · 八大技能实战升级 + 发布门禁 v2.1 + 跨领域全局蒸馏)

**Tag**: `v4.5.0` | **升级技能 (8 项)**: `vps-proxy-ops` (`1.2.0 -> 1.3.0`)、`routeros-network-master` (`1.4.0 -> 1.5.0`)、`easyeda-api` (`1.2.0 -> 1.3.0`)、`embedded-engineering-master` (`2.6.0 -> 2.7.0`)、`pc-maintenance-master` (`2.4.0 -> 2.5.0`)、`workspace-ops-audit` (`1.0.0 -> 1.1.0`)、`session-checkpoint-advisor` (`1.3.0 -> 1.4.0`)、`skills-navigator` (`1.11.0 -> 1.12.0`)

<details open>
<summary>🚀 基于 12-05 ~ 12-19 全部新增实战会话与云端 24 版本演进复盘的系统性升级</summary>

* **网络与云端网关域（2 项升级，清除过时矛盾）**：
  - **`vps-proxy-ops` (`v1.3.0`)**：移除 Mihomo `v1.19+` 已废弃的顶层 `global-client-fingerprint`，改为节点级 `client-fingerprint: chrome`；沉淀 Google 动态 GeoIP“送中”（`400 FAILED_PRECONDITION`）解封方案——保持全局 `ipv4_only` 与常规搜索原生 IPv4 `direct`，仅对 Google AI / YouTube / ChatGPT 下发 `prefer_ipv6` 走机房原生 `/64 IPv6 direct`（`warp-ep` IPv6 冷备，`/tmp` `cdn-cgi/trace` 隔离预检并防 `manage_peers.py` 覆盖）；固化 CFPilot 禁用 `XHTTP` 改纯 `VLESS+WS` + 大陆纯 `HKG` 优选入口、将防泄漏与纯 IP 国内 DoH 收敛入全局 `Script.js` 防重导丢失、物理 `WLAN` 隔离实测及 Verge 命名管道 `PATCH` 零中断减负；
  - **`routeros-network-master` (`v1.5.0`)**：对齐 RouterOS `v7.25+` `/disk/format` 语法；固化扩容/假冒 MicroSD 卡底层 CID 鉴伪、禁 `ext4`/禁 Dude、`mount-filesystem=no` 安全卸载与板载 Flash 固定名 `AutoBackup-Emergency` 原地覆写双轨规约；新增 `offline_diag_snapshot.py` 只读脱敏快照、Windows `-o IdentityAgent=none` 跳板规范及 `SOP-10`（AdGuard `'[/edu.cn/]'` 单引号校园网分流、ROS `/ipv6/nd advertise-dns=no` 与 Vaultwarden 注册封口）。
* **嵌入式与硬件设计域（2 项升级）**：
  - **`easyeda-api` (`v1.3.0`)**：沉淀 97 器件实板 A4 原理图与严格 0-DRC 规范——连线前实物封装/静态vs动态数码管核验、全坐标 `50 mil`（`5` 单位整数网格）清零 `NETOBJECTONGRID`、A4 图框内分区正交纯导线（消除每段线红蓝重叠标签）、未用输出/DP 脚 `setState_NoConnected(true)`，以及 `800ms` `JLCEDA` 网表预刷断言 + 分步严格 DRC + 截图目视复核；
  - **`embedded-engineering-master` (`v2.7.0`)**：新增 24V 中大功率同步降压（`120W` / `5~10A`）物理规范——核准原厂 OPN 封装后缀（`MP9928GF` `TSSOP-20EP` vs `GL` `QFN`）、`VCC2` 高压接地与 `SENSE <= 28V` 共模采样、`2410 125V` 一次性慢熔保险丝（严禁低压 PPTC）+ 双向 `SMCJ28CA` + 液态电解热插拔阻尼、`1770` 一体成型电感、免费 4 层 `1oz` 板 **SMT 镀锡紫铜载流条（分段开钢网）**，以及立创 `C` 码防粘贴串行/EIA 容值核验与无冻结窗格多表 BOM 排版。
* **主机运维与元治理域（4 项升级 + 七重门禁 `v2.1`）**：
  - **`pc-maintenance-master` (`v2.5.0`)**：新增 `Bitwarden` 桌面端（`\\.\pipe\openssh-ssh-agent` 管道宿主）禁杀保护红线、16GB 内存 `Commit Charge` 四维压降（孤儿 sidecar 清扫、WebView2 轻量模式、PowerToys 0MB 右键分级、Chrome `Memory Saver=Maximum` + `uBlock Origin Lite` + `On click` 降权与 `uv cache clean`）及外置 SSD `EventID 225` 句柄取证弹出；
  - **`workspace-ops-audit` (`v1.1.0`)**：新增 `.git/objects/pack/*.pack` 丢失时的仓外显式 `-c http.proxy=... clone --bare` 无损恢复规约与双击 `.pyw` 上位机 `.venv` 脱水防静默闪退检查；
  - **`session-checkpoint-advisor` (`v1.4.0`)**：新增「云端私密库脱敏 Markdown 归档（过滤 `scratch/.venv` 与敏感发票 PDF）+ 本地 `brain/` 分级选择性轻量化清理」SOP，明确 UI `Archive` 与物理 `DeleteConversation` 边界；
  - **`skills-navigator` (`v1.12.0`)**：`verify_release_gate.py` 升级至 `v2.1.0`（新增第 7 重校验：强制 `README.md` 与 `ARCHITECTURE.md` 顶栏版本对齐 `CHANGELOG.md` 最新版），联动更新 4 份领域实战教程并完成跨领域全局蒸馏（`GEMINI.md` + `ENGINEERING_GOVERNANCE_SPEC.md`）。

</details>

---

## [v4.4.0] - 2026-12-15 (沉淀 Linux 全链路零 DNS 泄漏、美西指纹对齐、Clash Verge 升级与 EasyTier 权限修复实战)

**Tag**: `v4.4.0` | **升级技能**: `vps-proxy-ops` (`1.1.0 -> 1.2.0`)、`p2p-streaming-master` (`1.0.0 -> 1.1.0`)

<details open>
<summary>🐧 吸收 Ubuntu 端 12-16 实战留言区 4 项高价值网络经验与 EasyTier 跨端排障闭环</summary>

* **`vps-proxy-ops` 升级至 `v1.2.0`**：
  - **Clash Verge `Script.js` 边界与 `geosite:cn` 测漏域防护**：明确 `tun.strict-route` / `route-exclude-address` / `dns-hijack` 由 UI (`config.yaml`) 独占接管；沉淀 `geosite:cn` 误收录 `browserleaks.com` 导致真实 IP 直连暴露的根因与置顶规则/DoH 白名单清单；
  - **Linux 物理网卡防 IPv6 旁路与美西同州指纹隔离**：固化 `nmcli` 无断线关闭 `ipv6.method` 与 DHCP 主机名广播、Chrome 企业防泄漏策略 (`/etc/opt/chrome/policies/managed/`) 与进程级 `TZ=America/Los_Angeles LANG=en_US.UTF-8` 隔离规范；
  - **Clash Verge `.deb` 无损升级范式**：沉淀 `dpkg -i` 后显式补装 `/usr/bin/clash-verge-service-install` 防失联原子指令与多线程 Range 分片下载校验。
* **`p2p-streaming-master` 升级至 `v1.1.0`**：
  - **Linux 跨端 `+x` 权限与 RPC 监控修复 (`SOP-04`)**：固化跨 NTFS/Syncthing 同步后校验 `bin/linux/easytier-*` 执行位防 `easytier.service` `203/EXEC` 重启死循环，以及 `easytier.toml` 顶层开启 `rpc_portal` 并将 `dev_name = "easytier0"` 放入 `[flags]` 段的规范。

</details>

---

## [v4.3.2] - 2026-12-07 (`invoice-audit-master v1.14.2`：数电票红色发票监制章注释层固化与原件零修改护栏)

**Tag**: `v4.3.2` | **升级技能**: `invoice-audit-master` (`1.14.1 -> 1.14.2`)

<details open>
<summary>🔴 修复 PyMuPDF show_pdf_page 静默丢弃数电票 Stamp 注释层导致红章消失的顽疾</summary>

* **`invoice-audit-master` 修订至 `v1.14.2`**：
  - **原始发票零修改红线**：明文固化严禁修改任何原始发票 PDF（`27赛季`、`物料材料明细`、`发票汇总` 保持 0 字节改动与 MD5 一致），仅允许控制拼版打印输出的布局与旋转方向；
  - **内存 `bake(annots=True, widgets=True)` 固化红章注释层**：针对中国数电票普遍（实战 >75%）将红色`全国统一发票监制章`存于 PDF `Stamp` 注释层、被 `show_pdf_page()` 静默丢弃的问题，强制拼合前在内存中对只读打开的临时源文档调用 `bake(annots=True, widgets=True)` 再矢量嵌入，并沉淀读取嵌入 Form XObject `/Matrix` 精确旋转角以原位无损补章的修复范式；
  - **目视抽检补充红章核验**：渲染 PNG 抽检清单显式纳入红章完整性、椭圆比例与旋转方向对齐检查。

</details>

---

## [v4.3.1] - 2026-12-06 (`invoice-audit-master v1.14.1`：Batch 4 实战复盘补丁——拆票差集防漏、禁非等比拉伸、专项用途清洗与防句柄锁封存)

**Tag**: `v4.3.1` | **升级技能**: `invoice-audit-master` (`1.14.0 -> 1.14.1`)

<details open>
<summary>🛡️ 沉淀 Batch 4 农业机器人报销单实战复盘 4 项防错护栏</summary>

* **`invoice-audit-master` 修订至 `v1.14.1`**：
  - **多页拆票差集防漏 & 100% 票号穿透断言**：禁止按文件名索引切片重排多页拆票，强制提取前页 20 位票号集合取差集定位余票，并在拼合总汇 PDF 后以总账全量票号集合穿透断言 + 抽样渲染 PNG 目视复核；
  - **严格原始等比与旋转同向**：统一 `show_pdf_page(rotate=90)` 与 `insert_image(rotate=90)` 逆时针 90° 顶部朝左标准，严禁对支付截图做非等比拉伸（拥挤页直接拆两页/2×2 平铺）；
  - **专项项目用途清洗与 Windows 句柄防撞封存**：固化面向特定科研项目出包时全表清洗 `购买用途` 冲突字样与专票提示，以及遇 `WinError 5` 预览句柄锁时先 `copytree` 校验封存再提示关闭预览页的无损策略。

</details>

---

## [v4.3.0] - 2026-12-06 (`invoice-audit-master v1.14.0`：一凭证一项目铁律、数电票无损紧凑合页与 openpyxl 安全插删行)

**Tag**: `v4.3.0` | **升级技能**: `invoice-audit-master` (`1.13.0 -> 1.14.0`)

<details open>
<summary>🖨️ 票证完全对应合并规范、PyMuPDF 数电票 clean=False 独立页眉子集化拼合与安全插删行沉淀</summary>

* **`invoice-audit-master` 升级至 `v1.14.0`**：
  - **一凭证一项目与票证完全对应红线**：同一合并支付凭证对应多张物品发票时统一整单合并为单项目，杜绝共享截图拆分目录；未开齐或票证不完全对应的单据严禁混入新报销单；
  - **PyMuPDF 数电票无损矢量拼合与紧凑合页**：固化处理中国数电票严禁 `clean=True`（防“小计/合计”位移）、强制 `show_pdf_page` + 独立页眉层 `subset_fonts()` 叠加（防 `.ttc` 全量嵌入膨胀至 GB 级）+ 原始截图字节直通 + `garbage=3, deflate=True, clean=False`（运行环境锁定 `pymupdf<2` 避开 `onnxruntime`）；支持单/双票与竖屏截图逆时针 90° 同向横翻紧凑合页，打印页数压缩近 50%；
  - **`openpyxl` 拆并-平移-重并防重叠规范**：插删行前强制拆并受影响合并单元格并在平移后重建，交付前校验 0 重叠 / 0 空值 / A 列无损，详尽细则下沉至 [`references/lifecycle_and_extraction_guide.md`](invoice-audit-master/references/lifecycle_and_extraction_guide.md) 6.6 节。

</details>

---

## [v4.2.0] - 2026-12-05 (`invoice-audit-master v1.13.0`：全量单源总账同步、支付方式统一命名与订单号账号路由校验)

**Tag**: `v4.2.0` | **升级技能**: `invoice-audit-master` (`1.12.1 -> 1.13.0`)

<details open>
<summary>📒 全量单源总账同步闭环、代付命名规范与支付宝订单号路由校验沉淀</summary>

* **`invoice-audit-master` 升级至 `v1.13.0`**：
  - **全量单源总账与实时联动闭环**：明确赛季 `财务明细报表.xlsx` `Sheet1` 作为唯一全口径单源总账，齐/缺资料（含 `TEMP` 有效待补与错税号项）均按精确支付时间逐笔列示；强制每次入库、补票/补图、状态加锁或收支变更同步刷新总账、`TEMP` 台账、`缺少材料项目.xlsx` 与看板，并**严禁破坏用户 A 列 `检查状态`**；
  - **含 A 列总账的多票卡片合并对齐**：同步修订多发票卡片式纵向合并规范——含 A 列 `检查状态` 的全量总账保持 A 列独立、纵向合并 `B:H` & `K:N`（仅拆 `I/J` 发票号码与票面金额），看板公式须显式补计多票子行防漏算；
  - **支付方式统一命名与 28 位订单号账号路由校验**：固化比赛账户直付 `支付宝(比赛账户)`、代付 `比赛支付宝(申请人真实姓名)` 与银行卡直刷 `卡刷(持卡人姓名)` 命名标准；沉淀利用 28 位支付宝订单号固定特征段（如第 15~18 位 `7980`）自动路由校验扣款账户归属及合并代付扣减已闭环差额防双算规范，详尽细则下沉至 [`references/lifecycle_and_extraction_guide.md`](invoice-audit-master/references/lifecycle_and_extraction_guide.md) 6.5 节。

</details>

---

## [v4.1.1] - 2026-12-05 (`invoice-audit-master v1.12.1`：财务明细表多发票卡片式合并与看板防漏算公式)

**Tag**: `v4.1.1` | **升级技能**: `invoice-audit-master` (`1.12.0 -> 1.12.1`)

<details open>
<summary>🧩 多发票卡片式纵向合并标准与看板 SUMIFS 防漏算补丁</summary>

* **`invoice-audit-master` 修订至 `v1.12.1`**：
  - 固化 `财务明细报表.xlsx` 一笔多票的卡片式纵向合并规范：纵向合并 `A:G` 与 `J:M` 列并垂直居中（清除子行冗余文字），仅 `H`（发票号码）与 `I`（发票金额）逐行拆开；
  - 明确合并 `M` 列状态后总览看板对 `I` 列发票总额求和的防漏算规则（禁止仅用 `SUMIFS(I列, M列, ...)` 漏算子行，改用区间 `SUM` 精确核验）。

</details>

---

## [v4.1.0] - 2026-12-05 (`invoice-audit-master v1.12.0`：散件电子元器件命名、Excel 动态行高防截断与错税号隔离)

**Tag**: `v4.1.0` | **升级技能**: `invoice-audit-master` (`1.11.0 -> 1.12.0`)

<details open>
<summary>🧾 财务台账命名精细化与 Excel 排版防截断硬标准沉淀</summary>

* **`invoice-audit-master` 升级至 `v1.12.0`**：
  - **PCB 级散件电子元器件命名规范**：统一采用 `电子元件{具体型号/规格}`（如 `电子元件OPA340NA`、`电子元件STM32F407VET6`），笼统品名须反查 PDF 发票明目补全真实型号；
  - **Excel 动态行高防截断硬标准**：规定生成/修订报销总账与明细报表时按中英文等效显示宽（中文≈`2.05` / ASCII≈`1.02`）与跨列合并总宽折算换行行数，单行 $\ge 24\text{ pt}$、多行按 `lines × 16 + 8 pt` 动态撑足，并在插删行后重建跨列合并单元格；
  - **错税号废票隔离状态**：新增 `_错税号待重开` 状态标签，拦截非 `124200004416255673` 税号废票混入就绪池；详尽细则下沉至 [`references/lifecycle_and_extraction_guide.md`](invoice-audit-master/references/lifecycle_and_extraction_guide.md) 6.4 节，正文 `SKILL.md` 保持 `<80` 行精炼披露。

</details>

---

## [v4.0.0] - 2026-12-05 (架构收口与门禁 v2.0 + 五大实战技能升级 + `workspace-ops-audit` + GCP 五合一 `gcp-bigdata-suite`)

**Tag**: `v4.0.0` | **总技能数**: `25 -> 22` | **常驻 `description` 字节**: `4,677 B -> 4,163 B (-11.0%)`

<details open>
<summary>🚀 全库系统性演进：L1 底座自洽 + L2 实战沉淀 + L3 结构重塑</summary>

基于对云端全部 16 个历史版本（`v1.0.0`–`v3.3.0`）与本地 119 场真实会话（94 场归档 + 25 场活跃轨迹，含 `12-01 ~ 12-05` 最新实战）的系统复盘，完成以下三大维度升级：

* **L3. 结构重塑（消除高频缺位与零用套件冗余）**：
  - **新增 [`workspace-ops-audit`](workspace-ops-audit/SKILL.md) (`v1.0.0`)**：补齐排名第 2 高频（20 场）但长期缺位的“全区扫描、活跃 `.py` 内存静检、违规桌面脚本拦截、`.venv/dist` 脱水确认、`docs/` 权威合并与看板对齐”五步治理闭环，配套跨平台脚本 `scripts/audit_workspace.py`；
  - **GCP 五合一 [`gcp-bigdata-suite`](gcp-bigdata-suite/SKILL.md) (`v4.0.0`)**：将 0 次业务调用的原 `bigquery-master`、`gcs-storage-suite`、`gcp-airflow-composer-suite`、`gcp-data-engineering`、`gcp-governance-assets` 无损合并为统一套件，101 份 `references/`、`scripts/`、`examples/` 与原 `SKILL.md` 全量留存于子目录；历史独立版本永久封存至 `git show v3.3.0:<old-skill>/SKILL.md`。
* **L2. 五大高频实战技能升级**：
  - **`routeros-network-master` (`v1.3.0 -> v1.4.0`)**：沉淀 `wan-new-input` + 两阶段 PSD (`35/50`)、淘汰 Port Knocking 与手工 `Clamp-MSS-for-PPPoE`、`/ip/service` 收口、Switch1 硬件镜像联动 M710q (`/opt/00~04`) Suricata IPS (`ips_ros_sync.py`) 与三端异地容灾规范（新增 `SOP-09`）；
  - **`invoice-audit-master` (`v1.10.0 -> v1.11.0`)**：升级 27 赛季起统一支付时间命名 `{序号}-{品名}_({YYYY}.{M}.{D})_{金额}[_{状态}]`、新增 `_已迁移` 防重计、`财务明细报表.xlsx` 立创商城同日顺延命名规约及 `scratch/archived_data/` 隔离治理；
  - **`vps-proxy-ops` (`v1.0.0 -> v1.1.0`)**：补入经 `noc` 执行 `ProxyJump` 单次聚合采集防超时范式与 `dns_guard.py` 教育网/内网 DNS 泄露排查闭环；
  - **`embedded-engineering-master` (`v2.5.0 -> v2.6.0`)**：固化 MP2672A 纯电池供电无外部输入时内部数字核与 I2C 物理下电陷阱、CAN 120Ω 差分终端电阻开关选型（PhotoMOS / `LM74502DDFR`）及无 Office 时 `pandoc + Chrome --headless=new` 书签 PDF 导出链路；
  - **`pc-maintenance-master` (`v2.3.0 -> v2.4.0`)**：纳入双系统状态总线租约交接（`Tools/handover.py`）、`G:\Reinstallation-Guide\` 双端独立重装架构与 Electron/多进程全 PID 矩阵强杀铁律。
* **L1. 底座跨平台去硬编码与门禁 `v2.0.0`**：
  - 清除全库 10 份 `SKILL.md` 中遗留的 Windows 绝对链接与 `C:\Users\hejia` 路径（统一改用相对链接 `references/...` 与跨平台 `~/.gemini/...`），修正 `accidental-data-loss-prevention` 与 `easyeda-api` 的 `metadata.version` 格式对齐；
  - 升级 **`skills-navigator` (`v1.11.0`)**、`check_skills_status.py`（补全 `vps-proxy-ops` 至 `03` 域，新增 `unregistered_skills` 暴露）与 **`verify_release_gate.py` (`v2.0.0`)**，实现「版本号/行数/编译/脏污/跨平台死链/SSOT 四方一致/常驻字节预算/Tag 同步」六重机器强门禁；同步刷新 `README.md`、`ARCHITECTURE.md` 与 `docs/tutorials/`。

</details>

---

## [v3.3.0] - 2026-12-01 (新增云端 VPS 与 Mihomo 链式代理运维技能 `vps-proxy-ops`)

**Tag**: `v3.3.0` | **新增技能**: `vps-proxy-ops` (`v1.0.0`)

<details open>
<summary>🛡️ 云端节点安全加固与客户端链式优选架构沉淀</summary>

* **新增 [`vps-proxy-ops`](file:///C:/Users/hejia/.gemini/config/skills/vps-proxy-ops/SKILL.md) (`v1.0.0`)**：
  - 提炼自 `05_Network_Development` 实战，沉淀 Win32 零落盘内存鉴权、Ubuntu BBR/UFW/SSH 收口、非 root `sing-box` (`VLESS+REALITY+Vision`) + `auth_user` 围栏与 DNS 泄露防护；
  - 固化客户端 Mihomo 命名管道并发解耦 (`Semaphore(8)`)、`Google-First` 伪存活剔除、两阶段 `dialer-proxy` 链式优选与 TUN `/32` 防回环规则；
  - 详尽实施细则下沉至 `references/vps_singbox_hardening.md` 与 `references/chain_proxy_mihomo_patterns.md`，正文 `SKILL.md` 严格控制在 `<80` 行。

</details>

---

## [v3.2.0] - 2026-12-01 (跨会话零 Token 批量提炼与删前归档工作流)

**Tag**: `v3.2.0` | **技能升级**: `session-checkpoint-advisor` (`v1.3.0`)

<details open>
<summary>🗂️ 删会话前全区批量提炼与无损接力 (Pre-Delete Batch Digest)</summary>

* **`session-checkpoint-advisor` 升级至 `v1.3.0`**：
  - 新增 0-Token 跨会话批量提炼引擎 [`scripts/summarize_workspace_sessions.py`](file:///C:/Users/hejia/.gemini/config/skills/session-checkpoint-advisor/scripts/summarize_workspace_sessions.py)：通过 `ConversationService/ListConversations` 拉取当前工作区全部历史会话，零 Token 解析 `transcript.jsonl` 首问/末问/终态结论，并自动比对 `git status` 与 `TASK.md` 更新日期；
  - 新增 [`references/workspace_cleanup_archive.md`](file:///C:/Users/hejia/.gemini/config/skills/session-checkpoint-advisor/references/workspace_cleanup_archive.md)：固化「批量抽取 → 缺口核对 → `TASK.md` 补全 → 免探接力 Prompt」四步删前归档 SOP；
  - 正文 `SKILL.md` 保持在 57 行，严格符合 `<80` 行渐进式披露门禁。

</details>

---

## [v3.1.0] - 2026-11-26 (全库常驻上下文 Token 瘦身 · 砍掉 85% 每轮固定税)

**Tag**: `v3.1.0` | **全域优化**: 全量 24 项技能 `description` 无损提纯 + `GEMINI.md` 去重脱水

<details open>
<summary>🚀 常驻 Token 开销极致优化 (Always-On Per-Turn Token Reduction)</summary>

* **`AI_Skills` 全量 24 技能 `description` 无损提纯**：
  - 将每轮必载的 `description` 总字节数从 `12,015 Bytes`（`~4,291 Tokens/轮`）压榨至 `4,379 Bytes`（`~1,563 Tokens/轮`），**削减 -63.6%**；
  - 剔除冗长双语复述与技术枚举，精准保留一句话核心职能与高频触发词，确保 100% 触发精准度；
* **消除 `GEMINI.md` 双倍全量重复注入（每轮立省 ~16,900 Tokens）**：
  - 全局 `GEMINI.md` 压缩至精简核心红线，工作区 `GEMINI.md` 仅保留路径隐私隔离与 `192.168.8.x` 命脉保护；
  - 完整详尽条款归档至 [`docs/ENGINEERING_GOVERNANCE_SPEC.md`](file:///e:/AI_Workspace/docs/ENGINEERING_GOVERNANCE_SPEC.md) 按需查阅，日常规则总消耗削减 **-90.8%**。

</details>

---

## [v3.0.0] - 2026-11-26 (底层致错根因重构 · 零 Token 会话内省 + 机器发布门禁 + 跨端冲突扫雷)

**Tag**: `v3.0.0` | **重大重构与升级**: `session-checkpoint-advisor` (`v1.2.0`), `skills-navigator` (`v1.10.0`), `pc-maintenance-master` (`v2.3.0`)

<details open>
<summary>🌟 防错机制架构级重塑 (Systemic Anti-Error Architecture v3.0.0)</summary>

基于对 94 场生产历史会话（1151 步小主机、47 轮代理调试、15,878 冲突文件雪崩）中 AI 致错底层根因的系统剖析，建立**确定性机器校验取代人工记忆自觉**的四大演进体系：

* **`session-checkpoint-advisor` 升级至 v1.2.0**：
  - **本地 0 Token 自我内省引擎**：`analyze_checkpoint.py` 原生直接读取最新 `transcript.jsonl`，精准输出每轮提问 `[HH:MM]` 视觉锚点指纹、负载 Token 估算与“连续空转重复区间”高亮；
  - **二轮不过即熔断守则**：同一故障连续 2 轮未收敛严禁继续猜测性补丁，强制切回拐点或取证穿透；
  - **网络悬空态防锁死门禁**：回退前自动探活本地 `7897` 代理端口，杜绝切代理掉线后带着半截故障网络回退；
  - **零延迟极简接力**：Prompt 携带带状态签名的 **确定性免探核准印章 (Pre-Verified Stamp)**（新会话跳过重复 `git status`）、**单一权威 SSOT 指针**与**脱敏外部私密凭据指针**。
* **`skills-navigator` 升级至 v1.10.0（发布终局机器门禁）**：
  - 新增 [`scripts/verify_release_gate.py`](./skills-navigator/scripts/verify_release_gate.py)：全自动核验所有技能三段式版本、`SKILL.md` <80 行门禁、全量 Python 脚本 `py_compile` 静态编译、脏污文件清零及 `CHANGELOG` 与本地 Git Tag 一致性（根除漏打 Tag）。
* **`pc-maintenance-master` 升级至 v2.3.0（跨端同步冲突防雪崩）**：
  - 新增 [`scripts/sync_conflict_audit.py`](./pc-maintenance-master/scripts/sync_conflict_audit.py)：递归扫雷并一键无损清理跨系统 (NTFS/POSIX) 同步产生的 `.sync-conflict-*` 副本、`.syncthing.*.tmp`、Git `index.lock` 及 `__pycache__`，并固化 Syncthing `ignorePerms="true"` / `<maxConflicts>0</maxConflicts>` 防线。

</details>

---

## [v2.9.0] - 2026-11-24 (RouterOS 运维技能新增二层硬件卸载、Bridge Horizon 端口隔离与规则有效性断言规约)

**Tag**: `v2.9.0` | **功能演进**: `routeros-network-master` (`v1.3.0`)

<details open>
<summary>🌟 二层网桥硬件卸载与端口隔离规约 (Bridge Horizon & Zero Invalid Policy)</summary>

* **`routeros-network-master` 升级至 v1.3.0**：
  - **二层硬件端口隔离铁律**：严禁在网桥从属物理端口之间使用三层 IP Filter 进行隔离（会被交换芯片 Hardware Offload 绕过且触发 ROS v7 invalid 报错）；强制使用二层 `Bridge Port Horizon` (`horizon=10`) 借助交换芯片 ASIC 线速丢弃，实现 0% CPU 损耗的硬件级强隔离；
  - **从属物理口匹配语义修复**：在 IP Firewall 中严禁直接指定物理从属口作为 `in-interface`，强制统一修正为采用主网桥 (`bridge-lan`) 结合源/目的 IP 地址（`src-address`）进行精确放行；
  - **自动化巡检断言门禁**：巡检引擎必须嵌入 `invalid == true` 拦截与关键规则零命中（`packets == 0`）审计门禁，杜绝“配置存在即生效”的假阳性误判；
  - **新增 SOP 与避坑手册**：
    - 在 `references/routeros_ops_sop.md` 中新增 `SOP-08: 网桥从属端口二层 Horizon 隔离与规则失效审计`；
    - 新增核心参考手册：[`references/hardware_offload_vs_firewall_pitfalls.md`](./routeros-network-master/references/hardware_offload_vs_firewall_pitfalls.md)。

</details>

---

## [v2.8.0] - 2026-11-23 (RouterOS 运维技能固化最小权限控制 PoLP 与 agent-operator IAM 策略)

**Tag**: `v2.8.0` | **功能演进**: `routeros-network-master` (`v1.2.0`)

<details open>
<summary>🌟 工业级最小权限控制与 IAM 策略红线 (PoLP & IAM Hardening)</summary>

* **`routeros-network-master` 升级至 v1.2.0**：
  - **严禁过度授权红线**：禁止在运维、排障中向用户索要或提议 `full` 组等全量特权；
  - **固化受限运维组 `agent-operator`**：
    - **白名单 (Whitelist)**：`ssh,read,write,test,sensitive,api,rest-api`（满足状态采集、`/export` 配置脚本导出与基础安全操作）；
    - **黑名单 (Blacklist)**：`!local,!telnet,!ftp,!reboot,!policy,!winbox,!password,!web,!sniff,!romon`（严格封死破坏性接口与特权逃逸）；
  - **备份权限边界规范化**：
    - 针对 `/system/backup/save` 涉及系统全量凭据哈希（需 `password`/`policy`）导致的权限限制，明确禁止通过赋予 `full` 组绕过；
    - 确立 `/export file=...` 纯文本配置导出为自动化灾备的标准途径，二进制 `.backup` 留交系统管理员手动或本地定时任务执行；
  - **新增 SOP 手册**：在 `references/routeros_ops_sop.md` 中新增 `SOP-07: 工业级最小权限控制 (PoLP) 与自动化运维账号 IAM 固化`。

</details>

---

## [v2.7.0] - 2026-11-22 (会话断点顾问注入 52 场真实长会话实战经验)

**Tag**: `v2.7.0` | **功能演进**: `session-checkpoint-advisor` (`v1.1.0`)

<details open>
<summary>🌟 生产经验提炼与深度进化 (Ground-Truth Evolution & Pitfall Defenses)</summary>

* **`session-checkpoint-advisor` 升级至 v1.1.0**：
  - **注入 52 场真实会长会话实战经验**：深度挖掘 1151 步小主机开发、678 步网络装机、329 步边缘 VPS 等跨天长工程中的多次真实回退交互；
  - **破解四大实战暗坑**：
    1. **物理隔离定心丸**：首句声明 IDE 会话回退仅影响上下文记忆，磁盘代码、远端 Docker 容器与单片机固件 100% 稳定常驻；
    2. **IDE 后台子进程强杀预警**：提前审计会话拉起的常驻 background tasks，防止回退导致后台服务意外被杀，提前准备自启/重启指令；
    3. **界面视觉原文指纹定位**：强制输出用户当时提问的“原话特征片段 + 时间戳”，让用户 2 秒内在千行聊天流中找到弯箭头（`↶`）；
    4. **回退前成果 DoD 终极验收**：向用户出具已落盘文件与已监听端口的全绿完成度证明，消除回退心理负担；
  - **脚本与手册联动**：
    - 辅助脚本 `analyze_checkpoint.py` 原生支持 `--anchor` 视觉锚点生成；
    - 新增权威参考手册：[`references/ground_truth_lessons.md`](./session-checkpoint-advisor/references/ground_truth_lessons.md)。

</details>

---

## [v2.6.0] - 2026-11-22 (技能结构化合并与治理域精炼脱水)

**Tag**: `v2.6.0` | **合并吸纳**: `skill-repair` ➔ `skills-navigator` (`v1.9.0`) | **总技能数**: 24 项

<details open>
<summary>🌟 结构化合并与渐进式脱水 (Structural Merge & Progressive Slimming)</summary>

* **`skill-repair` 完整吸纳至 `skills-navigator` (v1.9.0)**：
  - **单一权威运维入口**：将分散的技能健康巡检、上游更新监控与损坏修复（`manifest.json` 手术式修复）深度整合为统一的技能生命周期管家；
  - **SOP 资产下沉**：修复指南完整下沉至 [`skills-navigator/references/skill_repair_guide.md`](./skills-navigator/references/skill_repair_guide.md)；
  - **CLI 命令升级**：`check_skills_status.py` 原生支持 `repair <skill_name>` 校验并重置损坏清单；
  - **物理结构提炼**：删除冗余的 `skill-repair/` 目录，全库技能数优雅收敛至 24 项。
* **`managing-python-dependencies` 渐进式脱水至 40 行 (v1.1.0)**：
  - **瘦身幅度**：行数从 `103 行` 锐减至 `40 行`（**-61.2%**），消除全库唯一的超标技能；
  - **多包管理器检测下沉**：将 uv、Poetry、Pipenv、Conda、venv 六大包管理器优先级矩阵与复合探测指令下沉至 [`managing-python-dependencies/references/package_managers.md`](./managing-python-dependencies/references/package_managers.md)；
  - **全库 100% 达标**：当前全库 24 项技能行数全部严格收敛在 32~77 行之间，日常上下文加载 Token 负荷极低。

</details>

---

## [v2.5.0] - 2026-11-22 (会话断点与回退续接顾问技能 + 教程联动)

**Tag**: `v2.5.0` | **新增技能**: `session-checkpoint-advisor` (`v1.0.0`) | **总技能数**: 25 项

<details open>
<summary>🌟 新增技能与架构演进 (New Skill & Architecture Evolution)</summary>

* **上线会话回退与断点续接顾问 (`session-checkpoint-advisor` v1.0.0)**：
  - **核心定位**：专为复杂长会话、反复调试死锁与多任务分叉设计的上下文态势研判与安全回退总控中枢；
  - **破解三大痛点**：
    1. **不知退到哪**：提供“拐点微回退 (Micro-Rewind) / 契约重构回退 (Contract Baseline) / 空白会话续接 (Clean-Slate)”三梯队方案；
    2. **担心丢代码**：设计回退前物理工作区保全门禁（Git Stash / Commit Guard 与开发进程占用探测）；
    3. **回退不知怎么开口**：自动合成即插即用型“破局重生 Prompt (Resumption Prompt)”，涵盖物理磁盘现实、已验证事实、死路黑名单与单一聚焦目标；
  - **跨平台辅助工具**：`scripts/analyze_checkpoint.py` 自动分析 Git 资产与进程，支持一键参数化合成续接提示词；
  - **实战手册下沉**：
    - `references/checkpoint_decision_tree.md`：会话回退决策树与复杂场景位点速查表；
    - `references/prompt_templates.md`：工业级破局重生 Prompt 模板库（驱动破局、全新会话交接、上下位机契约重塑）。
* **技能总控与教程联动演化**：
  - `skills-navigator` 升级至 `v1.8.0`，纳入第 25 个专业技能，更新提示词矩阵与多维状态审计脚本；
  - 联动更新 [05_Agent 运行治理、元能力与安全守则教程](./docs/tutorials/05_agent_governance_and_meta_tutorial.md)。

</details>

---

## [v2.4.0] - 2026-11-20 (发散搜索与多维信息调研导航技能 + 教程联动)

**Tag**: `v2.4.0` | **新增技能**: `divergent-search-guide` (`v1.0.0`) | **总技能数**: 24 项

<details open>
<summary>🌟 新增技能与架构演进 (New Skill & Architecture Evolution)</summary>

* **上线启发式发散搜索与多维信息调研导航 (`divergent-search-guide` v1.0.0)**：
  - **核心定位**：专治单一检索盲区、信息孤岛、官方营销包装与盲目多轮抓取导致的 Token 额度浪费；
  - **启发式发散导引**：非强制性拦截，作为发散思维模型辅助搜索意图解构；
  - **极低额度负荷**：正文 `SKILL.md` 仅 40 行，严格控制 Token 消耗；
  - **核心 4 步循环**：意图解构（平台/支付/合规/替代） ➔ 社区穿透（`site:v2ex.com` / `site:nodeseek.com` / `site:linux.do` / `site:reddit.com`） ➔ 多分支发散 ➔ 2026 时效核验；
  - **实战手册下沉 (`references/search_playbook.md`)**：
    - 精准搜索语法大表（双引号强匹配、`site:` 限定、减号排除营销号、`filetype:pdf`、intitle）；
    - 海外域名申请全景决策树（Porkbun / Cloudflare / Namecheap / Spaceship 对比、支付摩擦、WHOIS 隐私、DNS 托管防失联）；
    - 海外免实名 VPS 选购决策链与开源技术栈生态调研模板。
* **领域教程双向联动**：
  - 更新 [02_系统运维、科研学术与财务报销教程](./docs/tutorials/02_system_academic_finance_tutorial.md)，新增第 5 阶段“启发式发散搜索与多维信息调研”及实战 Prompt；
  - `skills-navigator` 升级至 `v1.7.0`，全量 Prompt 矩阵收录发散搜索触发用例，健康自检脚本接入该技能。

</details>

---

## [v2.3.0] - 2026-11-20 (全域技能二次无损提炼与 Token 瘦身)

**Tag**: `v2.3.0` | **基线演进**: 全库行数从 `1,616 行` 压缩至 `1,184 行`（**-26.7%**），预估 Token 从 `22,051` 压缩至 `16,550`（**节省 5,501 Tokens / -25.0%**）。

<details open>
<summary>🚀 优化与精简 (Optimization & Token Slimming)</summary>

对系统运维、财务报销、网络路由与技能总控四大高负荷技能执行渐进式披露（Progressive Disclosure）重构，正文 `SKILL.md` 总体积大幅脱水：

| 技能标识 | 版本跃迁 | 精简前指标 | 精简后指标 | 削减比例 | 详尽知识与 SOP 去向 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`invoice-audit-master`** | `1.9.0` -> `1.10.0` | `297 L / 11,939 B` (3,730 T) | `77 L / 3,041 B` (950 T) | **-74.1%** | 赛季层级、双月提醒、双文件夹打印架构与11列Excel格式下沉至 `references/lifecycle_and_extraction_guide.md` |
| **`routeros-network-master`** | `1.0.0` -> `1.1.0` | `138 L / 5,555 B` (1,735 T) | `49 L / 2,175 B` (679 T) | **-64.5%** | SOP-01~06 终端排障与双轨自动备份脚本代码下沉至 `references/routeros_ops_sop.md` |
| **`skills-navigator`** | `1.5.0` -> `1.6.0` | `133 L / 5,068 B` (1,583 T) | `48 L / 2,114 B` (660 T) | **-63.9%** | 全量 21 技能自然语言 Prompt 实战矩阵穷举下沉至 `references/prompt_matrix.md` |
| **`pc-maintenance-master`** | `2.1.0` -> `2.2.0` | `86 L / 4,416 B` (1,380 T) | `48 L / 2,042 B` (638 T) | **-44.2%** | 40 款纳管兵器库详细分类大表收敛，统一指针链接至已有的 `references/tools_inventory.md` |

</details>

<details open>
<summary>✨ 架构保真与收益核验</summary>

* **无损知识留存**：所有被精简的业务细节（发票双文件夹打印规约、光栅化防伪禁令、RouterOS 脚本源码、Prompt 矩阵）均在对应 `references/` 案例手册中 100% 保真沉淀，调用时按需毫秒级调阅；
* **入口极速唤起**：全库除独立规约外，其余所有技能入口 `SKILL.md` 均压密在 80 行以内（平均 45~65 行），彻底终结“调一个技能即耗空额度”的痛点。

</details>

<details open>
<summary>🌟 核心架构升级 (New Architecture & Domain Tutorials)</summary>

* **上线全域精炼实战教程体系 (`docs/tutorials/`)**：
  - 确立“**原子技能保持极简执行单项武器，领域教程写透实战心法与全景联动**”的双向共生规范；
  - 交付 5 大领域教程总汇：[01_嵌入式全栈](./docs/tutorials/01_embedded_hardware_tutorial.md)、[02_系统科研财务](./docs/tutorials/02_system_academic_finance_tutorial.md)、[03_路由穿透串流](./docs/tutorials/03_network_and_p2p_streaming_tutorial.md)、[04_GCP大数据](./docs/tutorials/04_gcp_bigdata_engineering_tutorial.md)、[05_治理元能力](./docs/tutorials/05_agent_governance_and_meta_tutorial.md)；
  - 建立“项目实战踩坑 -> 教程吸收沉淀 -> 技能升级进化”的持续飞轮演进闭环。
* **新增网络串流旗舰技能 (`p2p-streaming-master` v1.0.0)**：
  - 覆盖 EasyTier 国内 Mesh 专网 (`10.144.144.0/24`)、Moonlight/Sunshine 4K 串流调优、230 发阶梯压测 A+ 门禁与 Tailscale 按需冷备；
  - 正文仅 54 行，核心指南下沉至 `references/p2p_streaming_guide.md`，配套快速探针 `check_p2p_health.py`。

</details>

---

## [v2.2.0] - 2026-11-12 (嵌入式技能无损精炼 + 版本归档基线)

**Tag**: `v2.2.0` | **Compare**: [`v2.1.0-pre-slim...v2.2.0`](https://github.com/hejiarui001/AI_Skills/compare/v2.1.0-pre-slim...v2.2.0)

<details open>
<summary>🚀 优化与精简 (Optimization & Token Slimming)</summary>

对分部 01 五项嵌入式核心技能执行渐进式披露（Progressive Disclosure）重构，入口 `SKILL.md` 总体积从 **`1,135 行 / 63,561 B`** 压缩至 **`262 行 / 21,111 B`**（行数 **-76.9%**，字节 **-66.8%**）：

| 技能标识 | 版本跃迁 | 精简前 | 精简后 | 内容去向 |
| :--- | :---: | :---: | :---: | :--- |
| `easyeda-api` | `1.1.64` -> `1.2.0` | `747 L / 32,310 B` | `72 L / 5,324 B` | 全文迁移至 `easyeda-api/references/workflow_and_examples.md` |
| `embedded-stm32-rules` | `1.10.0` -> `1.11.0` | `134 L / 14,142 B` | `63 L / 5,335 B` | 压密至 10 份 `references/*.md` + 脚本静态门禁 |
| `embedded-engineering-master` | `2.4.0` -> `2.5.0` | `153 L / 13,947 B` | `47 L / 5,984 B` | 移除冗余流程图与失效外链，收敛为 6 阶段索引表 |
| `cortex-m-pyocd` | `1.1.0` -> `1.2.0` | `56 L / 1,658 B` | `44 L / 2,376 B` | 补全双端可执行路径发现与 `-M under-reset -e chip` |
| `industrial-serial-agent` | `1.1.0` -> `1.2.0` | `45 L / 1,504 B` | `36 L / 2,092 B` | 对齐 `list`/`capture`/`send` 真实参数与 `--exclude-bt` |

</details>

<details>
<summary>✨ 新增特性 (New Features)</summary>

* **`embedded-stm32-rules` (`v1.11.0`)**：
  * 新增 `references/display_and_host_hardening.md`：沉淀 ST7789 `MADCTL` 方向偏移耦合、RGB565 大端字节序、`SPI_FLAG_BSY` 守护、脏矩形差分刷新、ESP32-C6 `32 KB` GPSPI 分块及 PyQt5 `sys.excepthook` / UTF-8 `.bat` 禁用 `::` 等实战经验。
  * 增强 `scripts/embedded_checkpoint.py`：同步备份 `Firmware/`、`Host/`、`Tools/`、`docs/`、`cmake/` 与根目录构建配置，自动生成双端恢复脚本 `RESTORE.ps1` (CRLF) + `RESTORE.sh` (LF, 0755)。
* **`industrial-serial-agent` (`v1.2.0`)**：`scripts/serial_tool.py` 新增蓝牙虚拟串口识别（`is_bluetooth`，匹配 `BTHENUM`/`BLUETOOTH`/`Bluetooth`/`蓝牙`）与 `list --exclude-bt` 过滤子命令。
* **`pc-maintenance-master` (`v2.1.0`)**：纳入 `Sunshine` 串流工具、`-DeepPreview`/`-DeepClean`/`-Deep`/`-Json` 无头模式及 `scripts/clean_admin_c_drive.ps1`（提交 `6bfd574`）。
* **工程化版本管理**：建立根目录 `CHANGELOG.md`、Git 历史里程碑标签及 `.github/workflows/release.yml` 自动 Release 发布流水线。

</details>

<details>
<summary>🐛 修复问题 (Bug Fixes)</summary>

* 修复 `embedded-stm32-rules/scripts/check_c_embedded_rules.py`：
  * 读取文件切换为 `utf-8-sig` 消除 Windows UTF-8 BOM 对首行 `#include` 的干扰；
  * 修复 Check 2 中 `'main.h' in code_line` 错误放行 `#include "app_main.h"` 的逻辑漏洞；
  * 跳过 `syscalls.c` / `sysmem.c` / `system_stm32*.c`，识别 `docs/` 说明书，忽略注释、字符串与 `for (int ...)` 循环计数，消除误报。
* 清除 `easyeda-api` 中仅 Linux 可用的 `lsof` 提示，改为 Windows `Get-NetTCPConnection` 与 Linux `lsof` 双端对照。
* 清除 `armclang_cmsis_dsp_compatibility.md` 与 `dual_workflow_mdk_cmake_guide.md` 中对 `E:\Keil ARM\...`、`E:/Tools/STM32CubeCLT_1.22.0/...` 的单机硬编码，改为环境变量及 `find_program` 动态解析。
* 清除 `embedded-engineering-master/SKILL.md` 中的失效 `file:///E:/ST/...` 本地绝对链接。
* 修正 `industrial-serial-agent/SKILL.md` 与 `cortex-m-pyocd/SKILL.md` 中与工具真实帮助输出不符的 CLI 参数示例。

</details>

<details>
<summary>📦 原版删减保留对照与调回指令 (v2.1.0-pre-slim 对照)</summary>

本版本精简掉的详尽正文与历史示例均已在标签 **`v2.1.0-pre-slim`**（提交 `1938138`）及对应 GitHub Release 离线压缩包中 **100% 原样保留**：

| 技能 | 本次被精简或迁移的原版内容 | 查看原版一键命令 |
| :--- | :--- | :--- |
| `easyeda-api` | 原 `v1.1.64` 完整 747 行手册（Bridge HTTP/WS 协议、多窗口选择、Team+Folder、常见错误 Top 5、完整 API 示例） | 已无损迁入 `easyeda-api/references/workflow_and_examples.md`；或 `git show v2.1.0-pre-slim:easyeda-api/SKILL.md` |
| `embedded-engineering-master` | 原 `v2.4.0` 完整 153 行正文（Mode A/B ASCII 框图、5+1 Mermaid 全景图、`E:/ST/...` 示例及各阶段展开 SOP） | `git show v2.1.0-pre-slim:embedded-engineering-master/SKILL.md` |
| `embedded-stm32-rules` | 原 `v1.10.0` 完整 134 行正文（12 条长展开 SOP、16 项交互前逐条核对清单 Checklist） | `git show v2.1.0-pre-slim:embedded-stm32-rules/SKILL.md` |
| `cortex-m-pyocd` | 原 `v1.1.0` 基础探针烧录格式与旧参数示例 | `git show v2.1.0-pre-slim:cortex-m-pyocd/SKILL.md` |
| `industrial-serial-agent` | 原 `v1.1.0` 旧参数示例（`--list` / `--duration`） | `git show v2.1.0-pre-slim:industrial-serial-agent/SKILL.md` |
| 整库对比 diff | 查看 5 项技能精简前后逐行改动明细 | `git diff v2.1.0-pre-slim..v2.2.0 --stat` |

</details>

---

## [v2.1.0-pre-slim] - 2026-11-09 (精简前完整原版快照)

**Tag**: `v2.1.0-pre-slim` | **Commit**: `1938138` | **Compare**: [`v2.0.0...v2.1.0-pre-slim`](https://github.com/hejiarui001/AI_Skills/compare/v2.0.0...v2.1.0-pre-slim)

<details>
<summary>✨ 里程碑快照说明 (Pre-Slim Baseline)</summary>

* 保留 21 套高内聚技能在**未进行分部 01 Token 精炼拆分前**的最后完整原版文档与历史脚本基线。
* 包含 `embedded-engineering-master v2.4.0` 与 `pc-maintenance-master` 首次引入的 **Zero Desktop Intrusion Protocol（桌面零入侵红线）** 完整原文。
* 离线包 `AI_Skills-v2.1.0-pre-slim.zip` 与 `embedded-skills-v2.1.0-pre-slim.zip` 随 GitHub Release 长期归档。

</details>

---

## [v2.0.0] - 2026-11-09 (45 合 21 高内聚技能套件重构)

**Tag**: `v2.0.0` | **Commit**: `94df693` | **Compare**: [`v1.1.0...v2.0.0`](https://github.com/hejiarui001/AI_Skills/compare/v1.1.0...v2.0.0)

<details>
<summary>🚀 架构重构明细</summary>

* 将 GCP BigQuery / GCS / Composer / Data Engineering / Governance 与数据科学领域共 45 项分散技能整合提纯为 **5 大领域 21 大核心技能套件**。
* 新增 `bigquery-master (3.0.0)`、`gcs-storage-suite (3.0.0)`、`gcp-airflow-composer-suite (3.0.0)`、`gcp-data-engineering (3.0.0)`、`gcp-governance-assets (3.0.0)`、`notebook-data-science (2.0.0)`。
* 如需追溯合并前 45 个原始独立技能目录，可执行：`git show v1.1.0:<skill-name>/SKILL.md`。

</details>

---

## [v1.1.0] - 2026-11-07 (三段式语义化版本体系基线)

**Tag**: `v1.1.0` | **Commit**: `9221a3f` | **Compare**: [`v1.0.0...v1.1.0`](https://github.com/hejiarui001/AI_Skills/compare/v1.0.0...v1.1.0)

<details>
<summary>✨ 版本治理上线</summary>

* 为全库 45 个原始技能统一补充 YAML frontmatter `version: MAJOR.MINOR.PATCH` 三段式语义版本号。
* 固化双端 `Fetch-Analyze-Merge-Push` 同步协议。

</details>

---

## [v1.0.0] - 2026-11-06 (初始全量技能库基线)

**Tag**: `v1.0.0` | **Commit**: `c65016d`

<details>
<summary>✨ 初始基线</summary>

* 完成 45 项原始 Agent 技能首次全量入库与五大领域分区矩阵初始化。

</details>
