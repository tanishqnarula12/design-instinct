#!/usr/bin/env python3
"""Build the design-instinct skill from the packs in sources.json.

    python3 scripts/sync.py            # the commits pinned in sources.lock.json (a new source: its newest commit)
    python3 scripts/sync.py --update   # every source's newest commit on its ref, pinned again
    python3 scripts/sync.py --check    # change nothing: say whether the skill matches the pins

Each pack's skills are copied unchanged into skills/design-instinct/<into>/<folder>/, its license into
skills/design-instinct/licenses/, and the catalog in skills/design-instinct/SKILL.md and CREDITS.md are written again.
Only the standard library and git are needed.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SOURCES = HERE / "sources.json"
LOCK = HERE / "sources.lock.json"
START, END = "<!-- catalog:start (written by scripts/sync.py) -->", "<!-- catalog:end -->"


def git(*args: str, cwd: Path | None = None) -> str:
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def fetch(src: dict, commit: str | None, into: Path) -> str:
    url = src["repo"] if "://" in src["repo"] else f"https://github.com/{src['repo']}.git"
    git("init", "-q", str(into))
    git("remote", "add", "origin", url, cwd=into)
    git("fetch", "-q", "--depth", "1", "origin", commit or src.get("ref", "HEAD"), cwd=into)
    git("checkout", "-q", "FETCH_HEAD", cwd=into)
    return git("rev-parse", "HEAD", cwd=into)


def front(text: str) -> dict[str, str]:
    """name and description from a SKILL.md's front matter (one-line values and > / | blocks)."""
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    out: dict[str, str] = {}
    if not m:
        return out
    lines, i = m.group(1).splitlines(), 0
    while i < len(lines):
        k, sep, v = lines[i].partition(":")
        i += 1
        if not sep or lines[i - 1][:1] in " \t":
            continue
        v = v.strip()
        if v[:1] in (">", "|"):
            block = []
            while i < len(lines) and (lines[i][:1] in " \t" or not lines[i].strip()):
                block.append(lines[i].strip())
                i += 1
            v = " ".join(b for b in block if b)
        out[k.strip().lower()] = v.strip().strip('"').strip("'")
    return out


def short(text: str, n: int = 240) -> str:
    text = " ".join(text.split())
    return text if len(text) <= n else text[: n - 1].rsplit(" ", 1)[0] + "…"


def build(update: bool = False, check: bool = False) -> int:
    conf = json.loads(SOURCES.read_text())
    lock = json.loads(LOCK.read_text()) if LOCK.exists() else {}
    skill = HERE / "skills" / conf["skill"]
    new_lock, catalog, credits = {}, [], []
    with tempfile.TemporaryDirectory() as tmp:
        for src in conf["sources"]:
            pinned = None if update else (lock.get(src["id"]) or {}).get("commit")
            repo = Path(tmp) / src["id"]
            commit = fetch(src, pinned, repo)
            new_lock[src["id"]] = {"repo": src["repo"], "ref": src.get("ref", "HEAD"), "commit": commit}
            base = repo / src.get("path", "skills")
            want = src.get("skills", "*")
            found = sorted(p.parent for p in base.glob("*/SKILL.md") if want == "*" or p.parent.name in want)
            if not found and (base / "SKILL.md").exists():
                found = [base]  # a repository that is one skill
            if not found:
                print(f"  {src['id']}: no skills found under {src.get('path', 'skills')}/", file=sys.stderr)
                return 1
            if check:
                continue
            dest = skill / src["into"]
            shutil.rmtree(dest, ignore_errors=True)
            dest.mkdir(parents=True)
            rows = []
            for folder in found:
                target = dest / (folder.name if folder != base else src["id"])
                shutil.copytree(folder, target, ignore=shutil.ignore_patterns(".git", ".DS_Store"))
                meta = front((folder / "SKILL.md").read_text(encoding="utf-8", errors="replace"))
                rows.append((meta.get("name") or folder.name, target.relative_to(skill).as_posix(), meta.get("description", "")))
            for loose in base.iterdir():  # files beside the skills (an llms.txt): kept with them
                if loose.is_file() and loose.name != ".DS_Store" and loose.parent == base and base not in found:
                    shutil.copy2(loose, dest / loose.name)
            lic = next((p for p in sorted(repo.iterdir()) if p.name.upper().startswith(("LICENSE", "LICENCE", "COPYING"))), None)
            (skill / "licenses").mkdir(exist_ok=True)
            license_text = lic.read_text(encoding="utf-8", errors="replace") if lic else "(no license file in the repository)"
            (skill / "licenses" / f"{src['id']}-LICENSE.txt").write_text(license_text)
            first = license_text.strip().splitlines()[0] if license_text.strip() else ""
            catalog.append((src, rows))
            credits.append(f"## {src.get('title', src['id'])}\n\n"
                           f"- Source: https://github.com/{src['repo']} (commit `{commit[:12]}`)\n"
                           f"- In this skill: `{src['into']}/` ({len(rows)} skill{'s' if len(rows) != 1 else ''}, copied unchanged)\n"
                           f"- License: {first} — full text in `licenses/{src['id']}-LICENSE.txt`\n")
    if check:
        same = {k: v["commit"] for k, v in new_lock.items()} == {k: v.get("commit") for k, v in lock.items()}
        print("up to date with the pins" if same else "the pins differ from what was fetched: run sync.py")
        return 0 if same else 1
    LOCK.write_text(json.dumps(new_lock, indent=2) + "\n")
    write_catalog(skill, catalog)
    (skill / "CREDITS.md").write_text(
        "# Credits\n\ndesign-instinct bundles these skill packs, unchanged, under their own licenses. All the credit for "
        "them goes to their authors; design-instinct only adds the guide that picks between them.\n\n" + "\n".join(credits))
    total = sum(len(r) for _, r in catalog)
    print(f"design-instinct: {total} skills from {len(catalog)} packs")
    for src, rows in catalog:
        print(f"  {src['into']:<8} {len(rows):>3}  {src['repo']} @ {new_lock[src['id']]['commit'][:12]}")
    return 0


def write_catalog(skill: Path, catalog: list) -> None:
    out = [START, ""]
    for src, rows in catalog:
        out.append(f"### {src.get('title', src['id'])} — `{src['into']}/`")
        out.append("")
        if src.get("use"):
            out.append(f"Use for: {src['use']}")
            out.append("")
        out.append("| guide | read | use it when |")
        out.append("|---|---|---|")
        for name, rel, desc in rows:
            out.append(f"| {name} | `{rel}/SKILL.md` | {short(desc).replace('|', '/')} |")
        out.append("")
    out.append(END)
    path = skill / "SKILL.md"
    text = path.read_text(encoding="utf-8")
    a, b = text.index(START), text.index(END) + len(END)
    path.write_text(text[:a] + "\n".join(out) + text[b:], encoding="utf-8")


if __name__ == "__main__":
    sys.exit(build(update="--update" in sys.argv, check="--check" in sys.argv))
