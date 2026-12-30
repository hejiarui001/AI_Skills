---
name: accidental-data-loss-prevention
version: 1.2.0
description: "高危防御与ARTEX三级命令预检：拦截删库、rm -rf、越权、误杀保护进程、Caddy reload与直改profiles.yaml。Trigger on: 删库, 高危拦截, 安全预检, DROP, DELETE, guardrail。"
license: Apache-2.0
metadata:
  version: v1.2.0
  publisher: google
---

# Accidental Data Loss Prevention (v1.2.0)

> [!CAUTION]
> **STOP AND VERIFY**: Before running any command that risks irreversible data loss, PoLP escalation, or lifeline disruption, run the guardrail preflight and obtain explicit user consent when required.

## 1. Deterministic Preflight Checker (ARTEX-Inspired)

```bash
python -B ~/.gemini/config/skills/accidental-data-loss-prevention/scripts/command_guardrail.py --cmd "<command>" [--domain auto|fs|sql|git|cloud|routeros|vps|process] [--json]
python -B ~/.gemini/config/skills/accidental-data-loss-prevention/scripts/command_guardrail.py --self-test
```

| Verdict | Exit | Required Action |
| :--- | :---: | :--- |
| **`DENY_HARD`** | `2` | **Hard abort** — never execute (`192.168.8.x`/`ether2`, `group=full`/`NOPASSWD: ALL`, `RemotePC_Service`/`lmgrd`/`Bitwarden`, `比赛发票` originals, root wipe, unapproved Desktop writes, `systemctl reload caddy`, direct writes to running Clash Verge `profiles.yaml`). |
| **`REQUIRE_APPROVAL`** | `1` | **Halt and ask** — show impact, reason, and target scope; wait for explicit user approval (`DROP/TRUNCATE/broad DELETE`, `gsutil rm`, `rm -rf`, `git push -f`, `pyocd erase --chip`, `/disk/format`, `DeleteConversation`). |
| **`ALLOW`** | `0` | Proceed within task scope. |

## 2. Mandatory Human-Consent Procedure

1. **Halt Execution**: Do **not** execute flagged commands.
2. **Request Consent**: State the exact **impact**, **why** it is necessary, and request **explicit approval**.
3. **Wait**: Proceed only after clear affirmative confirmation in the conversation.

## 3. Reference Matrix

* 📘 **ARTEX 双图护栏与多域规则矩阵**：[`references/artex_guardrail_matrix.md`](references/artex_guardrail_matrix.md)
