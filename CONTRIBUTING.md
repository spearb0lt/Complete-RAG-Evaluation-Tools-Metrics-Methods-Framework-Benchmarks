# Contributing

This list is generated from a single data file. `README.md` and everything in
`docs/` are build artefacts — **edits to them are overwritten on the next build**.

## The one rule

Nothing gets published on the strength of someone's memory, including mine.
Every link is checked against a live source before it appears in the README, and
metadata (licence, stars, last-commit date, maintenance status) is read from the
API response rather than typed in by hand.

If a link cannot be verified, the entry is held back and the reason is recorded
in its `notes` column. That is a feature, not a bug — a plausible-looking dead
link is worse than an absent entry.

## Adding an entry

1. Add one row to [`data/entries.csv`](data/entries.csv).

   Required: `id` (unique kebab-case slug), `name`, `section`, `category`,
   `type`, `description`, and at least one of `repo_url` / `paper_url` /
   `home_url`. Concept entries (metrics, methodologies) may legitimately carry
   no URL.

   Leave `license`, `stars`, `last_activity` and `status` **empty** — they are
   filled in automatically from the API. Anything you type there will be
   overwritten.

   `section` must be one of the values in [`scripts/schema.py`](scripts/schema.py).

2. Run the pipeline:

   ```bash
   export GITHUB_TOKEN=$(gh auth token)   # 5000 req/hr instead of 60
   python scripts/verify.py               # check links against live sources
   python scripts/enrich.py               # fold API metadata into the CSV
   python scripts/audit.py                # catch wrong-but-live links
   python scripts/build.py                # regenerate README.md and docs/
   ```

3. Commit the CSV, the regenerated files, and `data/verification_cache.json`.

### Read the audit output

`audit.py` compares each entry's name against the **title the source actually
returned**. Most flags are benign — a benchmark's short name often differs from
its paper title (LoTTE was published as the ColBERTv2 paper). But this check is
the only thing that catches a wrong arXiv ID, because a wrong-but-valid ID
returns HTTP 200 and passes every link check. Several such errors were caught
this way during the initial build; one was a single wrong digit. Read every
mismatch before dismissing it.

## What the scripts do

| Script | Purpose |
|---|---|
| `verify.py` | Resolves every URL. GitHub → REST API (follows renames, reads licence/stars/last push/archived). arXiv → the `abs` page's `citation_*` meta tags. Hugging Face → Hub API. Everything else → plain HTTP. Results cached in `data/verification_cache.json`. |
| `enrich.py` | Writes verified metadata back into the CSV and rewrites `repo_url` when a repo has been renamed or transferred. Derives `status` from the real last-push date. |
| `audit.py` | Catches entries whose links resolve but are *wrong* — the arXiv title not matching the entry name, repo slug mismatches, duplicate ids, missing descriptions. |
| `build.py` | Regenerates `README.md` and `docs/*.md`. Holds back entries that failed verification. |
| `seed_util.py` | Helper for bulk-adding rows programmatically. Only needed when importing many entries at once; single additions go straight into the CSV. |
| `schema.py` | Canonical column order and the list of valid section names. |

`verify.py` only re-checks URLs missing from the cache. To force a re-check:

```bash
python scripts/verify.py --all          # everything
python scripts/verify.py --stale 30     # anything not checked in 30 days
python scripts/verify.py --only ragas   # one entry
```

## Style

- **Description**: one sentence, no trailing full stop, saying what the thing
  *measures or does* — not what it claims about itself. Prefer the concrete
  ("word-level hallucination annotations over ~18k responses") over the
  promotional ("the leading evaluation platform").
- **Placement**: put an entry where a reader would look for it, and use
  `secondary_criteria` for its other roles. Many items are legitimately both a
  benchmark and a framework.
- **No vendor copy.** If the only available description is marketing language,
  write what the tool actually does or leave it out.

## Rate limits

arXiv throttles aggressively; `verify.py` spaces requests ~3s apart and backs
off on 429, so a large re-verification run takes a while. Let it finish rather
than interrupting it — the cache is written incrementally every 25 URLs.
