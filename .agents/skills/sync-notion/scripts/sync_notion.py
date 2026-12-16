#!/usr/bin/env python3
"""Helper for the sync-notion skill.

Lists LeetCode problems that have a "(Work In Progress)" commit and no working
solution in leetcode/<id>/README.md, minus the ones already in Notion (prints JSON).

  candidates [--existing 1992,301,...]
"""

import argparse
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
WIP = "(Work In Progress)"
# A solution section is a failed attempt if one of its "> " notes or its heading says so.
FAILED = re.compile(r"limit exceeded|wrong answer|work in progress", re.IGNORECASE)


def wip_ids():
    log = subprocess.run(
        ["git", "log", "--fixed-strings", f"--grep={WIP}", "--format=%s"],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout
    ids = []
    for subject in log.splitlines():
        m = re.match(r"\[LeetCode\] (\d+)\.", subject)
        if m and m.group(1) not in ids:
            ids.append(m.group(1))
    return ids


def is_solved(readme):
    """True if some "### " section has code and is not marked as a failed attempt."""
    for section in re.split(r"^### ", readme, flags=re.MULTILINE)[1:]:
        code = re.findall(r"^```[^\n]*\n(.*?)^```", section, flags=re.MULTILINE | re.DOTALL)
        notes = [line for line in section.splitlines()[1:] if line.startswith(">")]
        marked = FAILED.search(section.splitlines()[0]) or any(FAILED.search(n) for n in notes)
        if any(c.strip() for c in code) and not marked:
            return True
    return False


def cmd_candidates(args):
    existing = {str(int(n)) for n in args.existing.split(",") if n.strip()}
    to_create, skipped = [], []
    for pid in wip_ids():
        readme = ROOT / "leetcode" / f"{int(pid):04d}" / "README.md"
        if pid in existing:
            skipped.append({"id": pid, "reason": "already in Notion"})
            continue
        if not readme.exists():
            skipped.append({"id": pid, "reason": f"no {readme.relative_to(ROOT)}"})
            continue
        text = readme.read_text()
        if is_solved(text):
            skipped.append({"id": pid, "reason": "solved"})
            continue
        m = re.search(r"\[(\d+\. [^\]]+)\]\(https://leetcode\.com/problems/([\w-]+)", text)
        if not m:
            skipped.append({"id": pid, "reason": "no LeetCode link in README"})
            continue
        label, slug = m.groups()
        url = f"https://leetcode.com/problems/{slug}/description/"
        to_create.append({
            "id": pid,
            "label": label,
            "url": url,
            # Same inline formatting as the existing Practice pages: bold link + bold " 풀이".
            "name": f"\\[LeetCode\\] [<b>{label}</b>]({url})<b> 풀이</b>",
        })
    print(json.dumps({"to_create": to_create, "skipped": skipped}, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(required=True)
    candidates = sub.add_parser("candidates")
    candidates.add_argument("--existing", default="", help="comma-separated problem numbers already in Notion")
    candidates.set_defaults(func=cmd_candidates)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
