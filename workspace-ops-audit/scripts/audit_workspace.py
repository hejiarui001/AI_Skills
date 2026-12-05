#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Workspace Ops & Asset Auditor (跨平台工作区全区只读审计工具)
版本: v1.0.0

功能：
1. 统计工作区顶层子目录文件数与体量；
2. 对活跃 .py / .pyw 脚本执行内存 compile() 静态语法核验（不生成 __pycache__）；
3. 扫描脏污残留 (__pycache__, *.tmp, *.log, *.sync-conflict-*, ~$*, index.lock)；
4. 识别体积脱水候选 (.venv, venv, dist, build, node_modules)；
5. 探测疑似向系统桌面生成快捷方式/文件的脚本命中。
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path

SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__"}
BLOAT_DIR_NAMES = {".venv", "venv", "dist", "build", "node_modules"}
DESKTOP_PATTERN = re.compile(r"(?:USERPROFILE|\\Desktop|~/桌面|Desktop[/\\])", re.IGNORECASE)


def dir_stats(root: Path):
    """统计指定目录总文件数与字节数（不跟随符号链接）。"""
    files, size = 0, 0
    for dp, _, fns in os.walk(root):
        for fn in fns:
            fp = Path(dp) / fn
            try:
                if not fp.is_symlink():
                    files += 1
                    size += fp.stat().st_size
            except OSError:
                pass
    return files, size


def audit_workspace(target: Path) -> dict:
    target = target.resolve()
    top_domains = []
    for item in sorted(target.iterdir()):
        if item.is_dir() and item.name != ".git":
            f_cnt, b_cnt = dir_stats(item)
            top_domains.append({
                "name": item.name,
                "files": f_cnt,
                "size_mb": round(b_cnt / (1024 * 1024), 2),
            })

    py_checked = 0
    py_errors = []
    dirty_artifacts = []
    bloat_candidates = []
    desktop_script_hits = []

    for dp, dns, fns in os.walk(target):
        dp_path = Path(dp)
        rel_parts = dp_path.relative_to(target).parts if dp_path != target else ()

        # 记录脏污目录与脱水候选目录
        for d in list(dns):
            full_d = dp_path / d
            if d == "__pycache__":
                dirty_artifacts.append(str(full_d.relative_to(target)))
            elif d in BLOAT_DIR_NAMES:
                fc, bc = dir_stats(full_d)
                bloat_candidates.append({
                    "path": str(full_d.relative_to(target)),
                    "files": fc,
                    "size_mb": round(bc / (1024 * 1024), 2),
                })

        # 剪枝跳过内部重型/控制目录
        dns[:] = [d for d in dns if d not in SKIP_DIRS]
        if any(p in SKIP_DIRS for p in rel_parts):
            continue

        for fn in fns:
            fp = dp_path / fn
            rel_str = str(fp.relative_to(target))
            if (
                fn.endswith((".tmp", ".log", ".bak"))
                or ".sync-conflict-" in fn
                or fn.startswith("~$")
                or fn == "index.lock"
            ):
                dirty_artifacts.append(rel_str)

            if fn.endswith((".py", ".pyw")):
                py_checked += 1
                try:
                    src = fp.read_text(encoding="utf-8-sig")
                    compile(src, str(fp), "exec")
                except Exception as exc:
                    py_errors.append(f"{rel_str}: {exc}")

            if fn.endswith((".bat", ".ps1", ".sh", ".py")) and "audit_workspace" not in fn:
                try:
                    txt = fp.read_text(encoding="utf-8", errors="ignore")
                    if DESKTOP_PATTERN.search(txt) and any(
                        kw in txt.lower() for kw in (".lnk", ".desktop", "createshortcut", "wscript.shell")
                    ):
                        desktop_script_hits.append(rel_str)
                except OSError:
                    pass

    return {
        "workspace": str(target),
        "top_domains": top_domains,
        "python_scripts_checked": py_checked,
        "python_compile_errors": py_errors,
        "dirty_artifacts_count": len(dirty_artifacts),
        "dirty_artifacts": dirty_artifacts[:50],
        "bloat_candidates": sorted(bloat_candidates, key=lambda x: x["size_mb"], reverse=True),
        "desktop_shortcut_script_hits": desktop_script_hits,
    }


def main():
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(description="Cross-platform Workspace Asset & Hygiene Auditor")
    parser.add_argument("--path", default=".", help="Target workspace root directory")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    target = Path(args.path)
    if not target.is_dir():
        print(json.dumps({"error": f"Directory not found: {target}"}, ensure_ascii=False))
        sys.exit(1)

    report = audit_workspace(target)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return

    print(f"# 工作区审计报告: {report['workspace']}")
    print(f"- 活跃 Python 编译静检: {report['python_scripts_checked']} 份 | 错误: {len(report['python_compile_errors'])}")
    print(f"- 脏污残留: {report['dirty_artifacts_count']} 项")
    print(f"- 体积脱水候选: {len(report['bloat_candidates'])} 处 | 疑似桌面快捷方式脚本: {len(report['desktop_shortcut_script_hits'])} 处\n")
    print("## 顶层域体量分布")
    for d in report["top_domains"]:
        print(f"  - {d['name']}: {d['files']} 文件 / {d['size_mb']} MB")
    if report["bloat_candidates"]:
        print("\n## 体积脱水候选 (需确认后清理)")
        for b in report["bloat_candidates"]:
            print(f"  - {b['path']}: {b['size_mb']} MB ({b['files']} 文件)")
    if report["python_compile_errors"]:
        print("\n## Python 编译失败")
        for err in report["python_compile_errors"]:
            print(f"  - {err}")
    if report["dirty_artifacts"]:
        print("\n## 脏污残留样本")
        for da in report["dirty_artifacts"][:15]:
            print(f"  - {da}")
    if report["desktop_shortcut_script_hits"]:
        print("\n## 疑似桌面快捷方式生成脚本")
        for hit in report["desktop_shortcut_script_hits"]:
            print(f"  - {hit}")


if __name__ == "__main__":
    main()
