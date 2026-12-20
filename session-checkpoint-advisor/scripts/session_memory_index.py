#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zero-Daemon Cross-Session Memory Index (SQLite FTS5 + CJK-Safe Progressive Disclosure)
Distilled from thedotmack/claude-mem's progressive disclosure architecture (search -> timeline -> get),
adapted for 16GB dual-OS hosts with zero background daemons and strict privacy redaction.
"""

import argparse
import hashlib
import json
import os
import re
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

EXCLUDED_PATH_PARTS = (
    "比赛发票",
    "报销",
    "发票汇总",
    "全物料凭证总汇",
    "Raw_Sessions",
    "tempmediaStorage",
    "scratch",
    ".venv",
    "venv",
    "__pycache__",
    "node_modules",
    "browser_sandbox",
)

REDACT_PATTERNS = [
    (
        re.compile(
            r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----.*?-----END [A-Z0-9 ]*PRIVATE KEY-----",
            re.DOTALL,
        ),
        "[REDACTED_PRIVATE_KEY]",
    ),
    (re.compile(r"\b(AIza[0-9A-Za-z\-_]{30,})\b"), "[REDACTED_GOOGLE_API_KEY]"),
    (
        re.compile(r"\b(gh[pousr]_[0-9A-Za-z]{25,}|github_pat_[0-9A-Za-z_]{30,})\b"),
        "[REDACTED_GITHUB_TOKEN]",
    ),
    (re.compile(r"\b(sk-[0-9A-Za-z\-_]{24,})\b"), "[REDACTED_API_KEY]"),
    (
        re.compile(r"(x-antigravity-csrf-token:\s*)([0-9A-Za-z\-_]{12,})", re.IGNORECASE),
        r"\1[REDACTED_CSRF]",
    ),
    (
        re.compile(
            r"\b((?:vless|vmess|trojan|hy2|hysteria2|tuic|anytls)://)[^\s`'\"<>]+",
            re.IGNORECASE,
        ),
        r"\1[REDACTED_PROXY_URI]",
    ),
    (
        re.compile(
            r"(?<!\d)([1-6]\d{5}(?:19|20)\d{2}(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01]))\d{3}[\dXx](?!\d)"
        ),
        r"\1****",
    ),
    (re.compile(r"(?<!\d)(62\d{4})\d{6,9}(\d{4})(?!\d)"), r"\1********\2"),
]

DOMAIN_RULES = [
    ("network", re.compile(r"(routeros|mikrotik|vps|sing-box|mihomo|clash|easytier|tailscale|wireguard|adguard|suricata|moonlight|sunshine|proxy|送中|ipv6|warp|dns)", re.IGNORECASE)),
    ("embedded", re.compile(r"(stm32|cortex|pyocd|easyeda|pcb|schematic|buck|mp9928|mp2672|can总线|uart|spi|dma|pwm|st7789|vofa|固件|烧录|原理图|立创|bom)", re.IGNORECASE)),
    ("finance", re.compile(r"(发票|报销|对账|总账|税号|数电票|红章|bake\(|openpyxl|excel|luhn)", re.IGNORECASE)),
    ("governance", re.compile(r"(skill|superpowers|claude-mem|artex|rea|sculta|minimind|orca|t3code|verify_release_gate|distill|蒸馏|门禁|会话|回退|归档|checkpoint|gemini\.md|cross_system)", re.IGNORECASE)),
    ("pc_ops", re.compile(r"(内存|webview2|chrome|bitwarden|eventid|225|弹出|syncthing|双系统|safeshutdown|powershell|ubuntu|linux)", re.IGNORECASE)),
    ("academic", re.compile(r"(论文|zotero|课程|实验报告|信号与系统|光电|机器学习|notebook|jupyter|bigquery|gcp|airflow|dbt)", re.IGNORECASE)),
]

DATE_RE = re.compile(r"(20\d{2}[-_.]?(?:0[1-9]|1[0-2])[-_.]?(?:0[1-9]|[12]\d|3[01]))")
HEADING_RE = re.compile(r"^#\s+(.+)$", re.MULTILINE)


def get_default_db_path() -> Path:
    env_db = os.environ.get("SESSION_MEMORY_DB", "").strip()
    if env_db:
        return Path(env_db).expanduser()
    return Path.home() / ".gemini" / "cache" / "session_memory" / "memory_fts.db"


def detect_workspace_root(explicit: str | None) -> Path:
    if explicit:
        return Path(explicit).expanduser().resolve()
    cwd = Path.cwd().resolve()
    if (cwd / "Daily_Communication" / "会话记录" / "Markdown_Transcripts").exists():
        return cwd
    if sys.platform == "win32":
        cand = Path("E:/AI_Workspace")
    else:
        cand = Path.home() / "AI_Workspace"
    return cand


def detect_cross_system_file() -> Path | None:
    if sys.platform == "win32":
        candidates = [Path("G:/Data/System_Conversation/CROSS_SYSTEM_COMMUNICATION.md")]
    else:
        candidates = [Path("/media/secret/ZX1 512G/Data/System_Conversation/CROSS_SYSTEM_COMMUNICATION.md")]
    for p in candidates:
        if p.exists():
            return p
    return None


def is_excluded_path(path: Path) -> bool:
    norm = str(path).replace("\\", "/")
    norm_lower = norm.lower()
    if "internet/messages" in norm_lower:
        return True
    parts = set(norm.split("/"))
    for token in EXCLUDED_PATH_PARTS:
        if token in parts or token in path.name:
            return True
    return False


def redact_text(text: str) -> str:
    out = text
    for pat, repl in REDACT_PATTERNS:
        out = pat.sub(repl, out)
    return out


def infer_domain(title: str, text: str) -> str:
    sample = f"{title}\n{text[:3000]}"
    for tag, pat in DOMAIN_RULES:
        if pat.search(sample):
            return tag
    return "general"


def infer_date(path: Path, text: str) -> str:
    m = DATE_RE.search(path.name)
    if not m:
        m = DATE_RE.search(text[:800])
    if m:
        raw = m.group(1).replace("_", "-").replace(".", "-")
        if len(raw) == 8 and "-" not in raw:
            return f"{raw[:4]}-{raw[4:6]}-{raw[6:8]}"
        if len(raw) == 10:
            return raw
    try:
        return datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m-%d")
    except OSError:
        return datetime.now().strftime("%Y-%m-%d")


def infer_title(path: Path, text: str) -> str:
    m = HEADING_RE.search(text[:1200])
    if m:
        return re.sub(r"\s+", " ", m.group(1)).strip()[:140]
    return path.stem[:140]


def make_summary(text: str, max_chars: int = 260) -> str:
    cleaned = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)
    cleaned = re.sub(r"^#+\s*", "", cleaned, flags=re.MULTILINE)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned[:max_chars]


def estimate_tokens(text: str) -> int:
    # Rough blended CJK + Latin token estimate (~1.8 chars/token for mixed Chinese/code logs)
    return max(1, int(len(text) / 1.8))


def init_db(db_path: Path, rebuild: bool = False) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    if rebuild and db_path.exists():
        db_path.unlink()
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS docs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            doc_key TEXT UNIQUE NOT NULL,
            source_type TEXT NOT NULL,
            source_path TEXT NOT NULL,
            title TEXT NOT NULL,
            doc_date TEXT NOT NULL,
            domain_tag TEXT NOT NULL,
            sha256 TEXT NOT NULL,
            char_count INTEGER NOT NULL,
            est_tokens INTEGER NOT NULL,
            summary TEXT NOT NULL,
            body TEXT NOT NULL,
            indexed_at TEXT NOT NULL
        );

        CREATE VIRTUAL TABLE IF NOT EXISTS docs_fts USING fts5(
            title,
            domain_tag,
            summary,
            body,
            content='docs',
            content_rowid='id',
            tokenize='unicode61'
        );

        CREATE TRIGGER IF NOT EXISTS docs_ai AFTER INSERT ON docs BEGIN
            INSERT INTO docs_fts(rowid, title, domain_tag, summary, body)
            VALUES (new.id, new.title, new.domain_tag, new.summary, new.body);
        END;

        CREATE TRIGGER IF NOT EXISTS docs_ad AFTER DELETE ON docs BEGIN
            INSERT INTO docs_fts(docs_fts, rowid, title, domain_tag, summary, body)
            VALUES ('delete', old.id, old.title, old.domain_tag, old.summary, old.body);
        END;

        CREATE TRIGGER IF NOT EXISTS docs_au AFTER UPDATE ON docs BEGIN
            INSERT INTO docs_fts(docs_fts, rowid, title, domain_tag, summary, body)
            VALUES ('delete', old.id, old.title, old.domain_tag, old.summary, old.body);
            INSERT INTO docs_fts(rowid, title, domain_tag, summary, body)
            VALUES (new.id, new.title, new.domain_tag, new.summary, new.body);
        END;
        """
    )
    conn.commit()
    return conn


def collect_sources(
    workspace: Path,
    extra_dirs: list[str],
    include_live_brain: bool,
) -> list[tuple[str, Path]]:
    items: list[tuple[str, Path]] = []
    transcripts_dir = workspace / "Daily_Communication" / "会话记录" / "Markdown_Transcripts"
    if transcripts_dir.exists():
        for p in sorted(transcripts_dir.glob("*.md")):
            items.append(("transcript", p))

    docs_dir = workspace / "docs"
    if docs_dir.exists():
        for p in sorted(docs_dir.glob("*_SPEC.md")):
            items.append(("spec", p))

    cross_file = detect_cross_system_file()
    if cross_file:
        items.append(("cross_system", cross_file))

    for d in extra_dirs:
        ed = Path(d).expanduser()
        if not ed.exists():
            continue
        for p in sorted(ed.rglob("*.md")):
            items.append(("archive", p))

    if include_live_brain:
        brain_dir = Path.home() / ".gemini" / "antigravity" / "brain"
        if brain_dir.exists():
            for p in sorted(brain_dir.rglob("*.md")):
                items.append(("live_brain", p))

    return items


def cmd_build(args: argparse.Namespace) -> int:
    db_path = get_default_db_path() if not args.db else Path(args.db).expanduser()
    workspace = detect_workspace_root(args.workspace)
    conn = init_db(db_path, rebuild=args.rebuild)

    sources = collect_sources(workspace, args.extra_dir or [], args.include_live_brain)
    indexed = 0
    skipped_unchanged = 0
    skipped_sensitive = 0
    seen_keys: set[str] = set()
    now_iso = datetime.now().isoformat(timespec="seconds")

    for src_type, path in sources:
        if is_excluded_path(path):
            skipped_sensitive += 1
            continue
        try:
            raw = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        if not raw.strip():
            continue

        redacted = redact_text(raw)
        sha = hashlib.sha256(redacted.encode("utf-8")).hexdigest()
        doc_key = f"{src_type}::{path.resolve()}"
        if doc_key in seen_keys:
            continue
        seen_keys.add(doc_key)

        row = conn.execute("SELECT id, sha256 FROM docs WHERE doc_key = ?", (doc_key,)).fetchone()
        if row and row["sha256"] == sha:
            skipped_unchanged += 1
            continue

        title = redact_text(infer_title(path, redacted))
        doc_date = infer_date(path, redacted)
        domain_tag = infer_domain(title, redacted)
        summary = make_summary(redacted)
        char_count = len(redacted)
        est_tokens = estimate_tokens(redacted)

        if row:
            conn.execute(
                """
                UPDATE docs
                SET source_path=?, title=?, doc_date=?, domain_tag=?, sha256=?,
                    char_count=?, est_tokens=?, summary=?, body=?, indexed_at=?
                WHERE id=?
                """,
                (
                    str(path),
                    title,
                    doc_date,
                    domain_tag,
                    sha,
                    char_count,
                    est_tokens,
                    summary,
                    redacted,
                    now_iso,
                    row["id"],
                ),
            )
        else:
            conn.execute(
                """
                INSERT INTO docs (
                    doc_key, source_type, source_path, title, doc_date, domain_tag,
                    sha256, char_count, est_tokens, summary, body, indexed_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    doc_key,
                    src_type,
                    str(path),
                    title,
                    doc_date,
                    domain_tag,
                    sha,
                    char_count,
                    est_tokens,
                    summary,
                    redacted,
                    now_iso,
                ),
            )
        indexed += 1

    conn.commit()
    total_docs = conn.execute("SELECT COUNT(*) FROM docs").fetchone()[0]
    conn.close()

    size_kb = round(db_path.stat().st_size / 1024, 1) if db_path.exists() else 0.0
    result = {
        "status": "ok",
        "workspace": str(workspace),
        "db_path": str(db_path),
        "db_size_kb": size_kb,
        "indexed": indexed,
        "skipped_unchanged": skipped_unchanged,
        "skipped_sensitive": skipped_sensitive,
        "total_docs": total_docs,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


def make_snippet(body: str, terms: list[str], radius: int = 80) -> str:
    flat = re.sub(r"\s+", " ", body).strip()
    if not terms:
        return flat[: radius * 2]
    low = flat.lower()
    pos = -1
    for t in terms:
        idx = low.find(t.lower())
        if idx != -1:
            pos = idx
            break
    if pos == -1:
        return flat[: radius * 2]
    start = max(0, pos - radius)
    end = min(len(flat), pos + radius + len(terms[0]))
    prefix = "..." if start > 0 else ""
    suffix = "..." if end < len(flat) else ""
    return f"{prefix}{flat[start:end]}{suffix}"


def _build_fts_query(terms: list[str]) -> str:
    safe = []
    for t in terms:
        tok = re.sub(r'["\'()*^:+~]', " ", t).strip()
        if tok:
            safe.append(f'"{tok}"')
    return " AND ".join(safe)


def has_cjk(text: str) -> bool:
    return bool(re.search(r"[\u4e00-\u9fff]", text))


def cmd_search(args: argparse.Namespace) -> int:
    db_path = get_default_db_path() if not args.db else Path(args.db).expanduser()
    if not db_path.exists():
        print(json.dumps({"error": f"Index DB not found: {db_path}. Run 'build' first."}, ensure_ascii=False))
        return 1

    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    query = args.query.strip()
    terms = [t for t in re.split(r"\s+", query) if t]
    limit = max(1, min(args.limit, 50))

    rows_by_id: dict[int, sqlite3.Row] = {}
    ordered_ids: list[int] = []

    # 1. Try FTS5 match first for fast Latin/code-token ranking
    fts_q = _build_fts_query(terms)
    if fts_q and not has_cjk(query):
        sql = """
            SELECT d.id, d.doc_date, d.domain_tag, d.source_type, d.title, d.est_tokens, d.body
            FROM docs_fts f
            JOIN docs d ON d.id = f.rowid
            WHERE docs_fts MATCH ?
        """
        params: list = [fts_q]
        if args.domain:
            sql += " AND d.domain_tag = ?"
            params.append(args.domain)
        sql += " ORDER BY bm25(docs_fts), d.doc_date DESC LIMIT ?"
        params.append(limit)
        try:
            for r in conn.execute(sql, params).fetchall():
                rows_by_id[r["id"]] = r
                ordered_ids.append(r["id"])
        except sqlite3.OperationalError:
            pass

    # 2. CJK-safe parameterized LIKE fallback/supplement (AND across whitespace terms)
    if len(ordered_ids) < limit and terms:
        clauses = []
        params = []
        for t in terms:
            like = f"%{t}%"
            clauses.append("(title LIKE ? OR domain_tag LIKE ? OR summary LIKE ? OR body LIKE ?)")
            params.extend([like, like, like, like])
        if args.domain:
            clauses.append("domain_tag = ?")
            params.append(args.domain)
        sql = (
            "SELECT id, doc_date, domain_tag, source_type, title, est_tokens, body FROM docs WHERE "
            + " AND ".join(clauses)
            + " ORDER BY doc_date DESC, id DESC LIMIT ?"
        )
        params.append(limit * 2)
        for r in conn.execute(sql, params).fetchall():
            if r["id"] not in rows_by_id:
                rows_by_id[r["id"]] = r
                ordered_ids.append(r["id"])
            if len(ordered_ids) >= limit:
                break

    conn.close()

    hits = []
    for doc_id in ordered_ids[:limit]:
        r = rows_by_id[doc_id]
        hits.append(
            {
                "id": r["id"],
                "doc_date": r["doc_date"],
                "domain_tag": r["domain_tag"],
                "source_type": r["source_type"],
                "title": r["title"],
                "est_tokens": r["est_tokens"],
                "snippet": make_snippet(r["body"], terms),
            }
        )

    if args.json:
        print(json.dumps({"query": query, "count": len(hits), "hits": hits}, ensure_ascii=False, indent=2))
    else:
        print(f"[Search] query={query!r} | hits={len(hits)}")
        for h in hits:
            print(f"  #{h['id']} [{h['doc_date']}] ({h['domain_tag']}|{h['source_type']}|~{h['est_tokens']}tok) {h['title']}")
            print(f"      {h['snippet']}")
    return 0


def cmd_timeline(args: argparse.Namespace) -> int:
    db_path = get_default_db_path() if not args.db else Path(args.db).expanduser()
    if not db_path.exists():
        print(json.dumps({"error": f"Index DB not found: {db_path}"}, ensure_ascii=False))
        return 1

    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    target = conn.execute("SELECT id, doc_date FROM docs WHERE id = ?", (args.doc_id,)).fetchone()
    if not target:
        conn.close()
        print(json.dumps({"error": f"doc_id {args.doc_id} not found"}, ensure_ascii=False))
        return 1

    all_rows = conn.execute(
        "SELECT id, doc_date, domain_tag, source_type, title, est_tokens FROM docs ORDER BY doc_date ASC, id ASC"
    ).fetchall()
    conn.close()

    pos = next((i for i, r in enumerate(all_rows) if r["id"] == args.doc_id), 0)
    win = max(1, min(args.window, 20))
    start = max(0, pos - win)
    end = min(len(all_rows), pos + win + 1)
    entries = []
    for r in all_rows[start:end]:
        entries.append(
            {
                "id": r["id"],
                "is_anchor": r["id"] == args.doc_id,
                "doc_date": r["doc_date"],
                "domain_tag": r["domain_tag"],
                "source_type": r["source_type"],
                "title": r["title"],
                "est_tokens": r["est_tokens"],
            }
        )

    if args.json:
        print(json.dumps({"anchor_id": args.doc_id, "timeline": entries}, ensure_ascii=False, indent=2))
    else:
        print(f"[Timeline] anchor=#{args.doc_id} | window=±{win}")
        for e in entries:
            mark = ">>>" if e["is_anchor"] else "   "
            print(f"  {mark} #{e['id']} [{e['doc_date']}] ({e['domain_tag']}|~{e['est_tokens']}tok) {e['title']}")
    return 0


def cmd_get(args: argparse.Namespace) -> int:
    db_path = get_default_db_path() if not args.db else Path(args.db).expanduser()
    if not db_path.exists():
        print(json.dumps({"error": f"Index DB not found: {db_path}"}, ensure_ascii=False))
        return 1

    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    r = conn.execute(
        "SELECT id, doc_date, domain_tag, source_type, source_path, title, char_count, est_tokens, body FROM docs WHERE id = ?",
        (args.doc_id,),
    ).fetchone()
    conn.close()
    if not r:
        print(json.dumps({"error": f"doc_id {args.doc_id} not found"}, ensure_ascii=False))
        return 1

    offset = max(0, args.offset)
    max_chars = max(100, args.max_chars)
    chunk = r["body"][offset : offset + max_chars]
    payload = {
        "id": r["id"],
        "doc_date": r["doc_date"],
        "domain_tag": r["domain_tag"],
        "source_type": r["source_type"],
        "source_path": r["source_path"],
        "title": r["title"],
        "char_count": r["char_count"],
        "est_tokens": r["est_tokens"],
        "offset": offset,
        "returned_chars": len(chunk),
        "truncated": (offset + len(chunk)) < r["char_count"],
        "content": chunk,
    }
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(f"[Doc #{r['id']}] {r['title']} ({r['doc_date']} | {r['domain_tag']} | {r['char_count']} chars | ~{r['est_tokens']} tok)")
        print(f"Source: {r['source_path']}")
        print("-" * 60)
        print(chunk)
        if payload["truncated"]:
            print(f"\n... [truncated at offset {offset + len(chunk)} / {r['char_count']}]")
    return 0


def cmd_export_digest(args: argparse.Namespace) -> int:
    db_path = get_default_db_path() if not args.db else Path(args.db).expanduser()
    if not db_path.exists():
        print(json.dumps({"error": f"Index DB not found: {db_path}"}, ensure_ascii=False))
        return 1

    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    total = conn.execute("SELECT COUNT(*) FROM docs").fetchone()[0]
    counts = conn.execute(
        "SELECT domain_tag, COUNT(*) AS cnt FROM docs GROUP BY domain_tag ORDER BY cnt DESC"
    ).fetchall()
    rows = conn.execute(
        """
        SELECT id, doc_date, domain_tag, source_type, title, est_tokens, summary
        FROM docs
        ORDER BY doc_date DESC, id DESC
        LIMIT ?
        """,
        (max(1, args.limit),),
    ).fetchall()
    conn.close()

    grouped: dict[str, list[sqlite3.Row]] = {}
    for r in rows:
        grouped.setdefault(r["domain_tag"], []).append(r)

    lines = [
        "# Workspace Cross-Session Memory Digest Snapshot",
        "",
        f"- **Generated At**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"- **Index DB**: `{db_path}`",
        f"- **Total Indexed Docs**: {total} (digest displays latest {len(rows)})",
        "- **Privacy**: Redacted (API keys, private keys, CSRF tokens, proxy URIs, ID/bank digits masked; invoice & private network message dirs excluded).",
        "",
        "## Domain Distribution",
        "",
        "| Domain | Docs |",
        "| :--- | ---: |",
    ]
    for c in counts:
        lines.append(f"| `{c['domain_tag']}` | {c['cnt']} |")
    lines.append("")

    for dom in sorted(grouped.keys()):
        lines.append(f"## Domain: `{dom}` ({len(grouped[dom])} items)")
        lines.append("")
        for r in grouped[dom]:
            lines.append(f"- **#{r['id']}** `[{r['doc_date']}]` ({r['source_type']}, ~{r['est_tokens']} tok) **{r['title']}**")
            lines.append(f"  > {r['summary']}")
        lines.append("")

    out_path = Path(args.out).expanduser()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"status": "ok", "out": str(out_path), "exported_items": len(rows), "total_docs": total}, ensure_ascii=False, indent=2))
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Zero-daemon SQLite FTS5 cross-session memory index")
    p.add_argument("--db", default=None, help="Override SQLite DB path (default ~/.gemini/cache/session_memory/memory_fts.db)")
    sub = p.add_subparsers(dest="cmd", required=True)

    pb = sub.add_parser("build", help="Incrementally build or update memory index")
    pb.add_argument("--workspace", default=None, help="Workspace root containing Daily_Communication/会话记录/Markdown_Transcripts")
    pb.add_argument("--extra-dir", action="append", default=[], help="Additional markdown archive directory to index (repeatable)")
    pb.add_argument("--include-live-brain", action="store_true", help="Also index local Antigravity brain markdown files (excluding scratch/sandbox)")
    pb.add_argument("--rebuild", action="store_true", help="Drop and rebuild DB from scratch")
    pb.set_defaults(func=cmd_build)

    ps = sub.add_parser("search", help="Tier-1 compact index search (FTS5 + CJK-safe LIKE)")
    ps.add_argument("query", help="Search keywords (English identifiers or Chinese terms)")
    ps.add_argument("--limit", type=int, default=10, help="Max results (default 10)")
    ps.add_argument("--domain", default=None, help="Filter by domain_tag")
    ps.add_argument("--json", action="store_true", help="JSON output")
    ps.set_defaults(func=cmd_search)

    pt = sub.add_parser("timeline", help="Tier-2 chronological neighbor docs around anchor doc_id")
    pt.add_argument("doc_id", type=int, help="Anchor document ID")
    pt.add_argument("--window", type=int, default=3, help="Neighbor count before/after anchor")
    pt.add_argument("--json", action="store_true", help="JSON output")
    pt.set_defaults(func=cmd_timeline)

    pg = sub.add_parser("get", help="Tier-3 redacted content fetch for doc_id")
    pg.add_argument("doc_id", type=int, help="Document ID")
    pg.add_argument("--max-chars", type=int, default=3000, help="Max characters to return")
    pg.add_argument("--offset", type=int, default=0, help="Character offset")
    pg.add_argument("--json", action="store_true", help="JSON output")
    pg.set_defaults(func=cmd_get)

    pe = sub.add_parser("export-digest", help="Export Markdown digest snapshot for repeated distillation")
    pe.add_argument("--out", required=True, help="Output Markdown file path")
    pe.add_argument("--limit", type=int, default=50, help="Latest N items to include")
    pe.set_defaults(func=cmd_export_digest)
    return p


def main() -> int:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
