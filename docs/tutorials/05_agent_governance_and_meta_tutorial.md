# Agent 运行治理、元能力与安全守则教程 (Agent Governance & Meta Tutorial)

> **领域定位**：Antigravity Agent 自进化机制、技能库巡检修复与门禁 v2.2、工作区全区扫描与文档合并、会话断点内省与 FTS5 跨会话记忆、根因调试与实证交付、三级命令护栏与依赖隔离  
> **联动技能群**：`skills-navigator`、`session-checkpoint-advisor`、`workspace-ops-audit`、`engineering-debug-verify`、`notebook-data-science`、`accidental-data-loss-prevention`、`managing-python-dependencies`  
> **更新机制**：随 Agent 技能扩展、上游同步与环境适配持续循环演进

---

## 一、 Agent 自进化与运行治理闭环

```text
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│ 1. 技能总控与更新│ ──> │ 2. 高危操作防线 │ ──> │ 3. 依赖隔离治理 │
│ skills-navigator│     │loss-prevention  │     │python-dependenci│
└─────────────────┘     └─────────────────┘     └─────────────────┘
         │                                               │
         ▼                                               ▼
┌─────────────────┐                             ┌─────────────────┐
│ 5. 断点与全区治理│ <────────────────────────── │ 4. 严谨数据科学 │
│checkpoint/audit │                             │notebook-science │
└─────────────────┘                             └─────────────────┘
```

---

## 二、 阶段实战指南与技能联动矩阵

### 1. 技能库总控、健康巡检、上游更新与损坏修复
* **核心目标**：统一管控全局 24 项专业技能，监控 GitHub 上游提交，提供一键同步、manifest 修复与 `verify_release_gate.py` (`v2.2`) 七重一致性门禁（含 `references/*.md` 死链扫描）。
* **【联动技能】**：[`skills-navigator`](../../skills-navigator/SKILL.md)
  - *触发示例*：“技能清单”、“检查技能更新”、“更新 嘉立创EDA技能”、“修复损坏的技能清单”。

### 2. 高危破坏性指令拦截防线
* **核心目标**：防范不可逆的数据破坏（SQL DROP/TRUNCATE、跨目录 `rm -rf`、云端存储桶删除）。
* **SOP 规范**：任何不可逆破坏操作前，**强制停止并输出红色警示**，必须获得用户显式人工确认后方可执行。
* **【联动技能】**：[`accidental-data-loss-prevention`](../../accidental-data-loss-prevention/SKILL.md)
  - *触发示例*：“拦截高危 DROP TABLE 或格式化操作”。

### 3. Python 虚拟环境防全局污染与多工具链检测
* **核心目标**：严禁向全局环境执行 `pip install`，强制检查当前工作区的 `.venv` 虚拟环境，按优先级探测 uv / Poetry / Pipenv / Conda / venv。
* **【联动技能】**：[`managing-python-dependencies`](../../managing-python-dependencies/SKILL.md)
  - *触发示例*：“审计当前项目的虚拟环境与依赖健康度”。

### 4. 数据科学与交互式 Notebook 研发军规
* **核心目标**：规范机器学习实验（分类、聚类、时间序列、统计检验）结构，严禁无序调试代码，产出出版物级可视化图表。
* **【联动技能】**：[`notebook-data-science`](../../notebook-data-science/SKILL.md)
  - *触发示例*：“按照专业数据科学规范重构并审计这个 Jupyter Notebook”。

### 5. 长会话回退、断点研判与破局续接
* **核心目标**：当会话过长、上下文被污染或陷入重试死锁时，精准研判最佳回退位点，执行工作区资产防崩检查，自动合成即插即用的破局重生 Prompt。
* **【联动技能】**：[`session-checkpoint-advisor`](../../session-checkpoint-advisor/SKILL.md)
  - *触发示例*：“会话太长了，帮我分析回退节点”、“回退后我要说什么”。

### 6. 工作区全区扫描、文档合并与资产清理
* **核心目标**：对复杂工程目录执行体量盘点、活跃 `.py` 内存 `compile()` 静检、桌面违规脚本清理、`.venv/dist` 脱水确认、权威 `docs/` 合并与 `README/TASK` 对齐。
* **【联动技能】**：[`workspace-ops-audit`](../../workspace-ops-audit/SKILL.md)
  - *触发示例*：“对这个文件夹做全区扫描、无用脚本清理、docs 合并与文档对齐”。

### 7. 通用工程根因调试与实证交付门禁
* **核心目标**：蒸馏自 `obra/superpowers`，通过五步实证门禁（`Identify -> Run -> Read -> Verify -> Claim`）、四阶段根因追踪、`Global Constraints` 约束块与双阶段审查，杜绝未验证的臆测性交付。
* **【联动技能】**：[`engineering-debug-verify`](../../engineering-debug-verify/SKILL.md)
  - *触发示例*：“按四阶段根因调试排查，附新鲜测试证据后再报完成”。

---

## 三、 实战踩坑手记与经验增量池 (Hard-Won Knowledge)

1. **Token 预算防爆炸法则（Progressive Disclosure）**：
   - 技能主文件 `SKILL.md` 必须严控在 80 行以内，只保留关键红线、CLI 命令与状态标签；
   - 详尽的实现代码、SOP 步骤与案例必须下沉至 `references/`，按需调阅，绝不常驻上下文；
2. **三段式版本号演进协议 (SemVer)**：
   - 重大架构重构升 `MAJOR`，功能性新增/新外设支持升 `MINOR`，文档修补与时钟参数微调升 `PATCH`；
3. **双端协同 Git 冲突防御**：
   - 更新技能前必须运行 `git fetch origin main`；
   - 若远端有更新，先执行 `pull` 并在本地完成语义分析与增量融合，确认无误后再 `push`；
4. **七重发布门禁 (`verify_release_gate.py v2.2`) 与 Git 缺失 `.pack` 修复**：
   - 门禁强制同步校验 `README.md` 与 `ARCHITECTURE.md` 顶栏版本标识对齐 `CHANGELOG.md` 最新版；
   - 工作区若遇 `.git/objects/pack/*.pack` 丢失，禁止重置工作树，通过仓外显式 `-c http.proxy=http://127.0.0.1:7897 clone --bare` 补齐缺失 `.pack` 无损恢复；
5. **会话云端私密库脱敏归档与本地 `brain/` 轻量化**：
   - 导出前过滤 `brain/<id>/scratch/.venv` 与敏感报销合成 PDF，校验 `Markdown_Transcripts/*.md` 零明文凭据后推送云端私密库；区分 UI `Archive`（仅隐藏仍占磁盘）与 `DeleteConversation`（获用户显式授权后物理释放数百 MB `brain/` 空间）。
