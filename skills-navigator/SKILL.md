---
name: skills-navigator
version: 1.14.0
description: "技能库总控台：全量技能导航、上游更新、损坏修复与发布门禁校验。Trigger on: 指令, 技能, 技能清单, 检查更新, 更新技能, 修复技能, menu, help。"
license: Apache-2.0
metadata:
  version: v1.14.0
  author: Antigravity
---

# Skills Navigator & Update Monitor (v1.14)

本地 AI 研发与运维技能库的总控中枢：统筹健康审计、机器发布门禁、上游同步与清单修复。

---

## 1. 运行规约 (Operating Procedure)

1. **检查技能健康与上游更新**：
   * **Linux (Bash)**: `python -B ~/.gemini/config/skills/skills-navigator/scripts/check_skills_status.py`
   * **Windows (PowerShell)**: `python -B "$env:USERPROFILE\.gemini\config\skills\skills-navigator\scripts\check_skills_status.py"`
   * 若 `updates_count > 0` 或 `unregistered_skills` 非空，立即提示同步或补录。

2. **精炼领域技能清单 (Curated Cheatsheet · 24 项)**：

| 领域分类 | 核心技能 | 代表性触发意图 |
| :--- | :--- | :--- |
| **01. 嵌入式与硬件** | `embedded-engineering-master`, `embedded-stm32-rules`, `cortex-m-pyocd`, `industrial-serial-agent`, `easyeda-api` | 编写固件、电路/PMIC/CAN/双主控选型、pyOCD 烧录、串口联调、按需 3D 外壳 |
| **02. 个人运维与学术** | `pc-maintenance-master`, `invoice-audit-master`, `git-worklog-reporter`, `zotero-assistant`, `everything-search`, `divergent-search-guide`, `astro-site-ops` | 电脑体检与双系统交接、发票对账总账、Git 日报、文献秒搜、多维调研、Astro 个人站发布 |
| **03. 路由与网络网关** | `routeros-network-master`, `vps-proxy-ops`, `p2p-streaming-master`, `google-sync-guard` | 主路由与 M710q IPS 运维、VPS REALITY 与链式代理、EasyTier 串流压测、Google 离线熔断 |
| **04. GCP 大数据** | `gcp-bigdata-suite` | BigQuery/BQML/BigFrames、GCS/gcsfuse、Composer/Airflow、dbt/Dataflow/Spark、ADC 治理 |
| **05. 治理与元能力** | `skills-navigator`, `session-checkpoint-advisor`, `workspace-ops-audit`, `engineering-debug-verify`, `notebook-data-science`, `accidental-data-loss-prevention`, `managing-python-dependencies` | 技能门禁、FTS5 跨会话记忆与回退、全区审计、根因调试与实证交付、数据科学、三级命令护栏、依赖隔离 |

3. **管理、门禁与修复指令**：
   * **发布终局机器门禁 (`v2.2`)**：`python -B .../scripts/verify_release_gate.py [--pre-tag]`（七重强校验：版本、`<80` 行、编译、死链含 `references/*.md`、SSOT 一致性、顶栏版本对齐、`description` 字节与 Tag）
   * **一键更新 / 修复**：`python -B .../check_skills_status.py update <skill>` / `repair <skill>`

---

## 2. 深度参考手册

* 📘 **全量 24 技能自然语言 Prompt 实战矩阵**：[`references/prompt_matrix.md`](references/prompt_matrix.md)
* 📘 **技能异常诊断与 Manifest 修复指南**：[`references/skill_repair_guide.md`](references/skill_repair_guide.md)
