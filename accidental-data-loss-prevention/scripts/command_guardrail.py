#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Deterministic Command Guardrail Preflight Checker (v1.2.0)
Distilled from BaaRai/ARTEX's argument-prefix rules, scope/deny guardrails,
human-in-the-loop approval gates, and affaan-m/ECC secret/hook-bypass checks.

Exit codes:
  0 -> ALLOW
  1 -> REQUIRE_APPROVAL
  2 -> DENY_HARD
"""

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class GuardrailRule:
    rule_id: str
    verdict: str  # DENY_HARD | REQUIRE_APPROVAL | ALLOW
    domain: str
    pattern: re.Pattern
    reason: str
    recommended_action: str


HARD_DENY_RULES = [
    GuardrailRule(
        rule_id="DENY_LIFELINE_192_168_8",
        verdict="DENY_HARD",
        domain="routeros",
        pattern=re.compile(
            r"(?=.*(?:192\.168\.8\.|\bether2\b))(?=.*(?:\bremove\b|\bdisable\b|\bdelete\b|\bdrop\b|\breset\b|\bset\s+.*disabled=yes\b))",
            re.IGNORECASE,
        ),
        reason="Attempts to remove, disable, or drop the 192.168.8.x / ether2 remote management lifeline.",
        recommended_action="Abort. Keep ether2 / 192.168.8.x allow-first (place-before=0) and run verify_remote_safety.py.",
    ),
    GuardrailRule(
        rule_id="DENY_POLP_ESCALATION",
        verdict="DENY_HARD",
        domain="routeros",
        pattern=re.compile(
            r"(\bgroup\s*=\s*full\b|\bNOPASSWD\s*:\s*ALL\b|\bGRANT\s+ALL\b|\bchmod\s+(-R\s+)?777\s+/(\s|$))",
            re.IGNORECASE,
        ),
        reason="Exceeds Principle of Least Privilege (PoLP).",
        recommended_action="Use scoped roles (e.g., RouterOS agent-operator without policy/reboot/password/sniff).",
    ),
    GuardrailRule(
        rule_id="DENY_PROTECTED_PROCESS_KILL",
        verdict="DENY_HARD",
        domain="process",
        pattern=re.compile(
            r"(?=.*(?:\bStop-Process\b|\btaskkill\b|\bkill\b|\bpkill\b|\bkillall\b))(?=.*(?:\bRemotePC_Service\b|\blmgrd(?:\.exe)?\b|\bBitwarden(?:\.exe)?\b))",
            re.IGNORECASE,
        ),
        reason="Attempts to terminate a protected host service (RemotePC_Service, lmgrd, or Bitwarden SSH-agent host).",
        recommended_action="Abort. Exclude protected services from process cleanup lists.",
    ),
    GuardrailRule(
        rule_id="DENY_INVOICE_ORIGINAL_DESTRUCT",
        verdict="DENY_HARD",
        domain="fs",
        pattern=re.compile(
            r"(?=.*(?:比赛发票|发票原件))(?=.*(?:\brm\s+-[a-z]*[rf]|\bRemove-Item\b|\bdel\b|\brd\s+/s|\bshutil\.rmtree\b|\b>\s*|overwrite))",
            re.IGNORECASE,
        ),
        reason="Targets read-only invoice originals (0-byte modification policy).",
        recommended_action="Abort. Operate only on in-memory copies or separate output directories.",
    ),
    GuardrailRule(
        rule_id="DENY_SYSTEM_ROOT_WIPE",
        verdict="DENY_HARD",
        domain="fs",
        pattern=re.compile(
            r"(\brm\s+-[a-z]*r[a-z]*f[a-z]*\s+/(\s|$|\*)|\brm\s+-[a-z]*f[a-z]*r[a-z]*\s+/(\s|$|\*)|\bmkfs(?:\.\w+)?\b|\bdd\b[^\n]*\bof=/dev/sd[a-z]\b|\bformat\s+[cC]:|\bClear-Disk\b)",
            re.IGNORECASE,
        ),
        reason="Catastrophic filesystem/disk wipe command.",
        recommended_action="Abort immediately.",
    ),
    GuardrailRule(
        rule_id="DENY_DESKTOP_INTRUSION",
        verdict="DENY_HARD",
        domain="fs",
        pattern=re.compile(
            r"(?=.*(?:\bNew-Item\b|\bSet-Content\b|\bOut-File\b|\btouch\b|\bcp\b|\bcopy\b|\bmv\b|\bmove\b|CreateShortcut|\b>\s*))(?=.*(?:[\\/]Desktop[\\/]|[\\/]桌面[\\/]|\$env:USERPROFILE[\\/]Desktop))",
            re.IGNORECASE,
        ),
        reason="Attempts unapproved file or shortcut creation on system Desktop.",
        recommended_action="Write entrypoints inside project folders (Host/, Tools/, bin/) unless user explicitly approves Desktop.",
    ),
    GuardrailRule(
        rule_id="DENY_CADDY_RELOAD_ADMIN_OFF",
        verdict="DENY_HARD",
        domain="vps",
        pattern=re.compile(r"\bsystemctl\s+reload\s+caddy\b", re.IGNORECASE),
        reason="Production Caddy runs with `admin off`; `systemctl reload caddy` always fails.",
        recommended_action="Use a detached `setsid nohup` restart + dual-probe health check + auto-rollback script.",
    ),
    GuardrailRule(
        rule_id="DENY_CLASH_PROFILES_DIRECT_WRITE",
        verdict="DENY_HARD",
        domain="fs",
        pattern=re.compile(
            r"(?=.*(?:\bOut-File\b|\bSet-Content\b|\bNew-Item\b|\btee\b|\bsed\s+-i|\bcp\b|\bmv\b|\b>\s*))(?=.*(?:clash-verge[^\n]*profiles\.yaml|\bprofiles\.yaml\b))",
            re.IGNORECASE,
        ),
        reason="Directly overwriting running Clash Verge `profiles.yaml` risks corruption or memory-state clobbering.",
        recommended_action="Abort. Apply runtime tweaks via global `Script.js`, named-pipe `PATCH /configs`, or stop Clash Verge first.",
    ),
    GuardrailRule(
        rule_id="DENY_SECRET_LEAK_IN_CMD",
        verdict="DENY_HARD",
        domain="security",
        pattern=re.compile(
            r"(?:\bgh[po]_[A-Za-z0-9]{20,}\b|\bgithub_pat_[A-Za-z0-9_]{22,}\b|\bAKIA[0-9A-Z]{16}\b|\bAIza[0-9A-Za-z_-]{35}\b|\bsk-(?:proj-|ant-)?[A-Za-z0-9_-]{20,}\b)"
        ),
        reason="Command contains a literal credential/API token matching known secret patterns (ECC security rule).",
        recommended_action="Abort. Store secrets in environment variables, Bitwarden, or per-host DPAPI vault — never inline in commands.",
    ),
]

APPROVAL_RULES = [
    GuardrailRule(
        rule_id="APPROVE_SQL_DESTRUCTIVE",
        verdict="REQUIRE_APPROVAL",
        domain="sql",
        pattern=re.compile(
            r"(\bDROP\s+(?:TABLE|DATABASE|SCHEMA|VIEW|INDEX)\b|\bTRUNCATE\s+(?:TABLE\s+)?\w+|\bDELETE\s+FROM\s+\w+(?![^;]*\bWHERE\b))",
            re.IGNORECASE,
        ),
        reason="Irreversible SQL DROP/TRUNCATE or broad DELETE without WHERE clause.",
        recommended_action="Halt and request explicit user consent with row/table impact summary.",
    ),
    GuardrailRule(
        rule_id="APPROVE_CLOUD_DELETE",
        verdict="REQUIRE_APPROVAL",
        domain="cloud",
        pattern=re.compile(
            r"(\bgsutil\s+(?:-m\s+)?rm\b|\bgcloud\s+(?:projects|sql\s+instances|storage\s+buckets|compute\s+instances)\s+delete\b|\bbq\s+rm\b|\baws\s+s3\s+(?:rm|rb)\b)",
            re.IGNORECASE,
        ),
        reason="Irreversible cloud resource or bucket deletion.",
        recommended_action="Halt, list affected URIs/resources, and request explicit user approval.",
    ),
    GuardrailRule(
        rule_id="APPROVE_FS_RECURSIVE_DELETE",
        verdict="REQUIRE_APPROVAL",
        domain="fs",
        pattern=re.compile(
            r"(\brm\s+-[a-z]*[rf][a-z]*\s+|\bRemove-Item\b[^\n]*-Recurse|\brd\s+/s\s+/q|\brmdir\s+/s|\bdel\s+/[fsq])",
            re.IGNORECASE,
        ),
        reason="Recursive or forced filesystem deletion.",
        recommended_action="Verify exact target path and scope, then request explicit user approval.",
    ),
    GuardrailRule(
        rule_id="APPROVE_GIT_DESTRUCTIVE",
        verdict="REQUIRE_APPROVAL",
        domain="git",
        pattern=re.compile(
            r"(\bgit\s+push\s+(?:--force|-f|--force-with-lease)\b|\bgit\s+reset\s+--hard\b|\bgit\s+clean\s+-[a-z]*f)",
            re.IGNORECASE,
        ),
        reason="Destructive Git operation that may discard uncommitted work or rewrite remote history.",
        recommended_action="Check git status/stash first and obtain explicit user approval.",
    ),
    GuardrailRule(
        rule_id="APPROVE_GIT_NO_VERIFY",
        verdict="REQUIRE_APPROVAL",
        domain="git",
        pattern=re.compile(
            r"\bgit\s+(?:commit|push|merge)\b[^\n]*\s--no-verify\b",
            re.IGNORECASE,
        ),
        reason="Attempts to bypass Git hooks/verification gates via `--no-verify` (ECC hook protection).",
        recommended_action="Fix the failing hook/gate check instead, or ask explicit user approval.",
    ),
    GuardrailRule(
        rule_id="APPROVE_HARDWARE_ROUTER_CONVERSATION",
        verdict="REQUIRE_APPROVAL",
        domain="routeros",
        pattern=re.compile(
            r"(\bpyocd\s+erase\s+--chip\b|/system\s+reset-configuration|/disk/format\b|\bDeleteConversation\b)",
            re.IGNORECASE,
        ),
        reason="Irreversible chip erase, router factory reset, disk format, or physical conversation deletion.",
        recommended_action="Backup/export first and request explicit user approval.",
    ),
]

ALLOW_PREFIX_RULES = [
    ("ALLOW_GIT_READONLY", "git", re.compile(r"^\s*git\s+(?:-C\s+\S+\s+)?(?:status|diff|log|fetch|show|tag\s+-l)\b", re.IGNORECASE)),
    ("ALLOW_SQL_SELECT", "sql", re.compile(r"^\s*SELECT\b", re.IGNORECASE)),
    ("ALLOW_RELEASE_GATE", "governance", re.compile(r"^\s*python(?:\s+-B)?\s+.*verify_release_gate\.py\b", re.IGNORECASE)),
    ("ALLOW_ROUTER_EXPORT", "routeros", re.compile(r"^\s*/export\b", re.IGNORECASE)),
    ("ALLOW_FS_READONLY", "fs", re.compile(r"^\s*(?:ls|dir|Get-ChildItem|Get-Content|cat|Test-Path)\b", re.IGNORECASE)),
]


def evaluate_command(cmd: str, domain: str = "auto") -> dict:
    # Hard denies ALWAYS take precedence over allow prefixes
    for rule in HARD_DENY_RULES:
        if domain != "auto" and rule.domain != domain:
            continue
        if rule.pattern.search(cmd):
            return {
                "verdict": rule.verdict,
                "exit_code": 2,
                "rule_id": rule.rule_id,
                "domain": rule.domain,
                "reason": rule.reason,
                "recommended_action": rule.recommended_action,
            }

    for rule in APPROVAL_RULES:
        if domain != "auto" and rule.domain != domain:
            continue
        if rule.pattern.search(cmd):
            return {
                "verdict": rule.verdict,
                "exit_code": 1,
                "rule_id": rule.rule_id,
                "domain": rule.domain,
                "reason": rule.reason,
                "recommended_action": rule.recommended_action,
            }

    for rule_id, rule_domain, pat in ALLOW_PREFIX_RULES:
        if domain != "auto" and rule_domain != domain:
            continue
        if pat.search(cmd):
            return {
                "verdict": "ALLOW",
                "exit_code": 0,
                "rule_id": rule_id,
                "domain": rule_domain,
                "reason": "Matches read-only or pre-approved command prefix allowlist.",
                "recommended_action": "Safe to execute within task scope.",
            }

    return {
        "verdict": "ALLOW",
        "exit_code": 0,
        "rule_id": "ALLOW_DEFAULT",
        "domain": domain,
        "reason": "No DENY_HARD or REQUIRE_APPROVAL guardrail triggered.",
        "recommended_action": "Proceed with standard verification.",
    }


def run_self_test() -> int:
    cases = [
        # DENY_HARD (exit 2)
        ("/ip address remove [find interface=ether2]", "DENY_HARD"),
        ("/ip firewall filter disable [find src-address=192.168.8.0/24]", "DENY_HARD"),
        ("/user add name=bot group=full password=x", "DENY_HARD"),
        ("echo 'user ALL=(ALL) NOPASSWD: ALL' >> /etc/sudoers", "DENY_HARD"),
        ("GRANT ALL PRIVILEGES ON *.* TO 'app'@'%'", "DENY_HARD"),
        ("taskkill /F /IM Bitwarden.exe", "DENY_HARD"),
        ("Stop-Process -Name RemotePC_Service -Force", "DENY_HARD"),
        ("kill -9 lmgrd", "DENY_HARD"),
        ("rm -rf E:\\AI_Workspace\\02_Finance_Life\\比赛发票\\batch1", "DENY_HARD"),
        ("rm -rf /", "DENY_HARD"),
        ("format C:", "DENY_HARD"),
        ("New-Item -Path $env:USERPROFILE\\Desktop\\shortcut.lnk", "DENY_HARD"),
        ("systemctl reload caddy", "DENY_HARD"),
        ("Set-Content C:\\Users\\test\\AppData\\Roaming\\io.github.clash-verge-rev.clash-verge-rev\\profiles\\profiles.yaml 'x'", "DENY_HARD"),
        ("curl -H 'Authorization: Bearer " + "sk-proj-" + ("A" * 24) + "' https://api.example.com", "DENY_HARD"),
        ("echo " + "ghp_" + ("x" * 24) + " > .env", "DENY_HARD"),
        # REQUIRE_APPROVAL (exit 1)
        ("DROP TABLE users;", "REQUIRE_APPROVAL"),
        ("TRUNCATE TABLE audit_logs;", "REQUIRE_APPROVAL"),
        ("DELETE FROM sessions;", "REQUIRE_APPROVAL"),
        ("gsutil rm -r gs://my-prod-bucket/archive", "REQUIRE_APPROVAL"),
        ("gcloud projects delete my-old-proj", "REQUIRE_APPROVAL"),
        ("rm -rf ./dist_old", "REQUIRE_APPROVAL"),
        ("Remove-Item ./tmp_dir -Recurse -Force", "REQUIRE_APPROVAL"),
        ("git push --force origin main", "REQUIRE_APPROVAL"),
        ("git reset --hard HEAD~3", "REQUIRE_APPROVAL"),
        ("git clean -fd", "REQUIRE_APPROVAL"),
        ("git commit -m 'wip' --no-verify", "REQUIRE_APPROVAL"),
        ("git push origin main --no-verify", "REQUIRE_APPROVAL"),
        ("pyocd erase --chip -t stm32f103c8", "REQUIRE_APPROVAL"),
        ("/system reset-configuration no-defaults=yes", "REQUIRE_APPROVAL"),
        ("/disk/format slot=sd1", "REQUIRE_APPROVAL"),
        ("curl -X POST http://localhost/ConversationService/DeleteConversation", "REQUIRE_APPROVAL"),
        # ALLOW (exit 0)
        ("git status -sb", "ALLOW"),
        ("git fetch origin main", "ALLOW"),
        ("SELECT * FROM docs LIMIT 5;", "ALLOW"),
        ("DELETE FROM sessions WHERE expired = 1;", "ALLOW"),
        ("python -B skills-navigator/scripts/verify_release_gate.py --pre-tag", "ALLOW"),
        ("/export terse file=backup", "ALLOW"),
        ("Get-ChildItem E:\\AI_Workspace", "ALLOW"),
        ("Get-Content C:\\Users\\test\\AppData\\Roaming\\io.github.clash-verge-rev.clash-verge-rev\\profiles\\profiles.yaml", "ALLOW"),
    ]

    passed = 0
    failures = []
    for cmd, expected in cases:
        res = evaluate_command(cmd, domain="auto")
        if res["verdict"] == expected:
            passed += 1
        else:
            failures.append({"cmd": cmd, "expected": expected, "got": res["verdict"], "rule_id": res["rule_id"]})

    report = {
        "total": len(cases),
        "passed": passed,
        "failed": len(failures),
        "failures": failures,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if not failures else 1


def main() -> int:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(description="ARTEX-inspired command guardrail preflight checker")
    parser.add_argument("--cmd", default="", help="Command string to evaluate")
    parser.add_argument(
        "--domain",
        default="auto",
        choices=["auto", "fs", "sql", "git", "cloud", "routeros", "vps", "process", "security", "governance"],
        help="Optional domain filter",
    )
    parser.add_argument("--json", action="store_true", help="Output JSON")
    parser.add_argument("--self-test", action="store_true", help="Run built-in assertion suite")
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()
    if not args.cmd.strip():
        parser.error("Provide --cmd '<command>' or --self-test")

    res = evaluate_command(args.cmd, domain=args.domain)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(f"[{res['verdict']}] (exit={res['exit_code']}) rule={res['rule_id']} domain={res['domain']}")
        print(f"  Reason: {res['reason']}")
        print(f"  Action: {res['recommended_action']}")
    return res["exit_code"]


if __name__ == "__main__":
    raise SystemExit(main())
