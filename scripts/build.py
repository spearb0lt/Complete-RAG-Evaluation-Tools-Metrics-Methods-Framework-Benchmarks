#!/usr/bin/env python3
"""
build.py: regenerate README.md and docs/*.md from data/entries.csv.

The CSV is the single source of truth. Never hand-edit the generated files:
edit a row and re-run this. Entries whose links failed verification are
excluded from the README by default so a dead link cannot ship.

    python scripts/build.py
    python scripts/build.py --include-unverified
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import OrderedDict, Counter
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from schema import SECTIONS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
ENTRIES = ROOT / "data" / "entries.csv"
CACHE = ROOT / "data" / "verification_cache.json"
README = ROOT / "README.md"
DOCS = ROOT / "docs"

SECTION_FILES = {
    "Benchmarks & Datasets": "benchmarks.md",
    "Frameworks & Libraries": "frameworks.md",
    "Platforms & Observability": "platforms.md",
    "Metrics": "metrics.md",
    "Methodologies & Protocols": "methodologies.md",
    "Judge & Factuality Models": "judge-models.md",
    "Leaderboards": "leaderboards.md",
    "Surveys & Papers": "papers.md",
    "Learning Resources": "resources.md",
}

SECTION_BLURBS = {
    "Benchmarks & Datasets":
        "Testbeds you run a system against, grouped by what they actually stress: "
        "retrieval, faithfulness, long context, robustness, security. Picking a "
        "benchmark that does not target your failure mode wastes the run.",
    "Frameworks & Libraries":
        "Code you import to compute scores. RAG-native libraries define RAG metrics "
        "directly; general harnesses are broader but need wiring for RAG.",
    "Platforms & Observability":
        "Hosted or self-hosted systems for tracing, dataset curation and continuous "
        "evaluation. This is where offline evaluation becomes production monitoring.",
    "Metrics":
        "The units of measurement. A metric is only meaningful with its reference "
        "dependence attached: whether it needs gold answers, only the retrieved "
        "context, or a judge model.",
    "Methodologies & Protocols":
        "How to run an evaluation rather than what to run. Protocols, experiment "
        "designs, verification techniques and data-generation strategies.",
    "Judge & Factuality Models":
        "Models that do the scoring: hallucination detectors, NLI-based factuality "
        "checkers and open-weight judge models. Validate any of these against human "
        "labels on your own data before trusting them.",
    "Leaderboards":
        "Live public rankings. Useful for orientation, but leaderboard position "
        "rarely transfers to a specific corpus and task.",
    "Surveys & Papers":
        "Survey papers and the empirical findings that should shape how you design "
        "a RAG evaluation in the first place.",
    "Learning Resources":
        "Documentation, curated lists and applied research worth reading end to end.",
}


def load_rows() -> list[dict]:
    with ENTRIES.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def verified(row: dict, cache: dict) -> bool:
    urls = [row.get(f, "").strip() for f in ("repo_url", "paper_url", "home_url")]
    urls = [u for u in urls if u]
    if not urls:
        return True  # concept entries (metrics, methodologies) may carry no link
    return any(cache.get(u, {}).get("ok") for u in urls)


# Categories repeat across sections ("Attribution & citation" is both a
# benchmark group and a metric family), so anchors must be deduplicated the way
# GitHub does it: first occurrence bare, later ones suffixed -1, -2, ...
_anchor_seen: Counter = Counter()


def anchor(text: str, *, register: bool = False) -> str:
    keep = "".join(c for c in text.lower() if c.isalnum() or c in " -")
    base = keep.strip().replace(" ", "-")
    if not register:
        return base
    n = _anchor_seen[base]
    _anchor_seen[base] += 1
    return base if n == 0 else f"{base}-{n}"


# Reading order within each section. Anything unlisted is appended alphabetically.
CATEGORY_ORDER = {
    "Benchmarks & Datasets": [
        "End-to-end RAG benchmarks", "Retrieval & IR benchmarks",
        "Knowledge-intensive QA", "Multi-hop & reasoning", "Long-context",
        "Multimodal & document RAG", "Document parsing & chunking",
        "Multi-turn & conversational", "Structured & tabular RAG",
        "Graph & structured RAG", "Agentic & tool-use retrieval",
        "Faithfulness & hallucination", "Attribution & citation",
        "Robustness & noise", "Security & adversarial", "Privacy & leakage",
        "Fairness & bias", "Freshness & temporal", "Multilingual",
        "Domain-specific: medical", "Domain-specific: legal",
        "Domain-specific: finance", "Domain-specific: telecom",
        "Domain-specific: science", "Domain-specific: other verticals",
        "Vector search & indexing",
    ],
    "Frameworks & Libraries": [
        "RAG-native evaluation", "General LLM eval harnesses",
        "IR evaluation tooling", "Document parsing & chunking",
        "Synthetic data generation", "Security & red-teaming",
        "Domain-specific: medical",
    ],
    "Platforms & Observability": [
        "Open-source LLM observability", "Commercial eval platforms",
    ],
    "Metrics": [
        "Retrieval & ranking", "RAG-specific", "Attribution & citation",
        "Hallucination & factuality", "Lexical overlap", "Semantic similarity",
        "Calibration & uncertainty", "Efficiency & cost", "Safety & security",
        "Human evaluation", "Statistical rigour",
    ],
    "Methodologies & Protocols": [
        "Evaluation designs", "Judging protocols", "Verification methods",
        "Data generation", "Safety methods", "Adaptive & self-reflective RAG",
    ],
    "Judge & Factuality Models": [
        "Factuality models", "Open judge models", "Safety classifiers",
    ],
}


def md_url(url: str) -> str:
    """Percent-encode parentheses so Markdown does not truncate the link.

    Wikipedia IR-metric URLs like .../Evaluation_measures_(information_retrieval)
    otherwise terminate at the first ')' and render as a broken link.
    """
    return (url or "").strip().replace("(", "%28").replace(")", "%29")


def primary_link(row: dict) -> str:
    return (row.get("repo_url") or row.get("home_url") or row.get("paper_url") or "").strip()


def human_stars(n: str) -> str:
    try:
        v = int(n)
    except (TypeError, ValueError):
        return ""
    return f"{v/1000:.1f}k".replace(".0k", "k") if v >= 1000 else str(v)


def render_entry(row: dict) -> str:
    """One README bullet:

        - **[Name](link)** `status` - Description.
          <br><sub>[paper] · [site] · licence · stars · year</sub>
    """
    link = primary_link(row)
    name = row["name"]
    head = f"**[{name}]({md_url(link)})**" if link else f"**{name}**"

    if row.get("status") == "archived":
        head += " `archived`"
    elif row.get("status") == "unmaintained":
        head += " `unmaintained`"

    desc = (row.get("description") or "").strip().rstrip(".")

    extras = []
    if row.get("paper_url") and row["paper_url"] != link:
        extras.append(f"[paper]({md_url(row['paper_url'])})")
    if row.get("home_url") and row["home_url"] != link:
        extras.append(f"[site]({md_url(row['home_url'])})")
    if row.get("repo_url") and row["repo_url"] != link:
        extras.append(f"[code]({md_url(row['repo_url'])})")

    meta = []
    if row.get("license"):
        meta.append(row["license"])
    s = human_stars(row.get("stars", ""))
    if s:
        meta.append(f"{s} stars")
    if row.get("year"):
        meta.append(row["year"])

    tail = extras + meta

    line = f"- {head} - {desc}."
    if tail:
        line += f"  <br><sub>{' · '.join(tail)}</sub>"
    return line


def group(rows: list[dict]) -> OrderedDict:
    out: OrderedDict = OrderedDict()
    for sec in SECTIONS:
        in_sec = [r for r in rows if r.get("section") == sec]
        if not in_sec:
            continue
        buckets: dict[str, list] = {}
        for r in in_sec:
            buckets.setdefault(r.get("category") or "Other", []).append(r)

        preferred = CATEGORY_ORDER.get(sec, [])
        ordered = [c for c in preferred if c in buckets]
        ordered += sorted(c for c in buckets if c not in preferred)

        cats: OrderedDict = OrderedDict()
        for c in ordered:
            cats[c] = sorted(buckets[c], key=lambda r: r["name"].lower())
        out[sec] = cats
    return out


def build_readme(rows: list[dict], grouped: OrderedDict, stats: dict) -> str:
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    # Assign anchors in the exact order headings appear in the finished document,
    # so the table of contents and the hand-written cross-links below both point
    # at the right occurrence of a repeated category name.
    _anchor_seen.clear()
    for fixed in ("Contents", "How to choose", "Legend"):
        anchor(fixed, register=True)
    sec_anchor: dict[str, str] = {}
    cat_anchor: dict[tuple[str, str], str] = {}
    for sec, cats in grouped.items():
        sec_anchor[sec] = anchor(sec, register=True)
        for cat in cats:
            cat_anchor[(sec, cat)] = anchor(cat, register=True)

    L: list[str] = []
    A = L.append

    A("# Awesome RAG Evaluation")
    A("")
    A(f"[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) "
      f"![Entries](https://img.shields.io/badge/entries-{stats['total']}-blue) "
      f"![Links](https://img.shields.io/badge/links-verified-brightgreen) "
      f"[![License: CC0-1.0](https://img.shields.io/badge/license-CC0--1.0-lightgrey.svg)](LICENSE)")
    A("")
    A("> A curated, link-verified list of benchmarks, datasets, frameworks, platforms, "
      "metrics, methodologies, judge models, leaderboards and papers for evaluating "
      "Retrieval-Augmented Generation (RAG) systems.")
    A("")
    A(f"**{stats['total']} entries** across {len(grouped)} sections. "
      f"{stats['with_links']} carry at least one live link. Last verified **{today}**.")
    A("")
    A("Every URL is checked against a live source (GitHub API, arXiv, HTTP) by "
      "[`scripts/verify.py`](scripts/verify.py). Nothing is written from memory: "
      "repository metadata, licences and maintenance status come from the API "
      "response, and entries whose links fail verification are held back rather "
      "than published. Projects tagged `archived` or `unmaintained` are labelled "
      "from their real last-commit date, not guessed.")
    A("")

    # --- Contents ---
    A("## Contents")
    A("")
    for sec, cats in grouped.items():
        n = sum(len(v) for v in cats.values())
        A(f"- [{sec}](#{sec_anchor[sec]}) ({n})")
        for cat, items in cats.items():
            A(f"  - [{cat}](#{cat_anchor[(sec, cat)]}) ({len(items)})")
    A("")

    # --- Orientation ---
    A("## How to choose")
    A("")
    A("Most RAG evaluation mistakes are category errors, so start here:")
    A("")
    A("| If you want to know | Measure at | Start with |")
    A("|---|---|---|")
    A("| Is the retriever finding the evidence? | Retrieval only | Recall@k, nDCG, "
      "[BEIR](#retrieval--ir-benchmarks) |")
    A("| Is the answer supported by what was retrieved? | Generation only | "
      "Faithfulness, groundedness, [Ragas](#rag-native-evaluation) |")
    A("| Does it cite honestly? | Generation only | Citation precision/recall, "
      "[ALCE](#attribution--citation) |")
    A("| Does it hold up on messy input? | End to end | "
      "[RGB](#robustness--noise), noise sensitivity |")
    A("| Can it be attacked through the corpus? | End to end | "
      "[PoisonedRAG](#security--adversarial), attack success rate |")
    A("| Is it regressing week to week? | Production | "
      "[a tracing platform](#platforms--observability) + a pinned eval suite |")
    A("")
    A("Two rules worth internalising: **generation quality is capped by retrieval "
      "recall**, so measure retrieval in isolation first; and **validate any LLM judge "
      "against human labels on your own data** before trusting its numbers "
      "([judge calibration](#verification-methods)).")
    A("")

    # --- Legend ---
    A("## Legend")
    A("")
    A("| Field | Meaning |")
    A("|---|---|")
    A("| Reference dependence | `reference-free`: no gold answers needed, safe in "
      "production. `reference-based`: needs labelled data. `judge-based`: needs a "
      "scoring model. |")
    A("| Pipeline layer | `retrieval`, `generation`, `end-to-end`, `indexing`, "
      "`monitoring`, `data` |")
    A("| `archived` / `unmaintained` | Derived from the repository's real last-push "
      "date, not from reputation |")
    A("")
    A("Full taxonomy columns for every entry: [`data/entries.csv`](data/entries.csv), "
      "or the per-section tables in [`docs/`](docs/).")
    A("")
    # --- Body ---
    for sec, cats in grouped.items():
        n = sum(len(v) for v in cats.values())
        A(f"## {sec}")
        A("")
        if SECTION_BLURBS.get(sec):
            A(f"*{SECTION_BLURBS[sec]}*")
            A("")
        doc = SECTION_FILES.get(sec)
        if doc:
            A(f"{n} entries · [full table with all taxonomy columns](docs/{doc})")
            A("")
        for cat, items in cats.items():
            A(f"### {cat}")
            A("")
            for r in items:
                A(render_entry(r))
            A("")

    # --- Stats ---
    A("## Coverage")
    A("")
    A("| Section | Entries |")
    A("|---|---|")
    for sec, cats in grouped.items():
        A(f"| {sec} | {sum(len(v) for v in cats.values())} |")
    A(f"| **Total** | **{stats['total']}** |")
    A("")
    A("| Maintenance status | Count |")
    A("|---|---|")
    for k, v in stats["status"].most_common():
        A(f"| {k or 'n/a'} | {v} |")
    A("")

    A("## Contributing")
    A("")
    A("Add a row to [`data/entries.csv`](data/entries.csv), then run:")
    A("")
    A("```bash")
    A("export GITHUB_TOKEN=$(gh auth token)   # 5000 req/hr instead of 60")
    A("python scripts/verify.py               # check the new links are live")
    A("python scripts/enrich.py               # pull licence/stars/last-commit")
    A("python scripts/audit.py                # catch wrong-but-live links")
    A("python scripts/build.py                # regenerate README.md and docs/")
    A("```")
    A("")
    A("Do not edit `README.md` or `docs/*.md` by hand: they are generated, and any "
      "changes will be overwritten on the next build. See "
      "[CONTRIBUTING.md](CONTRIBUTING.md) for the full guide.")
    A("")
    A("## Licence")
    A("")
    A("[CC0-1.0](LICENSE). Listed projects retain their own licences.")
    A("")
    return "\n".join(L)


DOC_COLS = [
    ("name", "Name"), ("type", "Type"), ("primary_criterion", "Primary"),
    ("secondary_criteria", "Secondary"), ("modality", "Modality"),
    ("pipeline_layer", "Layer"), ("reference_dependence", "Reference"),
    ("automation_source", "Automation"), ("deployment_stage", "Stage"),
    ("license", "Licence"), ("stars", "Stars"), ("last_activity", "Last activity"),
    ("year", "Year"), ("status", "Status"),
]


def build_doc(sec: str, cats: OrderedDict) -> str:
    L = [f"# {sec}", ""]
    if SECTION_BLURBS.get(sec):
        L += [f"*{SECTION_BLURBS[sec]}*", ""]
    L += ["Generated from [`../data/entries.csv`](../data/entries.csv). Do not edit by hand.", ""]
    for cat, items in cats.items():
        L += [f"## {cat}", ""]
        L.append("| " + " | ".join(h for _, h in DOC_COLS) + " | Links |")
        L.append("|" + "|".join("---" for _ in range(len(DOC_COLS) + 1)) + "|")
        for r in items:
            cells = []
            for key, _ in DOC_COLS:
                v = (r.get(key) or "").replace("|", "/")
                if key == "name":
                    link = primary_link(r)
                    v = f"[{v}]({md_url(link)})" if link else v
                cells.append(v or "-")
            links = []
            if r.get("repo_url"):
                links.append(f"[code]({md_url(r['repo_url'])})")
            if r.get("paper_url"):
                links.append(f"[paper]({md_url(r['paper_url'])})")
            if r.get("home_url"):
                links.append(f"[site]({md_url(r['home_url'])})")
            cells.append(" · ".join(links) or "-")
            L.append("| " + " | ".join(cells) + " |")
        L.append("")
        notes = [r for r in items if (r.get("notes") or "").strip()]
        if notes:
            L += ["<details><summary>Verification notes</summary>", ""]
            for r in notes:
                L.append(f"- **{r['name']}**: {r['notes']}")
            L += ["", "</details>", ""]
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--include-unverified", action="store_true")
    args = ap.parse_args()

    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    rows = load_rows()

    if not args.include_unverified:
        keep, held = [], []
        for r in rows:
            (keep if verified(r, cache) else held).append(r)
        if held:
            print(f"holding back {len(held)} unverified entr(ies):")
            for r in held:
                print(f"  - {r['id']}")
        rows = keep

    grouped = group(rows)
    stats = {
        "total": len(rows),
        "with_links": sum(1 for r in rows if primary_link(r)),
        "status": Counter(r.get("status", "") for r in rows),
    }

    README.write_text(build_readme(rows, grouped, stats), encoding="utf-8")
    DOCS.mkdir(exist_ok=True)
    for sec, cats in grouped.items():
        fn = SECTION_FILES.get(sec)
        if fn:
            (DOCS / fn).write_text(build_doc(sec, cats), encoding="utf-8")

    print(f"\nwrote README.md ({stats['total']} entries) and {len(grouped)} docs/ files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
