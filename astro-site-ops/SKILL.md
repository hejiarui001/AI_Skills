---
name: astro-site-ops
version: 1.0.0
description: "Astro 5 个人站研发与发布：Pagefind/Mermaid、Canvas、Pages CMS、单仓库PAT与Actions验收。Trigger on: 个人网站, astro, github pages, pages cms, 博客发布。"
license: Apache-2.0
metadata:
  version: v1.0.0
  author: Antigravity
---

# Astro Personal Site Ops (v1.0)

沉淀自 `06_Personal_Website`（Astro 5 + Pagefind + Mermaid + Pages CMS + GitHub Pages）研发与发布实战，固化结构规范、最小权限原地发帖与上线验收闭环。

---

## 1. 架构基线与内容集合

* **单源配置**：站点信息、导航与个人资料收敛于 `src/site.config.ts`；可编辑外观/背景图库/学习书签位于 `src/data/{site-diy,resources}.json`。
* **内容集合**：`src/content/{blog,docs,projects}` 统一由 `content.config.ts` 定义 Schema，并通过根目录 `.pages.yml` 与 MIT 开源 Pages CMS 双向映射。
* **交互与休闲区**：零依赖原生 Canvas 小游戏抽取为共享组件（复用在 `/arcade/` 与 `404.astro`），支持 HiDPI（DPR 上限 `2`）、`dt` 归一化物理与 CSS 变量主题自适应。

---

## 2. 本地构建、预览与搜索核验

* **PowerShell 兼容**：Windows 若禁用 `npm.ps1`，统一使用 `npm.cmd` / `npx.cmd`。
* **搜索离线索引**：`npm run dev` 热更新阶段**不加载 Pagefind 离线索引**；验证 `/search/` 必须运行 `npm run build && npm run preview`。
* **离线依赖与视图过渡**：`mermaid` 与 `katex` 走本地 npm 依赖 + 动态懒加载，避免强依赖外链 CDN；所有动态 DOM、进度条、TOC 高亮与主题监听必须兼容 `astro:page-load` 视图过渡并做好 `rAF`/事件自清理。

---

## 3. 最小权限发布与安全红线

1. **站内社交化原地发布（Fine-Grained PAT）**：GitHub 凭据必须使用 **Fine-Grained PAT**，限定 **`Only select repositories`**（仅勾选个人站点单仓库）、最小 `Contents: Read and write`、有效期 `90` 天~`1` 年；仅存浏览器本地，严禁写入仓库或日志。
2. **公开隐私与开源协议门禁**：推送前核验无内网 IP、密码、订阅 URL 或私密配置；同步嘉立创 EDA 开源硬件展厅时联动 [`easyeda-api`](../easyeda-api/SKILL.md) 隐私边界（**默认禁读硬件团队私有工程**，仅导出授权清单并标注 `CERN-OHL-S v2` 等协议）。
3. **收尾与上线验收**：发布前移除测试文章/草稿，停止本地 Astro 预览与 EasyEDA 桥接等临时后台服务；推送 `main` 后核验 GitHub Actions workflow 状态为 `completed / success` 且关键路由返回 `HTTP 200`。

---

## 4. 深度参考手册

* 📘 **目录映射、Pages CMS / PAT 配置与发布 DoD 清单**：[`references/astro_site_ops_playbook.md`](references/astro_site_ops_playbook.md)
