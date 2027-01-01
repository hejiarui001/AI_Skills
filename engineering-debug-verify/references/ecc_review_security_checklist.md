# ECC Code Review & Security Verification Checklist

> 提炼自 `affaan-m/ECC`（`rules/common/code-review.md` 与 `rules/common/security.md`），作为 `engineering-debug-verify` 双阶段审查的按需参考清单（零常驻 Token）。

## 1. Security Review Checklist (CRITICAL — Block on Failure)

- [ ] 无硬编码密钥、API Key、Token、Cookie 或私密路径落入 Git / Prompt
- [ ] 所有外部输入（CLI 参数、HTTP、表单、文件路径）经过校验与边界限制
- [ ] SQL 使用参数化查询，无字符串拼接注入
- [ ] Web 输出已做 XSS 转义/净化，关键写接口有 CSRF 与限流保护
- [ ] 身份认证与最小权限（PoLP）已验证
- [ ] 防路径穿越（Path Traversal）与符号链接逃逸
- [ ] 错误信息与日志不泄露凭据、栈敏感状态或隐私数据

## 2. Code Quality Checklist (HIGH / MEDIUM)

- [ ] 代码可读、命名清晰、函数职责单一（建议 `<50` 行）
- [ ] 文件高内聚（软上限 `~800` 行，超长需注明合理原因）
- [ ] 嵌套不超过 4 层（优先早返回 guard clause）
- [ ] 错误显式处理，无静默吞异常
- [ ] 无调试残留（`console.log`、临时 `print`、调试断点）
- [ ] 非表象补丁：修共享函数根因，而非在每个调用方复制防御
- [ ] 新增核心逻辑具备可复现验证用例 / 自检

## 3. Review Severity Gate

| 级别 | 含义 | 处置 |
| :--- | :--- | :--- |
| **`CRITICAL`** | 安全漏洞或数据丢失风险 | **BLOCK** — 必须修复后再提交 |
| **`HIGH`** | 明显 Bug 或重大质量隐患 | **WARN** — 合并前优先修复 |
| **`MEDIUM`** | 可维护性问题 | **INFO** — 酌情优化 |
| **`LOW`** | 风格或小建议 | **NOTE** — 可选 |
