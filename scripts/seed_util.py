"""Append rows to data/entries.csv with correct quoting and duplicate detection."""

from __future__ import annotations

import csv
from pathlib import Path

from schema import COLUMNS

ROOT = Path(__file__).resolve().parent.parent
ENTRIES = ROOT / "data" / "entries.csv"

# Compact seed order used by the batch files.
SEED_ORDER = [
    "id", "name", "aliases", "section", "category", "type",
    "primary_criterion", "secondary_criteria", "description",
    "repo_url", "paper_url", "home_url", "year", "modality",
    "pipeline_layer", "reference_dependence", "deployment_stage",
    "automation_source", "tags",
]


def load() -> list[dict]:
    if not ENTRIES.exists():
        return []
    with ENTRIES.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def write(rows: list[dict]) -> None:
    ENTRIES.parent.mkdir(parents=True, exist_ok=True)
    with ENTRIES.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in COLUMNS})


def add(batch: list[tuple]) -> None:
    """Merge a batch of SEED_ORDER tuples into entries.csv, keyed on id."""
    existing = load()
    by_id = {r["id"]: r for r in existing}
    order = [r["id"] for r in existing]

    added = updated = 0
    for tup in batch:
        if len(tup) != len(SEED_ORDER):
            raise ValueError(
                f"row has {len(tup)} fields, expected {len(SEED_ORDER)}: {tup[:2]}"
            )
        row = dict(zip(SEED_ORDER, tup))
        row.setdefault("status", "unverified")
        if row["id"] in by_id:
            by_id[row["id"]].update({k: v for k, v in row.items() if v != ""})
            updated += 1
        else:
            by_id[row["id"]] = row
            order.append(row["id"])
            added += 1

    write([by_id[i] for i in order])
    print(f"+{added} new, ~{updated} updated -> {len(order)} total rows")
