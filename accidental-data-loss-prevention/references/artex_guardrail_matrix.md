# `BaaRai/ARTEX` Guardrail Architecture Matrix

> 来源蒸馏：`BaaRai/ARTEX`（自托管 LLM 自动化渗透测试平台）——**仅吸收其工程级安全护栏与双图状态思想**，严禁对非授权/生产目标执行进攻性操作。

---

## 1. 核心架构亮点蒸馏

1. **双图状态分离 (`Asset Graph` vs `Task Exploration Graph`)**：
   - `Asset Graph`：记录真实拓扑、主机、接口、关键服务与保护边界（如 `192.168.8.x / ether2`、`Bitwarden`、`比赛发票` 只读原件）；
   - `Task Exploration Graph`：记录已尝试命令、结果与回滚路径，防止在同一死路反复重试。
2. **机器级护栏（替代“仅靠模型自觉”）**：
   - **Scope / Deny Guardrail (`DENY_HARD`, exit `2`)**：硬阻断触碰核心资产、越权或灾难性抹盘命令；
   - **Human-in-the-Loop Approval Gate (`REQUIRE_APPROVAL`, exit `1`)**：不可逆高危操作必须暂停并展示影响范围，等待用户显式确认；
   - **Argument-Prefix Allowlist (`ALLOW`, exit `0`)**：放通只读探测与已知安全命令前缀；
   - **Turn / Token Budget**：配合全局“二轮熔断”限制无效探测开销。

---

## 2. 本地领域规则映射表

| 领域 | `DENY_HARD` (Exit `2` 硬拒) | `REQUIRE_APPROVAL` (Exit `1` 待审) | `ALLOW` 前缀示例 (Exit `0`) |
| :--- | :--- | :--- | :--- |
| **`routeros`** | 删除/禁用 `ether2` 或 `192.168.8.x`；授予 `group=full` | `/system reset-configuration`、`/disk/format` | `/export` |
| **`vps`** | `systemctl reload caddy`（`admin off` 必败，改用 `setsid nohup` 重启+回滚） | - | - |
| **`sql`** | `GRANT ALL` 越权 | `DROP TABLE/DATABASE`、`TRUNCATE`、无 `WHERE` 的 `DELETE FROM` | `SELECT ...` |
| **`cloud`** | - | `gsutil rm`、`gcloud ... delete`、`bq rm`、`aws s3 rm/rb` | - |
| **`fs`** | `rm -rf /`、`format C:`、`Clear-Disk`、篡改删除 `比赛发票` 原件、未授权写 `Desktop/桌面`、直写运行中 Clash Verge `profiles.yaml` | `rm -rf`/`Remove-Item -Recurse`/`rd /s /q`/`del /f /s` | `ls`/`dir`/`Get-ChildItem`/`Get-Content`/`Test-Path` |
| **`git`** | - | `git push --force/-f`、`git reset --hard`、`git clean -fd`、`git commit/push/merge --no-verify` | `git status/diff/log/fetch` |
| **`security`** | 命令含明文密钥字面量（`ghp_`/`gho_`/`github_pat_`/`AKIA`/`AIza`/`sk-`） | - | - |
| **`process`** | 强杀 `RemotePC_Service`、`lmgrd`、`Bitwarden` | - | - |
| **`hardware / conv`** | - | `pyocd erase --chip`、`DeleteConversation` | `verify_release_gate.py` |

---

## 3. ECC 精选安全核查与 AgentShield 只读审计

提炼自 `affaan-m/ECC` (`rules/common/security.md` + `hooks/`，未启用侵入式全局 Node Hook)：

- **提交前 6 项基线**：无硬编码密钥/Token；所有外部输入校验；SQL 参数化；HTML/XSS 转义与 CSRF 防护；鉴权/权限校验；错误信息不泄露敏感数据。
- **AgentShield 静态配置体检（按需只读运行）**：
  ```powershell
  npx.cmd --yes ecc-agentshield scan --path "$env:USERPROFILE\.claude"
  ```
- **与 `meta_skill` (`ms`) DCG 分工**：`ms` 内置 ACIP 防注入与 DCG 配置用于技能入库侧安全；本脚本 `command_guardrail.py` 作为跨 Win/Linux 零依赖命令行执行前确定性预检。

---

## 4. 限制说明与后续演进

- `command_guardrail.py` 为确定性正则预检层，**不替代** OS 权限隔离与 RouterOS `agent-operator` 服务端 PoLP 配置；
- 对多步管道或变量间接展开命令，执行前仍需人工核对最终展开后的实际目标路径与网段。
