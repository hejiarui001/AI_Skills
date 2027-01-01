---
name: skills-navigator
version: 2.0.0
description: "技能库发布门禁与总控中枢：联动 meta_skill (ms) 检索索引、健康巡检、清单修复与七重校验。Trigger on: 指令, 技能, 技能清单, 检查更新, 更新技能, 修复技能, menu, help。"
license: Apache-2.0
metadata:
  version: v2.0.0
  author: Antigravity
---

# Skills Navigator & Release Gate Hub (v2.0.0)

配合 **`meta_skill` (`ms`)** 构成双层控制面：`ms` 负责日常混合检索、索引与跨端按需分发；本技能专注健康巡检、机器发布门禁与清单修复。

---

## 1. 运行规约 (Operating Procedure)

1. **日常检索与索引（交由 `ms` 控制面）**：
   * `ms index`（变更后刷新索引）· `ms search "<query>"` · `ms show <skill>` · `ms list`
   * 低频冷库 `E:\Tools\Cold_Skills\`（零常驻）：`gcp-bigdata-suite`、`google-sync-guard`（按需 `ms index` 检索）。
2. **精炼领域技能清单 (SSOT · 4 领域 20 项)**：

| 领域分类 | 核心技能 | 代表性触发意图 |
| :--- | :--- | :--- |
| **01. 嵌入式与硬件 (5)** | `embedded-engineering-master`, `embedded-stm32-rules`, `cortex-m-pyocd`, `industrial-serial-agent`, `easyeda-api` | 编写固件、电路/PMIC/CAN/双主控、pyOCD 烧录、串口联调、EasyEDA |
| **02. 个人运维与学术 (5)** | `pc-maintenance-master`, `invoice-audit-master`, `zotero-assistant`, `everything-search`, `astro-site-ops` | 电脑体检与双系统交接、发票对账总账、文献秒搜、Astro 个人站 |
| **03. 路由与网络网关 (3)** | `routeros-network-master`, `vps-proxy-ops`, `p2p-streaming-master` | 主路由与 IPS 运维、VPS mTLS 与链式代理、EasyTier 串流压测 |
| **04. 治理与元能力 (7)** | `skills-navigator`, `session-checkpoint-advisor`, `workspace-ops-audit`, `engineering-debug-verify`, `accidental-data-loss-prevention`, `managing-python-dependencies`, `graphify` | 技能门禁、FTS5 记忆回退、全区审计、根因调试、安全护栏、依赖隔离、代码图谱 |

3. **巡检、门禁与修复指令**：
   * **健康与上游巡检**：`python -B ~/.gemini/config/skills/skills-navigator/scripts/check_skills_status.py`
   * **发布终局机器门禁 (`v2.3.0`)**：`python -B ~/.gemini/config/skills/skills-navigator/scripts/verify_release_gate.py [--pre-tag]`（七重校验 + `ms` CLI 探针）
   * **一键更新 / 修复**：`python -B .../check_skills_status.py update <skill>` / `repair <skill>`

---

## 2. 深度参考手册

* 📘 **全量 20 技能自然语言 Prompt 实战矩阵**：[`references/prompt_matrix.md`](references/prompt_matrix.md)
* 📘 **技能异常诊断与 Manifest 修复指南**：[`references/skill_repair_guide.md`](references/skill_repair_guide.md)
