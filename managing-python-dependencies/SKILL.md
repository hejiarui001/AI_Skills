---
name: managing-python-dependencies
version: 1.2.0
description: "Python 虚拟环境与依赖隔离铁律：严禁全局 pip install，按优先级探测 uv/poetry/pipenv/conda/venv 与版本钉死。Trigger on: pip install, python dependency, requirements.txt, venv, uv。"
license: Apache-2.0
metadata:
  version: v1.2.0
  author: Antigravity
---

# Python Dependency & Environment Isolation Rule

本技能强制规范 Python 运行环境与依赖治理，杜绝全局 `pip install` 污染宿主操作系统。

---

## 1. 核心铁律与防御准则 (Non-Negotiable Rules)

1. **严禁全局安装 (Global Install Prohibited)**：
   * 绝对禁止在宿主全局环境中直接运行裸 `pip install <package>`；
   * CLI 工具统一用 `uv tool install`，项目开发统一在虚拟环境（`.venv`）内安装。
2. **工具链优先级探测 (Respect Project Tooling)**：
   * 安装任何依赖前，必须探测既有配置文件，严禁用不同工具覆盖项目既有生态；
   * 探测顺序：**uv (`uv.lock`) -> Poetry (`[tool.poetry]`) -> Pipenv (`Pipfile`) -> Conda (`environment.yml`) -> venv (`requirements.txt`)**。
3. **Windows `uv` 解释器显式钉死 (LTS Wheel Guard)**：
   * 当 `uv` 默认选用较新托管 Python（如 `3.15`）导致 `tree-sitter` / `onnxruntime` 等 C 扩展缺少预编译 wheel（无 MSVC 编译失败）或静默降级旧版包（如 `markitdown[all]` 退回 `0.0.2`）时，必须显式传入 **`--python 3.12`**（本机 LTS）。
4. **默认工作流规范 (Default venv + pip)**：
   * 若无专属管理器，使用显式虚拟环境路径调用：
     - **Linux**: `.venv/bin/pip install <pkg> && .venv/bin/pip freeze > requirements.txt`
     - **Windows (PS 5.1)**: `.\.venv\Scripts\pip.exe install <pkg>; .\.venv\Scripts\pip.exe freeze > requirements.txt`
5. **复合预检探针 (Composite Pre-Flight Probe)**：
   * 优先通过单行复合 Python 指令核验解释器版本与关键库。

---

## 2. 深度参考手册

* 📘 **包管理器检测大表与多平台对照**：查阅 [`references/package_managers.md`](references/package_managers.md)。
