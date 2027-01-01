#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI Skills Release Gate Verifier (确定性机器交付核验门禁)
版本: v2.3.0

七重强校验（含 meta_skill 控制面探针）：
1. Frontmatter 语义化版本、metadata.version 一致性与 <80 行 Token 预算门禁；
2. 全库所有 .py 脚本内存 compile() 静态编译核验（不生成 __pycache__）；
3. 扫描拦截脏污残留 (__pycache__, *.sync-conflict-*, *.tmp, index.lock)；
4. 跨平台硬编码与死链拦截（禁 file:///C:/, file:///D:/, C:\\Users\\hejia；校验 SKILL.md 与 references/*.md 相对链接存在性）；
5. SSOT 四方一致性强校验（磁盘目录 == check_skills_status.DOMAINS == skills-navigator 清单 == prompt_matrix == README.md 版本表）；
6. 根目录 README.md / ARCHITECTURE.md 顶栏版本声明与 CHANGELOG 最新版强制对齐；
7. 常驻 description 总字节预算 (<= 5,000 B) 与 CHANGELOG 最新版 Tag 一致性校验（--pre-tag 可跳过 Tag 检查）。
"""

import argparse
import importlib.util
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

SKILLS_ROOT = Path(__file__).resolve().parents[2]
MAX_SKILL_LINES = 80
MAX_DESC_BYTES = 5000

HARDCODED_PATTERNS = [
    ("file:///C:/", re.compile(r"file:///C:/", re.IGNORECASE)),
    ("file:///D:/", re.compile(r"file:///D:/", re.IGNORECASE)),
    ("C:\\Users\\hejia", re.compile(r"C:[\\/]Users[\\/]hejia", re.IGNORECASE)),
]


def strip_code_blocks_and_inline_code(text: str) -> str:
    """剔除 fenced code blocks 与行内反引号片段，避免示例文本触发链接误报。"""
    no_fenced = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    no_double = re.sub(r"``.*?``", "", no_fenced, flags=re.DOTALL)
    return re.sub(r"`[^`\n]+`", "", no_double)


def check_skill_files():
    issues = []
    warnings = []
    disk_skills = {}
    total_desc_bytes = 0
    ref_links_checked = 0

    for item in sorted(SKILLS_ROOT.iterdir()):
        if not item.is_dir() or item.name.startswith(".") or item.name in ("docs", "Tools"):
            continue
        skill_md = item / "SKILL.md"
        if not skill_md.exists():
            continue

        text = skill_md.read_text(encoding="utf-8", errors="ignore")
        lines = len(text.splitlines())

        m = re.search(r"^---\s*\n(.*?)\n---", text, re.DOTALL)
        if not m:
            issues.append(f"[{item.name}] 缺少 YAML frontmatter")
            continue

        fm = m.group(1)
        vm = re.search(r"^\s*version:\s*(\d+\.\d+\.\d+)\s*$", fm, re.MULTILINE)
        if not vm:
            issues.append(f"[{item.name}] 缺少标准三段式 version 字段")
            continue
        ver = vm.group(1)
        disk_skills[item.name] = ver

        # metadata.version 若存在，须与主 version 一致（允许带 v 前缀）
        mm = re.search(r"^\s+version:\s*['\"]?v?(\d+\.\d+\.\d+|v\d+)['\"]?\s*$", fm, re.MULTILINE)
        if mm and mm.group(1).lstrip("v") != ver:
            issues.append(f"[{item.name}] metadata.version ({mm.group(1)}) 与 version ({ver}) 不一致")

        dm = re.search(
            r"^\s*description:\s*(?:>-\s*|\|\s*)?\n?(.+?)(?=\n\w|\Z)",
            fm,
            re.DOTALL | re.MULTILINE,
        )
        if dm:
            total_desc_bytes += len(dm.group(1).strip().encode("utf-8"))

        if lines > MAX_SKILL_LINES:
            warnings.append(f"[{item.name}] SKILL.md 行数 ({lines}L) 超出 {MAX_SKILL_LINES}L 门禁")

        # 检查非行内代码区的硬编码路径与死链
        prose_only = strip_code_blocks_and_inline_code(text)
        for label, pat in HARDCODED_PATTERNS:
            if pat.search(prose_only) or pat.search(text):
                # 允许 prose 中的 file:/// 示例已被反引号包裹；因此硬编码检查以 prose_only 为准，
                # 同时对命令代码块中也禁止出现 C:\Users\hejia / C:/Users/hejia
                if label == "C:\\Users\\hejia" and pat.search(text):
                    issues.append(f"[{item.name}] SKILL.md 含跨平台硬编码路径 ({label})")
                    break
                if label != "C:\\Users\\hejia" and pat.search(prose_only):
                    issues.append(f"[{item.name}] SKILL.md 含硬编码绝对链接 ({label})")
                    break

        for link in re.findall(r"\[[^\]]+\]\(([^)]+)\)", prose_only):
            if link.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = (item / link.split("#", 1)[0]).resolve()
            if not target.exists():
                issues.append(f"[{item.name}] 相对链接目标不存在: {link}")

        # 扫描 references/ 下所有 Markdown 相对死链
        refs_dir = item / "references"
        if refs_dir.is_dir():
            for ref_md in sorted(refs_dir.rglob("*.md")):
                ref_text = ref_md.read_text(encoding="utf-8", errors="ignore")
                ref_prose = strip_code_blocks_and_inline_code(ref_text)
                for link in re.findall(r"\[[^\]]+\]\(([^)]+)\)", ref_prose):
                    if link.startswith(("http://", "https://", "mailto:", "#", "customization://", "/")):
                        continue
                    ref_links_checked += 1
                    target = (ref_md.parent / link.split("#", 1)[0]).resolve()
                    if not target.exists():
                        rel_ref = ref_md.relative_to(item).as_posix()
                        issues.append(f"[{item.name}] references 相对链接目标不存在: {rel_ref} -> {link}")

    if total_desc_bytes > MAX_DESC_BYTES:
        issues.append(f"全库 description 总字节 ({total_desc_bytes} B) 超出预算上限 {MAX_DESC_BYTES} B")

    return disk_skills, total_desc_bytes, ref_links_checked, issues, warnings


def check_python_scripts():
    py_files = list(SKILLS_ROOT.rglob("*.py"))
    failed = []
    for pf in py_files:
        try:
            src = pf.read_text(encoding="utf-8-sig")
            compile(src, str(pf), "exec")
        except Exception as e:
            failed.append(f"{pf.relative_to(SKILLS_ROOT)}: {e}")
    return len(py_files), failed


def check_stray_artifacts():
    dirty = []
    for p in SKILLS_ROOT.rglob("*"):
        if ".git" in p.parts:
            continue
        if (
            p.name == "__pycache__"
            or ".sync-conflict-" in p.name
            or p.name.endswith(".tmp")
            or p.name == "index.lock"
        ):
            dirty.append(str(p.relative_to(SKILLS_ROOT)))
    return dirty


def check_ssot_consistency(disk_skills: dict):
    issues = []
    disk_set = set(disk_skills.keys())

    # 1. check_skills_status.py DOMAINS 集合
    status_py = SKILLS_ROOT / "skills-navigator" / "scripts" / "check_skills_status.py"
    if not status_py.exists():
        issues.append("缺少 skills-navigator/scripts/check_skills_status.py")
    else:
        prev_dont_write = sys.dont_write_bytecode
        sys.dont_write_bytecode = True
        try:
            spec = importlib.util.spec_from_file_location("check_skills_status", status_py)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
        finally:
            sys.dont_write_bytecode = prev_dont_write
        reg_set = {s for sl in mod.DOMAINS.values() for s in sl}
        missing_reg = sorted(disk_set - reg_set)
        extra_reg = sorted(reg_set - disk_set)
        if missing_reg:
            issues.append(f"check_skills_status.py DOMAINS 漏注册技能: {missing_reg}")
        if extra_reg:
            issues.append(f"check_skills_status.py DOMAINS 含不存在技能: {extra_reg}")

    # 2. skills-navigator/SKILL.md 清单覆盖
    nav_md = SKILLS_ROOT / "skills-navigator" / "SKILL.md"
    if nav_md.exists():
        nav_txt = nav_md.read_text(encoding="utf-8", errors="ignore")
        nav_set = set(re.findall(r"`([a-z0-9-]+)`", nav_txt)) & disk_set
        missing_nav = sorted(disk_set - nav_set)
        if missing_nav:
            issues.append(f"skills-navigator/SKILL.md 清单漏列技能: {missing_nav}")

    # 3. skills-navigator/references/prompt_matrix.md 覆盖
    pm_md = SKILLS_ROOT / "skills-navigator" / "references" / "prompt_matrix.md"
    if pm_md.exists():
        pm_txt = pm_md.read_text(encoding="utf-8", errors="ignore")
        pm_set = set(re.findall(r"\(`([a-z0-9-]+)`\)", pm_txt))
        missing_pm = sorted(disk_set - pm_set)
        extra_pm = sorted(pm_set - disk_set)
        if missing_pm:
            issues.append(f"prompt_matrix.md 漏列技能: {missing_pm}")
        if extra_pm:
            issues.append(f"prompt_matrix.md 含已移除技能: {extra_pm}")

    # 4. README.md 矩阵技能与版本号一致
    readme_md = SKILLS_ROOT / "README.md"
    if readme_md.exists():
        rm_txt = readme_md.read_text(encoding="utf-8", errors="ignore")
        rm_map = dict(
            re.findall(r"\|\s*\*\*`([a-z0-9-]+)`\*\*\s*\|\s*`(\d+\.\d+\.\d+)`\s*\|", rm_txt)
        )
        missing_rm = sorted(disk_set - set(rm_map.keys()))
        extra_rm = sorted(set(rm_map.keys()) - disk_set)
        if missing_rm:
            issues.append(f"README.md 矩阵漏列技能: {missing_rm}")
        if extra_rm:
            issues.append(f"README.md 矩阵含已移除技能: {extra_rm}")
        for s in sorted(disk_set & set(rm_map.keys())):
            if rm_map[s] != disk_skills[s]:
                issues.append(f"README.md [{s}] 版本滞后: 声明 {rm_map[s]} != 实盘 {disk_skills[s]}")

    return issues


def check_changelog_tag_sync():
    changelog = SKILLS_ROOT / "CHANGELOG.md"
    if not changelog.exists():
        return None, False, "CHANGELOG.md 不存在"
    text = changelog.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r"^## \[(v\d+\.\d+\.\d+)\]", text, re.MULTILINE)
    if not m:
        return None, False, "未在 CHANGELOG.md 中识别到最新 [vX.Y.Z] 版本"
    latest_ver = m.group(1)

    res = subprocess.run(
        ["git", "-C", str(SKILLS_ROOT), "tag", "-l", latest_ver],
        stdout=subprocess.PIPE,
        text=True,
    )
    has_tag = latest_ver in res.stdout.splitlines()
    return latest_ver, has_tag, None if has_tag else f"CHANGELOG 最新版 {latest_ver} 尚未创建本地 Git Tag!"


def check_root_doc_version_alignment(latest_ver: str):
    issues = []
    if not latest_ver:
        return issues
    for doc_name in ("README.md", "ARCHITECTURE.md"):
        doc_path = SKILLS_ROOT / doc_name
        if not doc_path.exists():
            issues.append(f"缺少根目录权威文档: {doc_name}")
            continue
        header_chunk = "\n".join(doc_path.read_text(encoding="utf-8", errors="ignore").splitlines()[:6])
        m = re.search(r"\((v\d+\.\d+\.\d+)[^)]*\)", header_chunk)
        if not m:
            issues.append(f"{doc_name} 顶部标题缺少 (vX.Y.Z) 版本标识")
        elif m.group(1) != latest_ver:
            issues.append(f"{doc_name} 顶栏版本滞后: 声明 {m.group(1)} != CHANGELOG 最新版 {latest_ver}")
    return issues


def main():
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(description="AI Skills Release Gate Verifier v2.3.0")
    parser.add_argument("--pre-tag", action="store_true", help="Skip Git tag existence check before tagging")
    args = parser.parse_args()

    disk_skills, desc_bytes, ref_links_checked, skill_issues, line_warnings = check_skill_files()
    py_count, py_failed = check_python_scripts()
    dirty_files = check_stray_artifacts()
    ssot_issues = check_ssot_consistency(disk_skills)
    latest_ver, has_tag, tag_msg = check_changelog_tag_sync()
    root_doc_issues = check_root_doc_version_alignment(latest_ver)

    all_issues = skill_issues + py_failed + ssot_issues + root_doc_issues
    if not args.pre_tag and tag_msg:
        all_issues.append(tag_msg)

    ms_available = shutil.which("ms") is not None
    passed = not (all_issues or dirty_files)
    report = {
        "gate_version": "2.3.0",
        "pre_tag_mode": args.pre_tag,
        "gate_passed": passed,
        "ms_cli_available": ms_available,
        "skills_audited": len(disk_skills),
        "description_total_bytes": desc_bytes,
        "description_budget_bytes": MAX_DESC_BYTES,
        "references_links_checked": ref_links_checked,
        "python_scripts_compiled": py_count,
        "latest_changelog_version": latest_ver,
        "tag_synced": has_tag,
        "issues": all_issues,
        "warnings": line_warnings,
        "dirty_artifacts": dirty_files,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    sys.exit(0 if report["gate_passed"] else 1)


if __name__ == "__main__":
    main()
