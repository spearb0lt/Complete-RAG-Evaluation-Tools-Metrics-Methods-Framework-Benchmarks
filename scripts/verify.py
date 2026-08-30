#!/usr/bin/env python3
"""
verify.py -- resolve and verify every URL in data/entries.csv against live sources.

Nothing in this list is asserted from memory. Every entry that carries a URL is
checked here, and the result is written to data/verification_cache.json so the
build step can refuse to publish unverified links.

Checks performed
----------------
GitHub repos   -> GitHub REST API: canonical owner/name (follows renames), the
                  repo's own description, stars, SPDX license, last push date,
                  and archived/fork flags.
arXiv papers   -> arXiv Atom API: canonical title and publication date.
Hugging Face   -> HF Hub API: canonical id, downloads, last modified.
Everything else-> plain HTTP GET, recording final status and redirect target.

Usage
-----
    python scripts/verify.py                 # verify entries missing from cache
    python scripts/verify.py --all           # re-verify everything
    python scripts/verify.py --stale 30      # re-verify entries older than N days
    python scripts/verify.py --only ragas    # verify ids/names matching a substring
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENTRIES = ROOT / "data" / "entries.csv"
CACHE = ROOT / "data" / "verification_cache.json"

UA = "rag-eval-awesome-list-verifier/1.0 (+https://github.com/)"
GH_TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")

URL_FIELDS = ("repo_url", "paper_url", "home_url")


# --------------------------------------------------------------------------
# HTTP plumbing
# --------------------------------------------------------------------------

def _request(url: str, *, accept: str = "*/*", method: str = "GET", timeout: int = 25):
    req = urllib.request.Request(url, method=method)
    req.add_header("User-Agent", UA)
    req.add_header("Accept", accept)
    if GH_TOKEN and "api.github.com" in url:
        req.add_header("Authorization", f"Bearer {GH_TOKEN}")
    return urllib.request.urlopen(req, timeout=timeout)


def http_status(url: str) -> dict:
    """Plain reachability check for non-API URLs."""
    try:
        with _request(url) as resp:
            final = resp.geturl()
            return {
                "ok": 200 <= resp.status < 400,
                "status": resp.status,
                "final_url": final,
                "redirected": final.rstrip("/") != url.rstrip("/"),
            }
    except urllib.error.HTTPError as e:
        # Some sites reject bots but the page exists; record the code, do not guess.
        return {"ok": False, "status": e.code, "error": f"HTTP {e.code}"}
    except Exception as e:  # noqa: BLE001 - network layer is intentionally broad
        return {"ok": False, "status": None, "error": f"{type(e).__name__}: {e}"}


# --------------------------------------------------------------------------
# Source-specific resolvers
# --------------------------------------------------------------------------

GITHUB_RE = re.compile(r"^https?://github\.com/([^/\s#?]+)/([^/\s#?]+)", re.I)
ARXIV_RE = re.compile(r"arxiv\.org/(?:abs|pdf)/([0-9]{4}\.[0-9]{4,5})(?:v\d+)?", re.I)
HF_RE = re.compile(
    r"^https?://huggingface\.co/(datasets/|spaces/)?([^/\s#?]+/[^/\s#?]+)", re.I
)


def check_github(url: str) -> dict:
    m = GITHUB_RE.match(url)
    if not m:
        return http_status(url)
    owner, repo = m.group(1), m.group(2).removesuffix(".git")
    api = f"https://api.github.com/repos/{owner}/{repo}"
    try:
        with _request(api, accept="application/vnd.github+json") as resp:
            d = json.load(resp)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return {"ok": False, "status": 404, "error": "repo not found"}
        if e.code in (403, 429):
            return {"ok": None, "status": e.code, "error": "rate limited - set GITHUB_TOKEN"}
        return {"ok": False, "status": e.code, "error": f"HTTP {e.code}"}
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "status": None, "error": f"{type(e).__name__}: {e}"}

    canonical = f"https://github.com/{d['full_name']}"
    return {
        "ok": True,
        "status": 200,
        "kind": "github",
        "canonical_url": canonical,
        "renamed": canonical.lower() != f"https://github.com/{owner}/{repo}".lower(),
        "upstream_description": d.get("description"),
        "stars": d.get("stargazers_count"),
        "license": (d.get("license") or {}).get("spdx_id"),
        "last_push": d.get("pushed_at"),
        "created": d.get("created_at"),
        "archived": d.get("archived"),
        "fork": d.get("fork"),
        "homepage": d.get("homepage") or None,
        "topics": d.get("topics") or [],
    }


# arXiv asks for roughly one request every 3s; going faster earns a 429.
_ARXIV_MIN_INTERVAL = 3.1
_arxiv_last = 0.0


def _arxiv_throttle() -> None:
    global _arxiv_last
    wait = _ARXIV_MIN_INTERVAL - (time.monotonic() - _arxiv_last)
    if wait > 0:
        time.sleep(wait)
    _arxiv_last = time.monotonic()


def check_arxiv(url: str) -> dict:
    m = ARXIV_RE.search(url)
    if not m:
        return http_status(url)
    aid = m.group(1)

    # Preferred path: fetch the abs page we actually publish and read its
    # citation_* meta tags. This verifies the exact live URL and avoids the
    # export API, which rate-limits far more aggressively than its docs suggest.
    abs_url = f"https://arxiv.org/abs/{aid}"
    for attempt in range(3):
        _arxiv_throttle()
        try:
            with _request(abs_url, accept="text/html") as resp:
                html = resp.read().decode("utf-8", "replace")
            title = re.search(
                r'<meta\s+name="citation_title"\s+content="([^"]*)"', html
            )
            date = re.search(
                r'<meta\s+name="citation_date"\s+content="([^"]*)"', html
            )
            if title:
                d = (date.group(1) if date else "").replace("/", "-")
                return {
                    "ok": True,
                    "status": 200,
                    "kind": "arxiv",
                    "arxiv_id": aid,
                    "canonical_url": abs_url,
                    "upstream_title": re.sub(r"\s+", " ", title.group(1)).strip(),
                    "published": d or None,
                }
            break  # page loaded but no metadata; fall through to the API
        except urllib.error.HTTPError as e:
            if e.code in (429, 403) and attempt < 2:
                time.sleep(10 * (attempt + 1))
                continue
            break
        except Exception:  # noqa: BLE001
            break

    # Fallback: the Atom export API.
    api = f"http://export.arxiv.org/api/query?id_list={aid}"
    xml = None
    for attempt in range(3):
        _arxiv_throttle()
        try:
            with _request(api) as resp:
                xml = resp.read().decode("utf-8", "replace")
            break
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 2:
                time.sleep(15 * (attempt + 1))
                continue
            return {"ok": False, "status": e.code, "error": f"HTTP {e.code}"}
        except Exception as e:  # noqa: BLE001
            return {"ok": False, "status": None, "error": f"{type(e).__name__}: {e}"}
    if xml is None:
        return {"ok": False, "status": 429, "error": "arXiv rate limit after retries"}

    entries = re.findall(r"<entry>(.*?)</entry>", xml, re.S)
    if not entries:
        return {"ok": False, "status": 404, "error": "arXiv id not found"}
    body = entries[0]

    def tag(name: str):
        mm = re.search(rf"<{name}>(.*?)</{name}>", body, re.S)
        return re.sub(r"\s+", " ", mm.group(1)).strip() if mm else None

    return {
        "ok": True,
        "status": 200,
        "kind": "arxiv",
        "arxiv_id": aid,
        "canonical_url": f"https://arxiv.org/abs/{aid}",
        "upstream_title": tag("title"),
        "published": (tag("published") or "")[:10] or None,
        "updated": (tag("updated") or "")[:10] or None,
    }


def check_hf(url: str) -> dict:
    m = HF_RE.match(url)
    if not m:
        return http_status(url)
    prefix, rid = (m.group(1) or ""), m.group(2)
    kind = "datasets" if prefix.startswith("datasets") else (
        "spaces" if prefix.startswith("spaces") else "models"
    )
    api = f"https://huggingface.co/api/{kind}/{rid}"
    try:
        with _request(api) as resp:
            d = json.load(resp)
    except urllib.error.HTTPError as e:
        return {"ok": False, "status": e.code, "error": f"HTTP {e.code}"}
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "status": None, "error": f"{type(e).__name__}: {e}"}
    return {
        "ok": True,
        "status": 200,
        "kind": f"hf-{kind}",
        "canonical_url": f"https://huggingface.co/{prefix}{d.get('id', rid)}",
        "downloads": d.get("downloads"),
        "likes": d.get("likes"),
        "last_modified": (d.get("lastModified") or "")[:10] or None,
    }


def check_url(url: str) -> dict:
    url = url.strip()
    if not url:
        return {"ok": None, "error": "empty"}
    if GITHUB_RE.match(url):
        return check_github(url)
    if ARXIV_RE.search(url):
        return check_arxiv(url)
    if HF_RE.match(url):
        return check_hf(url)
    return http_status(url)


# --------------------------------------------------------------------------
# Driver
# --------------------------------------------------------------------------

def load_cache() -> dict:
    if CACHE.exists():
        try:
            return json.loads(CACHE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print("! cache corrupt, starting fresh", file=sys.stderr)
    return {}


def save_cache(cache: dict) -> None:
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(
        json.dumps(cache, indent=1, sort_keys=True, ensure_ascii=False), encoding="utf-8"
    )


def is_stale(rec: dict, days: int | None) -> bool:
    if days is None:
        return False
    ts = rec.get("checked_at")
    if not ts:
        return True
    try:
        when = datetime.fromisoformat(ts.replace("Z", "+00:00"))
    except ValueError:
        return True
    return datetime.now(timezone.utc) - when > timedelta(days=days)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--all", action="store_true", help="re-verify every URL")
    ap.add_argument("--stale", type=int, metavar="DAYS", help="re-verify entries older than DAYS")
    ap.add_argument("--only", metavar="SUBSTR", help="limit to ids/names containing SUBSTR")
    ap.add_argument("--sleep", type=float, default=0.35, help="delay between requests")
    args = ap.parse_args()

    if not ENTRIES.exists():
        print(f"error: {ENTRIES} not found", file=sys.stderr)
        return 1

    with ENTRIES.open(encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))

    cache = load_cache()
    todo: list[tuple[str, str, str]] = []  # (entry_id, field, url)

    for row in rows:
        eid = (row.get("id") or row.get("name") or "").strip()
        if args.only and args.only.lower() not in (
            eid + " " + (row.get("name") or "")
        ).lower():
            continue
        for field in URL_FIELDS:
            url = (row.get(field) or "").strip()
            if not url:
                continue
            rec = cache.get(url)
            if rec and not args.all and not is_stale(rec, args.stale):
                continue
            todo.append((eid, field, url))

    if not todo:
        print("nothing to verify - cache is current")
        return 0

    print(f"verifying {len(todo)} url(s)...")
    if not GH_TOKEN:
        gh_count = sum(1 for _, _, u in todo if GITHUB_RE.match(u))
        if gh_count > 50:
            print(
                f"  note: {gh_count} GitHub URLs but no GITHUB_TOKEN set; "
                "unauthenticated limit is 60 req/hr and you will be throttled.",
                file=sys.stderr,
            )

    failures, renames, ok = [], [], 0
    for i, (eid, field, url) in enumerate(todo, 1):
        res = check_url(url)
        res["checked_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
        res["entry_id"] = eid
        res["field"] = field
        cache[url] = res

        if res.get("ok") is True:
            ok += 1
            canon = res.get("canonical_url")
            if canon and canon.rstrip("/") != url.rstrip("/"):
                renames.append((eid, field, url, canon))
            mark = "OK "
        elif res.get("ok") is None:
            mark = "?? "
        else:
            failures.append((eid, field, url, res.get("error")))
            mark = "FAIL"
        print(f"  [{i}/{len(todo)}] {mark} {eid:<28} {url}")

        if i % 25 == 0:
            save_cache(cache)
        time.sleep(args.sleep)

    save_cache(cache)

    print(f"\n{ok} ok, {len(failures)} failed, {len(renames)} redirect/rename")
    if renames:
        print("\nCANONICAL URL CHANGED (update entries.csv):")
        for eid, field, old, new in renames:
            print(f"  {eid} [{field}]\n    {old}\n -> {new}")
    if failures:
        print("\nFAILED (do not publish these links):")
        for eid, field, url, err in failures:
            print(f"  {eid} [{field}] {url}  <- {err}")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
