---
name: graphify
version: 1.0.0
description: "本地静态代码知识图谱（Tree-sitter AST）：无 API Key 离线建图、依赖路径/影响面查询与 HTML/SVG 导出。Trigger on: graphify, 代码图谱, 依赖分析, 调用链, /graphify。"
license: MIT
metadata:
  version: v1.0.0
  author: Graphify-Labs (slimmed for AI_Skills SSOT)
---

# Graphify Knowledge Graph (v1.0.0)

基于 Tree-sitter 的零 API 成本本地静态代码知识图谱 CLI（PyPI 包名双 `y`: `graphifyy`，CLI 命令单 `y`: `graphify`）。仅用于中大型源码仓索引，默认忽略 `.git`、模型权重、视频与大二进制目录。

---

## 1. 核心离线命令（无需 LLM API Key）

```bash
# 1. 本地 AST 静态提取建图（产出 <dir>/graphify-out/graph.json）
graphify extract "<repo_dir>" --code-only

# 2. 聚类与生成报告（跳过 LLM 命名；大图加 --no-viz）
graphify cluster-only "<repo_dir>" --no-label

# 3. 精准查定义 / 调用方 / 影响面 / 架构枢纽 / 循环依赖
graphify def "<symbol>" --graph "<repo_dir>/graphify-out/graph.json"
graphify callers "<symbol>" --graph "<repo_dir>/graphify-out/graph.json"
graphify affected "<symbol>" --graph "<repo_dir>/graphify-out/graph.json"
graphify god-nodes --top 10 --graph "<repo_dir>/graphify-out/graph.json"
graphify cycles --graph "<repo_dir>/graphify-out/graph.json"

# 4. 关系路径与节点解释 / 图谱查询
graphify query "<question>" --graph "<repo_dir>/graphify-out/graph.json"
graphify path "<A>" "<B>" --graph "<repo_dir>/graphify-out/graph.json"
graphify explain "<node>" --graph "<repo_dir>/graphify-out/graph.json"
```

## 2. 导出与增量维护

* 增量代码重建（无 LLM）：`graphify update "<repo_dir>"`
* 导出交互图/调用流：`graphify export html` / `graphify export callflow-html` / `graphify export svg`
* **隔离红线**：严禁将大型 `graphify-out/` 误提交入代码仓库，建图前确认 `.gitignore` 或放在临时目录。

## 3. 深度参考手册（渐进式下沉）

* 📘 **完整工作流手册（原版全文）**：[`references/full_workflow_guide.md`](references/full_workflow_guide.md)
* 📘 **查询与遍历规范**：[`references/query.md`](references/query.md)
* 📘 **导出格式说明**：[`references/exports.md`](references/exports.md)
* 📘 **增量更新 / 监听 / 提取规范**：[`references/update.md`](references/update.md) · [`references/add-watch.md`](references/add-watch.md) · [`references/extraction-spec.md`](references/extraction-spec.md)
