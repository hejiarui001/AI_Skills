# `obra/superpowers` Distilled Playbook (v1.0.0)

> 来源蒸馏：`obra/superpowers`（聚焦 `verification-before-completion`、`systematic-debugging`、`Global Constraints` 与双阶段审查）。  
> 本手册不整包引入外部通用触发词，仅保留经本地工程constraints筛选的高密度可复用模板，供按需查阅与后续二次蒸馏。

---

## 1. 交付前实证门禁：反合理化对照表

| 常见侥幸表述 / 借口 | 为什么不可接受 | 强制动作 |
| :--- | :--- | :--- |
| “应该可以了 / 理论上通了” | 未经物理运行验证的纸面推演 | 立即 `Identify -> Run -> Read -> Verify` |
| “上一轮跑过，这次只改了注释/小地方” | 改动可能影响导入、编码、字节预算或行号校验 | 在当前轮重新完整运行对应门禁 |
| “只跑了单个测试函数，没跑全套” | 局部通过会掩盖回归与 SSOT 失步 | 跑完整验收命令并检查退出码 |
| “linter / compile 通过了” | 语法编译 ≠ 运行逻辑、寄存器行为或渲染正确 | 补充行为测试 / 真机输出 / 渲染目视 |
| “子代理说已完成” | 缺乏第一手证据，可能误判 | 检查 diff、文件存在性与验证输出后再报完成 |

### 五步实证输出模板

```text
[Verify] Command: <exact command>
[Verify] ExitCode: 0
[Verify] KeyEvidence: <passed counts / critical lines / file bytes>
[Verify] Result: PASS (matches claim: <exact claim>)
```

---

## 2. 四阶段根因调试检查清单 (Systematic Debugging Checklist)

### Phase 1: Root Cause Trace
- [ ] 读取完整报错日志、堆栈、退出码或硬件寄存器/抓包计数器。
- [ ] 若错误发生于深层调用，逐层打印输入参数，确认脏值第一次出现的边界。
- [ ] 确认本次环境事实：OS、工作目录、虚拟环境、网络代理、芯片供电与时钟树。

### Phase 2: Working Reference Diff
- [ ] 找到同仓库/同协议下已验证正常的参考实现并完整通读。
- [ ] 列出全部差异：依赖版本、配置字段、换行符 (CRLF/LF)、权限位 (`+x`)、字节序、网格对齐、供电域。

### Phase 3: Single-Variable Hypothesis Test
- [ ] 显式声明假设：`H1: 因 <X> 导致 <Y>，预期改动 <最小变更> 后 <可观测结果>`。
- [ ] 若失败：**先回滚 `H1` 的改动**，严禁在失败补丁上继续叠加 `H2`。
- [ ] **熔断联动**：连续 **2 轮**未收敛时，停止猜测补丁，转入底层取证或调用 `session-checkpoint-advisor` 评估断点回退。

### Phase 4: Minimal Repro & Single-Point Fix
- [ ] 先写出最小复现命令/脚本并亲眼看到它失败（Red）。
- [ ] 仅做一处解决根因的改动（Green），不夹带顺手重构。
- [ ] 重新运行最小复现 + 回归/门禁检查（Verify），再清理临时文件。

---

## 3. Global Constraints Block 复用模板

在多步任务计划顶部或派发子代理的 Prompt 顶部粘贴并按领域裁剪：

```markdown
## Global Constraints (Inherited by All Executors / Subagents)
1. **Desktop Zero-Intrusion**: Never write files or shortcuts to Desktop / `~/桌面`.
2. **Environment & Paths**: Use `pathlib.Path` (no hardcoded user paths); Python packages strictly in `uv`/`.venv`; `.sh` LF+`+x`, `.bat` CRLF.
3. **Privacy & Git Boundaries**: Never commit `比赛发票`, `E:\Internet\Messages`, or plaintext keys/tokens/proxy URIs.
4. **Network & Host Protection**: Keep `192.168.8.x` / `ether2` allow-first; never kill `RemotePC_Service`, `lmgrd`, or `Bitwarden`.
5. **Skill/Doc Budgets**: `SKILL.md <= 80` lines; run `python -B` inside `AI_Skills` to avoid `__pycache__`.
```

---

## 4. 双阶段审查模板 (Two-Pass Review)

| 轮次 | 审查焦点 | 检查项 | 阻断条件 |
| :---: | :--- | :--- | :--- |
| **Pass 1** | **Spec Compliance**（规格合规） | 是否覆盖全部需求？是否越界修改无关文件？是否违反 `Global Constraints`？ | 任一需求遗漏、越界修改或触犯红线 |
| **Pass 2** | **Code Quality**（工程质量） | 边界条件与异常处理是否完备？有无死代码/重复逻辑/临时脏污？测试是否真实有效？ | 无实证测试、残留 `.tmp`/`__pycache__` 或明显缺陷 |

---

## 5. 上游重蒸馏指引 (Re-Distillation Guide)

后续再次检视 `obra/superpowers` 新版本时，仅重点扫描：
1. 新增或改版的流程守卫规则（规划、TDD、debugging、review、subagent 路由）；
2. 与本地 23 项技能是否出现能力重叠或更优的防幻觉措辞；
3. 严禁整包覆盖安装，只将增量有效心法压缩至本手册或 `SKILL.md`（保持 `<80` 行）并递增 SemVer。
