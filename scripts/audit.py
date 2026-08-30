#!/usr/bin/env python3
"""
audit.py -- catch entries whose links resolve but point at the wrong thing.

A 200 response only proves a URL exists, not that it is the right URL. This
audit compares each entry against the metadata the live source returned:

  1. arXiv title vs entry name  -- a valid-but-wrong paper ID is the single
     easiest hallucination to miss, because the link works perfectly.
  2. GitHub repo name vs entry name.
  3. Structural checks: duplicate ids, entries with no link at all, unknown
     sections, missing descriptions, and stale/archived projects.

Fuzzy name matching is deliberately loose; this prints candidates for a human
to eyeball rather than auto-rejecting.
"""

from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from schema import SECTIONS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
ENTRIES = ROOT / "data" / "entries.csv"
CACHE = ROOT / "data" / "verification_cache.json"


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def tokens(s: str) -> set[str]:
    return {t for t in re.split(r"[^a-z0-9]+", (s or "").lower()) if len(t) > 2}


def main() -> int:
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    with ENTRIES.open(encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))

    problems: dict[str, list[str]] = {
        "arxiv title mismatch": [],
        "github name mismatch": [],
        "duplicate id": [],
        "no link at all": [],
        "unknown section": [],
        "missing description": [],
        "archived or unmaintained": [],
    }

    ids = Counter(r["id"] for r in rows)
    for i, n in ids.items():
        if n > 1:
            problems["duplicate id"].append(f"{i} appears {n}x")

    for row in rows:
        name, eid = row["name"], row["id"]
        names = tokens(name) | tokens(row.get("aliases", ""))

        if row.get("section") not in SECTIONS:
            problems["unknown section"].append(f"{eid}: {row.get('section')!r}")
        if not (row.get("description") or "").strip():
            problems["missing description"].append(eid)

        urls = [row.get(f, "").strip() for f in ("repo_url", "paper_url", "home_url")]
        if not any(urls):
            problems["no link at all"].append(f"{eid} ({row.get('type')})")

        if row.get("status") in ("archived", "unmaintained"):
            problems["archived or unmaintained"].append(
                f"{eid}: {row['status']}, last activity {row.get('last_activity') or '?'}"
            )

        # arXiv title check
        paper = row.get("paper_url", "").strip()
        rec = cache.get(paper) if paper else None
        if rec and rec.get("ok") and rec.get("upstream_title"):
            title = rec["upstream_title"]
            ttok = tokens(title)
            # Accept if the entry name (or an alias) appears in the title, or
            # if there is meaningful token overlap.
            hit = norm(name) and norm(name) in norm(title)
            hit = hit or bool(names & ttok)
            if not hit:
                problems["arxiv title mismatch"].append(
                    f"{eid}\n      entry: {name}\n      arXiv: {title}"
                )

        # GitHub repo-name check
        repo = row.get("repo_url", "").strip()
        grec = cache.get(repo) if repo else None
        if grec and grec.get("ok") and grec.get("kind") == "github":
            slug = repo.rstrip("/").split("/")[-1]
            if not (names & tokens(slug) or norm(slug) in norm(name)
                    or norm(name) in norm(slug)):
                problems["github name mismatch"].append(
                    f"{eid}: name={name!r} repo={slug!r}"
                )

    total = 0
    for kind, items in problems.items():
        if not items:
            continue
        total += len(items)
        print(f"\n=== {kind.upper()} ({len(items)}) ===")
        for it in items:
            print(f"  - {it}")

    print(f"\n{len(rows)} entries audited, {total} item(s) flagged for review")
    return 0


if __name__ == "__main__":
    sys.exit(main())
