# 全量技能自然语言指令矩阵手册 (Prompt Matrix Reference)

本文档承载 `skills-navigator` 的完整 **24 项**专业技能中英文常用指令、典型触发话术与实战 Prompt 矩阵。

---

### 01. 嵌入式与硬件全栈工程 (Embedded & Hardware Suite · 5 项)
* 🏆 **嵌入式软硬件全栈工程大师 (`embedded-engineering-master`)**:
  - *“帮我把这个气泵驱动写完并烧进板子里测一下”*
  - *“设计 24V 转 12V 10A 同步降压电源模块，核验 MP9928GF 封装与立创商城 BOM C 码”*
  - *“将超长器件手册 docx 无 Office 导出带书签和目录的 PDF”*
* ⚡ **STM32 工业编码与 PIA 架构 (`embedded-stm32-rules`)**:
  - *“以 MDK-ARM + CMake 双工作流模式初始化新工程”*
  - *“按照 PIA 架构与标准目录规范重构当前工程”*
  - *“用 HAL 库写一个双缓冲 UART DMA 接收驱动并检查合规性”*
* 🛠️ **固件烧录与硬件调试 (`cortex-m-pyocd`)**:
  - *“检测一下插在电脑上的 ST-Link 和单片机型号”*
  - *“把 build/firmware.bin 烧进单片机 Flash”*
* 🔌 **工业级串口实机联调 (`industrial-serial-agent`)**:
  - *“扫描当前电脑可用的 COM / ttyUSB 端口（排除蓝牙口）”*
  - *“向串口发送一条 AT 指令测试连通性”*
* 🎨 **嘉立创EDA 官方联动 (`easyeda-api`)**:
  - *“接入当前嘉立创EDA工程，在 A4 图框内分区绘制原理图并清零严格 DRC 告警”*
  - *“在嘉立创EDA里把选中的网络标号批量改成 VCC_3V3”*

---

### 02. 系统管理与学术办公 (System & Academic Suite · 7 项)
* 🔍 **全盘文件秒搜 (`everything-search`)**:
  - *“帮我搜一下电脑里所有的 .ioc 工程”*
  - *“找一下名字包含 motor 的 SOLIDWORKS 零件”*
* 📚 **Zotero 文献与手册 (`zotero-assistant`)**:
  - *“查一下我 Zotero 里的 STM32F4 芯片手册”*
  - *“总结一下我文献库里最近添加的论文”*
* 💰 **高校发票报销与合规审计 (`invoice-audit-master`)**:
  - *“按支付时间标注 27 赛季物料目录，同步刷新 TEMP 台账与财务明细报表”*
  - *“审计一下这个批次里的所有发票合规性与税号，导出 11 列标准总账”*
* 💻 **电脑体检与双系统工具箱管家 (`pc-maintenance-master`)**:
  - *“清理高内存进程，治理 WebView2 / Chrome 扩展占用并检查同步冲突”*
  - *“根据 EventID 225 排查阻碍并安全弹出外置 G 盘，完成双系统交接”*
* 📝 **Git 智能日报与周报 (`git-worklog-reporter`)**:
  - *“根据我今天的 git 提交写一份今日研发日报”*
  - *“整理我过去 7 天的代码修改生成一份结构化周报”*
* 🌐 **发散搜索与多维信息调研导航 (`divergent-search-guide`)**:
  - *“帮我查一下怎么申请国外域名/免实名 VPS，重点看社区真实踩坑帖”*
* 🌍 **Astro 5 个人静态站研发与发布 (`astro-site-ops`)**:
  - *“给个人网站新增博客/教程或 Canvas 小游戏，构建验证 Pagefind 搜索并推送 GitHub Actions”*
  - *“配置 Pages CMS 或站内单仓库 Fine-Grained PAT 原地发帖”*

---

### 03. 路由、VPS 代理与云端网关 (Network, VPS & Sync Gateway · 4 项)
* 🌐 **路由系统运维与边缘 NOC 大师 (`routeros-network-master`)**:
  - *“巡检主路由运行状态、扩容假卡卸载 Flash 灾备与 192.168.8.x 命脉”*
  - *“核查 M710q 边缘节点 `/opt/00~04`、AdGuard 校园网双栈分流与 Suricata IPS 联动”*
* 🛡️ **云端 VPS 安全加固与 Mihomo 链式代理 (`vps-proxy-ops`)**:
  - *“解决 VPS 访问 Google AI 送中 400 报错，部署原生 IPv6 / WARP 双栈精细分流”*
  - *“在全局 Script.js 固化 CFPilot 纯 WS 优选与防泄漏，零中断优化 Verge 卡顿”*
* 🚀 **P2P 穿透与低延迟串流大师 (`p2p-streaming-master`)**:
  - *“测试平板 Moonlight 串流延迟并运行 EasyTier 230 发阶梯压力测试”*
  - *“临时切换到 Tailscale 备用通道或启动局域网 APK 分发”*
* 🔄 **云协同与防断网熔断网关 (`google-sync-guard`)**:
  - *“探测当前 Google 云端网络连通性并检查离线 WAL 队列”*

---

### 04. 云原生大数据工程 (GCP Cloud & BigData Suite · 1 项)
* 📊 **GCP 云原生大数据全栈套件 (`gcp-bigdata-suite`)**:
  - *“优化这条 BigQuery SQL 扫描性能，或编写 BQML / BigFrames 流水线”*
  - *“设计生产合规的 GCS 生命周期策略并调优 gcsfuse 挂载”*
  - *“编写 Airflow 3 TaskFlow DAG，或用 dbt / Dataform / Dataflow 处理数据”*
  - *“校验 GCP ADC 认证并构建 BigQuery 数据大屏”*

---

### 05. Agent 运行治理与元能力 (Governance & Meta Suite · 7 项)
* 🧭 **技能全景总控、更新与修复管家 (`skills-navigator`)**:
  - *“技能清单” / “检查技能更新” / “运行发布门禁校验” / “修复技能 manifest 报错”*
* 🛰️ **会话断点与跨会话记忆顾问 (`session-checkpoint-advisor`)**:
  - *“当前聊得太长了，帮我分析精确回退锚点并生成免探接力 Prompt”*
  - *“用 SQLite FTS5 索引检索历史会话里的送中/MP9928GF 踩坑记录，或导出蒸馏快照”*
* 🧹 **工作区全区扫描与资产治理 (`workspace-ops-audit`)**:
  - *“对这个文件夹做全区扫描、Python 编译静检、.venv 脱水、docs 合并与 Git 对象健检”*
* 🧪 **通用工程调试与实证交付门禁 (`engineering-debug-verify`)**:
  - *“按四阶段根因追踪定位这个 Bug，并用五步实证门禁附证据确认修复完成”*
* 🔬 **数据科学与交互式笔记本规范 (`notebook-data-science`)**:
  - *“按照专业数据科学规范重构并审计这个 Jupyter Notebook”*
* 🛡️ **误删防御与三级命令护栏 (`accidental-data-loss-prevention`)**:
  - *“用 command_guardrail 预检高危命令，拦截越权/强删/保护进程误杀并要求人工确认”*
* 🐍 **Python 环境依赖隔离防污染 (`managing-python-dependencies`)**:
  - *“审计当前项目的虚拟环境（uv/poetry/venv）与依赖健康度”*
