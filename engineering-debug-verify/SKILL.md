---
name: engineering-debug-verify
version: 1.1.0
description: "工程调试与实证交付：五步实证门禁、四阶段根因追踪、约束块与双阶段审查。Trigger on: 根因调试, 交付验证, 实证门禁, debug, verify, superpowers。"
license: Apache-2.0
metadata:
  version: v1.1.0
  author: Antigravity
---

# Engineering Debug & Verification Gate (v1.1.0)

蒸馏自 `obra/superpowers` 的工程执行防幻觉核心框架：把“先查根因、单变量验证、附实证才声称完成”固化为可执行的微观纪律，与全局“二轮熔断”无缝衔接。

---

## 1. 交付前实证五步门禁 (Verification-Before-Completion)

**铁律**：没有当前上下文内刚跑出的新鲜输出证据，禁止声称“已修复 / 已通过 / 已完成”。

1. **Identify**：明确哪一条精确命令能证明当前声明（构建、单测、门禁脚本、抓包或渲染图）。
2. **Run**：完整重新执行该命令（禁止复用旧结果或只跑半套）。
3. **Read**：通读完整输出、退出码（`exit code`）与失败/警告计数。
4. **Verify**：逐项比对实际输出是否与结论严格一致。
5. **Claim**：仅在通过后，附带命令与关键输出摘要陈述结论。

**禁用措辞**：`应该可以`、`大概率没问题`、`看起来正确`、`理论上生效`、`diff 很干净所以通过`。

---

## 2. 四阶段根因调试 (Systematic-Debugging)

在触发全局“二轮熔断”之前，每一轮排障严格按四阶段推进：

1. **Phase 1 — 反向溯源**：沿错误栈/数据流/寄存器向上游追到真实源头，禁止只在表象处打补丁。
2. **Phase 2 — 对照 diff**：在同仓库找可工作的参考实现，完整阅读并逐项列出差异与环境假设。
3. **Phase 3 — 单变量假设验证**：写出单条可证伪假设（`我认为 X 是根因，因为 Y`），做最小改动；失败立即回滚再换假设，**严禁叠加多个补丁**。连续 2 轮未收敛立即触发熔断取证或回退。
4. **Phase 4 — 最小复现 + 单点修复**：先固化最小复现用例/脚本确认失败，再实施单点根因修复，最后过第 1 节五步实证门禁。

---

## 3. Global Constraints Block 与双阶段审查

复杂任务拆解或派发子代理前，在计划顶部固定 **`Global Constraints`** 块（如引脚锁定、禁止新增运行时依赖、Python 仅走 `uv/venv`、敏感目录隔离、桌面零入侵），所有执行者强制继承。

收尾审查拆分为两个独立轮次：
1. **Spec Compliance Review**：逐条核对需求、约束与边界是否 100% 达成（无遗漏、无越界改动）。
2. **Code Quality Review**：检查简洁性、错误处理、跨平台路径、可测性与脏污自洁。

---

## 4. 深度参考手册

* 📘 **蒸馏实战手册（反合理化对照表、调试清单、约束与双审模板、重蒸馏指南）**：[`references/superpowers_distilled_playbook.md`](references/superpowers_distilled_playbook.md)
* 📘 **ECC 精选代码审查与安全核查清单**：[`references/ecc_review_security_checklist.md`](references/ecc_review_security_checklist.md)
