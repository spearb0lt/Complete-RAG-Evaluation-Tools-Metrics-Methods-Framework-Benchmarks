#!/usr/bin/env python3
"""
enrich.py -- fold verified API metadata from the cache back into data/entries.csv.

Fills license / stars / last_activity / status from the GitHub API result, and
rewrites repo_url to the canonical URL when a repo has been renamed or
transferred. Only touches rows whose URL verified successfully, so an entry can
never silently inherit metadata from a dead link.

    python scripts/enrich.py            # apply
    python scripts/enrich.py --dry-run  # show what would change
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from schema import COLUMNS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
ENTRIES = ROOT / "data" / "entries.csv"
CACHE = ROOT / "data" / "verification_cache.json"

# A repo with no push in this many days is flagged rather than called active.
STALE_DAYS = 400


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    with ENTRIES.open(encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))

    changes: list[str] = []
    now = datetime.now(timezone.utc)

    for row in rows:
        repo = (row.get("repo_url") or "").strip()
        rec = cache.get(repo) if repo else None

        if rec and rec.get("ok") and rec.get("kind") == "github":
            # The API resolves any GitHub URL down to its owner/repo root, so a
            # blind rewrite would flatten deep links like
            #   .../language/tree/master/language/asqa
            # (a benchmark inside a monorepo) into the monorepo root. Swap only
            # the owner/repo segment, and only when it genuinely changed.
            canon = rec.get("canonical_url")
            if canon:
                tail = ""
                parts = repo.split("/", 5)  # https:, '', github.com, owner, repo, rest
                if len(parts) > 5 and parts[5]:
                    tail = "/" + parts[5]
                new_url = canon + tail
                if new_url.lower() != repo.lower():
                    changes.append(f"{row['id']}: repo_url {repo} -> {new_url}")
                    row["repo_url"] = new_url

            for field, key in (
                ("license", "license"),
                ("stars", "stars"),
            ):
                val = rec.get(key)
                if val not in (None, "", "NOASSERTION") and str(val) != row.get(field, ""):
                    row[field] = str(val)

            push = (rec.get("last_push") or "")[:10]
            if push:
                row["last_activity"] = push

            # Status derived from live signals, never asserted by hand.
            #
            # "unmaintained" only makes sense for software that is expected to
            # keep moving. A benchmark, dataset or paper repo is a finished
            # artefact: HotpotQA has not been touched since 2021 and is still
            # the canonical multi-hop set, so flagging it as unmaintained would
            # actively mislead. GitHub's explicit archived flag still applies to
            # everything, because the owner set it deliberately.
            SOFTWARE = {
                "Framework", "Library", "Platform", "Tool", "Toolkit",
                "Benchmarking library",
            }
            is_software = row.get("type", "") in SOFTWARE

            if rec.get("archived"):
                status = "archived"
            elif push and is_software:
                try:
                    age = (now - datetime.fromisoformat(push + "T00:00:00+00:00")).days
                    status = "unmaintained" if age > STALE_DAYS else "active"
                except ValueError:
                    status = "active"
            else:
                status = "active"
            if row.get("status") != status:
                changes.append(f"{row['id']}: status {row.get('status')} -> {status}")
                row["status"] = status

        elif rec and rec.get("ok") and rec.get("kind") == "arxiv":
            pass  # paper metadata handled below

        urls = [row.get(f, "").strip() for f in ("repo_url", "paper_url", "home_url")]
        if not any(urls):
            # Metrics and methodologies are concepts, not artefacts. They have
            # nothing to link and nothing to verify, so "unverified" would imply
            # a failed check that never happened.
            row["status"] = "concept"
        elif any(cache.get(u, {}).get("ok") for u in urls if u):
            if row.get("status") in ("", "unverified"):
                row["status"] = "active"

        # year from arXiv publication when not set by hand
        paper = (row.get("paper_url") or "").strip()
        prec = cache.get(paper) if paper else None
        if prec and prec.get("ok") and prec.get("published") and not row.get("year"):
            row["year"] = prec["published"][:4]

    if args.dry_run:
        print("\n".join(changes) or "no changes")
        print(f"\n{len(changes)} change(s) would be applied")
        return 0

    with ENTRIES.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in COLUMNS})

    print("\n".join(changes) or "no changes")
    print(f"\napplied {len(changes)} change(s) to {len(rows)} rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
