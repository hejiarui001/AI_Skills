# Astro 5 个人静态站研发、原地发布与验收手册 (Playbook v1.0)

> 适配技术栈：Astro 5 + Pagefind + KaTeX + Mermaid + Pages CMS + GitHub Actions / Pages。

---

## 1. 标准目录与配置映射

| 路径 | 职责 | 维护要点 |
| :--- | :--- | :--- |
| `src/site.config.ts` | 站名、导航、邮箱、里程碑、实验台 | 单文件集中维护，避免硬编码散落各页面 |
| `src/data/site-diy.json` | 站长昵称、壁纸图库、遮罩/透明度、强调色 | 与 `.pages.yml` `site-diy` 节点字段对齐 |
| `src/data/resources.json` | 学习资料与工程书签分类清单 | 按「嵌入式与控制 / 硬件与电源 / 信号处理与数学 / 网络与工具链」维护 |
| `src/content/{blog,docs,projects}` | 博客、知识库教程、开源项目 | 新增 `.md` 自动进入列表与 Pagefind 全文索引 |
| `.pages.yml` | Pages CMS（MIT 开源）Schema | 图片统一入 `public/images`，前端引用前缀 `/images` |
| `.github/workflows/deploy.yml` | GitHub Pages 自动构建发布 | Node 20 执行 `npm ci && npm run build` 后部署 `./dist` |

---

## 2. 页面交互与工程规范

1. **三栏对称工作台**：宽屏可采用左侧高频公式/资料工具栏、中栏正文/动态流、右侧卡片与目录；滚动监听使用 `requestAnimationFrame` 节流并在页面切换时注销。
2. **原生 Canvas 小游戏规范**：
   - 按 `Math.min(window.devicePixelRatio || 1, 2)` 适配 HiDPI；
   - 物理步进使用钳制后的 `dt` 兼容高刷屏，碰撞盒适度内缩改善手感；
   - 通过 CSS 变量 + `MutationObserver` 自动响应明暗主题切换，切标签页 (`visibilitychange`) 自动暂停。
3. **视图过渡与 XSS 防护**：
   - 所有初始化函数挂接 `astro:page-load`（兼容 Astro View Transitions）；
   - 如 `404.astro` 回显当前路径诊断栏，必须使用 `textContent` 安全写入。
4. **Pagefind 排除标记**：`404.astro`、纯工具弹窗等非内容容器标注 `data-pagefind-ignore`，避免污染离线搜索权重。

---

## 3. 站内原地发帖与单仓库 Fine-Grained PAT 创建清单

为减少切换外部 CMS 后台的摩擦，站内可提供社交化原地发布弹窗（发动态 / 写博客 / 配图自动压缩上传至 `public/images/`）：

1. 打开 GitHub Fine-Grained Token 创建页：`https://github.com/settings/personal-access-tokens/new`；
2. 命名可辨识（如 `blog-publisher`），有效期设为 `90 days` 或 `Custom`（最多 1 年）；
3. **Repository access** 必须选择 **`Only select repositories`**，仅勾选个人站点单仓库（严禁选 `All repositories`）；
4. **Repository permissions** 仅授予最小权限 **`Contents: Read and write`**（其余保持 `No access`）；
5. Token 仅保存在用户浏览器本地（或密码管理器），严禁提交进 Git 仓库、贴入公开 Issue 或明文写入配置。

---

## 4. EasyEDA 开源硬件展厅联动与隐私红线

- 同步个人/主赛团队嘉立创 EDA 工程至 `/projects/` 前，先核对 [`easyeda-api`](../../easyeda-api/SKILL.md) 多团队隐私边界：**默认跳过硬件团队私有工程**；
- 仅公开用户逐项确认的工程清单，并为每个项目显式标注开源硬件协议（如 `CERN-OHL-S v2`）；
- 导出 PCB 渲染图至 `public/images/` 前检查图中不含敏感私有项目名、内网地址或个人信息。

---

## 5. 收尾与上线 DoD 验收清单

- [ ] 移除全部测试草稿/演示文章；
- [ ] `npm.cmd run build` 退出码 `0`（确认静态页数与 Pagefind 索引词数正常）；
- [ ] 敏感词扫描零命中（内网 IP、密码、订阅 URL、Token）；
- [ ] 停止本地预览（`127.0.0.1:4321`）与 EasyEDA 桥接（`127.0.0.1:49620`）等临时后台进程；
- [ ] `git push origin main` 后确认 GitHub Actions deploy job `completed / success`，且首页、`/blog/`、`/docs/`、`/projects/`、`/arcade/`、`/search/` 线上均返回 `HTTP 200`。
