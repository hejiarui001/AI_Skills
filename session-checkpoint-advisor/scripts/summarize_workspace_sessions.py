#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Workspace Sessions Batch Digest Extractor (0-Token 跨会话批量提炼引擎)
用于清理/删除当前工作区历史会话前，一键拉取同项目会话并提炼核心脉络与未落盘缺口。
"""

import json
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

BRAIN_DIR = Path.home() / ".gemini" / "antigravity" / "brain"
TAG_STRIP_RE = re.compile(
    r"<USER_REQUEST>|</USER_REQUEST>|<ADDITIONAL_METADATA>.*?</ADDITIONAL_METADATA>"
    r"|<USER_SETTINGS_CHANGE>.*?</USER_SETTINGS_CHANGE>",
    re.DOTALL,
)


def fetch_workspace_conversations():
    """通过本地 ConversationService 拉取当前项目下的所有会话。"""
    addr = os.environ.get("ANTIGRAVITY_LS_ADDRESS", "")
    token = os.environ.get("ANTIGRAVITY_CSRF_TOKEN", "")
    proj = os.environ.get("ANTIGRAVITY_PROJECT_ID", "")
    curr = os.environ.get("ANTIGRAVITY_CONVERSATION_ID", "")

    if not addr or not token:
        return [], curr, "未检测到 ANTIGRAVITY_LS_ADDRESS / ANTIGRAVITY_CSRF_TOKEN 环境变量"

    payload = {"pageSize": 100, "includeArchived": True}
    if proj:
        payload["projectId"] = proj

    req = urllib.request.Request(
        f"http://{addr}/product.v1.ConversationService/ListConversations",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Connect-Protocol-Version": "1",
            "x-antigravity-csrf-token": token,
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return data.get("conversations", []), curr, None
    except Exception as e:
        return [], curr, f"ConversationService 请求失败: {e}"


def extract_transcript_digest(cid: str) -> dict:
    """零 Token 解析指定会话的 transcript.jsonl，提取用户诉求与 AI 终态结论。"""
    tfile = BRAIN_DIR / cid / ".system_generated" / "logs" / "transcript.jsonl"
    if not tfile.exists():
        return {"exists": False, "user_msgs": [], "ai_msgs": []}

    user_msgs, ai_msgs = [], []
    for line in tfile.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            obj = json.loads(line)
        except Exception:
            continue
        t = obj.get("type", "")
        src = obj.get("source", "")
        c = obj.get("content") or ""
        if not isinstance(c, str):
            continue
        if t == "USER_INPUT" or src == "USER_EXPLICIT":
            txt = " ".join(TAG_STRIP_RE.sub("", c).split())
            if txt:
                user_msgs.append(txt[:180])
        elif src == "MODEL" and t == "PLANNER_RESPONSE" and c.strip():
            ai_msgs.append(" ".join(c.split())[:220])
    return {"exists": True, "user_msgs": user_msgs, "ai_msgs": ai_msgs}


def check_workspace_state(cwd: Path) -> dict:
    """检查当前工作区 Git 未提交变更与 TASK.md 状态。"""
    git_changes = []
    try:
        res = subprocess.run(
            ["git", "-C", str(cwd), "status", "--short"],
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            timeout=5,
        )
        if res.returncode == 0:
            git_changes = [ln for ln in res.stdout.splitlines() if ln.strip()]
    except Exception:
        pass

    task_md = cwd / "TASK.md"
    task_updated = None
    if task_md.exists():
        m = re.search(r"更新时间\*\*[:：]\s*(\d{4}-\d{2}-\d{2})", task_md.read_text(encoding="utf-8", errors="ignore"))
        if m:
            task_updated = m.group(1)

    return {"git_dirty_count": len(git_changes), "git_sample": git_changes[:15], "task_md_date": task_updated}


def main():
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    cwd = Path.cwd()
    convs, curr_id, err = fetch_workspace_conversations()
    ws = check_workspace_state(cwd)

    print(f"=== 工作区会话批量提炼报告 ({cwd}) ===")
    if err:
        print(f"[WARN] {err}")
    print(f"Git 未提交变更: {ws['git_dirty_count']} 项 | TASK.md 更新日期: {ws['task_md_date'] or '未检测到'}")
    if ws["git_sample"]:
        print("  变更样本:", ", ".join(ws["git_sample"][:8]))
    print("-" * 60)

    history = [c for c in convs if c.get("id") != curr_id]
    print(f"历史会话总数: {len(history)} (已排除当前会话)\n")

    for c in reversed(history):  # 按时间正序输出
        cid = c.get("id", "")
        title = c.get("annotations", {}).get("title") or c.get("state", {}).get("summary") or "(无标题)"
        upd = (c.get("state", {}).get("updateTime") or "")[:10]
        digest = extract_transcript_digest(cid)
        u_cnt = len(digest["user_msgs"])
        print(f"[{upd}] {cid[:8]} | {title} (用户轮次: {u_cnt})")
        if digest["user_msgs"]:
            print(f"  首问: {digest['user_msgs'][0]}")
            if u_cnt > 1:
                print(f"  末问: {digest['user_msgs'][-1]}")
        if digest["ai_msgs"]:
            print(f"  终态: {digest['ai_msgs'][-1]}")
        print()


if __name__ == "__main__":
    main()
