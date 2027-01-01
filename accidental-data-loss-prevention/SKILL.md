---
name: accidental-data-loss-prevention
version: 1.3.0
description: "高危防御与ARTEX/ECC三级命令预检：拦截删库、rm -rf、越权、密钥泄露、hook绕过、保护进程、Caddy reload与profiles.yaml直写。Trigger on: 删库, 高危拦截, 安全预检, DROP, DELETE, guardrail。"
license: Apache-2.0
metadata:
  version: v1.3.0
  publisher: google
---

# Accidental Data Loss Prevention (v1.3.0)

> [!CAUTION]
> **STOP AND VERIFY**: Before running any command that risks irreversible data loss, secret leakage, PoLP escalation, or lifeline disruption, run the guardrail preflight and obtain explicit user consent when required.

## 1. Deterministic Preflight Checker (ARTEX + ECC + `ms` DCG Aligned)

```bash
python -B ~/.gemini/config/skills/accidental-data-loss-prevention/scripts/command_guardrail.py --cmd "<command>" [--domain auto|fs|sql|git|cloud|routeros|vps|process|security] [--json]
python -B ~/.gemini/config/skills/accidental-data-loss-prevention/scripts/command_guardrail.py --self-test
```

| Verdict | Exit | Required Action |
| :--- | :---: | :--- |
| **`DENY_HARD`** | `2` | **Hard abort** — never execute (`192.168.8.x`/`ether2`, `group=full`/`NOPASSWD: ALL`, `RemotePC_Service`/`lmgrd`/`Bitwarden`, read-only protected originals, root wipe, unapproved Desktop writes, `systemctl reload caddy`, direct writes to running Clash Verge `profiles.yaml`, literal secret/API token leaks). |
| **`REQUIRE_APPROVAL`** | `1` | **Halt and ask** — show impact, reason, and target scope; wait for explicit user approval (`DROP/TRUNCATE/broad DELETE`, `gsutil rm`, `rm -rf`, `git push -f`/`reset --hard`/`clean -f`/`--no-verify`, `pyocd erase --chip`, `/disk/format`, `DeleteConversation`). |
| **`ALLOW`** | `0` | Proceed within task scope. |

## 2. Mandatory Human-Consent Procedure

1. **Halt Execution**: Do **not** execute flagged commands.
2. **Request Consent**: State the exact **impact**, **why** it is necessary, and request **explicit approval**.
3. **Wait**: Proceed only after clear affirmative confirmation in the conversation.

## 3. Reference Matrix

* 📘 **ARTEX 双图护栏、ECC 密钥/安全预检与 AgentShield 审计矩阵**：[`references/artex_guardrail_matrix.md`](references/artex_guardrail_matrix.md)
