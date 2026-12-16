#!/usr/bin/env python3
"""Discover paper metadata for a human-reviewed research candidate inbox.

This script deliberately records metadata only. It does not copy abstracts,
rank papers with a model, or modify a public course or research page.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen


SCHEMA_VERSION = 1
USER_AGENT = "julie-elkins-paper-candidate-review/1.0"
MAX_RESULTS_PER_QUERY = 8
MAX_CANDIDATES = 24
QUERIES = (
    "LLM evaluation",
    "agent evaluation",
    "evaluator reliability",
    "AI information seeking",
    "rubric evaluation",
    "AI agent safety",
)
ARXIV_API = "https://export.arxiv.org/api/query"
OPENALEX_API = "https://api.openalex.org/works"
ATOM_NS = {"atom": "http://www.w3.org/2005/Atom"}


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--snapshot",
        type=Path,
        default=Path("reports/paper-candidate-snapshot.json"),
    )
    parser.add_argument(
        "--review",
        type=Path,
        default=Path("reports/paper-candidate-review.md"),
    )
    parser.add_argument("--days", type=int, default=180)
    return parser.parse_args()


def _fetch(url: str) -> bytes:
    request = Request(url, headers={"User-Agent": USER_AGENT})
    with urlopen(request, timeout=30) as response:
        return response.read()


def _normalize_title(title: str) -> str:
    return re.sub(r"\s+", " ", title).strip()


def _date_or_none(value: str | None) -> str | None:
    if not value:
        return None
    return value[:10]


def _candidate_key(candidate: dict[str, object]) -> str:
    doi = str(candidate.get("doi") or "").lower().strip()
    if doi:
        return f"doi:{doi}"
    arxiv_id = str(candidate.get("arxiv_id") or "").lower().strip()
    if arxiv_id:
        return f"arxiv:{arxiv_id}"
    title = re.sub(r"[^a-z0-9]+", " ", str(candidate["title"]).lower()).strip()
    return f"title:{title}"


def _title_key(candidate: dict[str, object]) -> str:
    title = re.sub(r"[^a-z0-9]+", " ", str(candidate["title"]).lower()).strip()
    return f"title:{title}"


def _arxiv_url(query: str) -> str:
    params = {
        "search_query": f'ti:"{query}" OR abs:"{query}"',
        "start": "0",
        "max_results": str(MAX_RESULTS_PER_QUERY),
        "sortBy": "submittedDate",
        "sortOrder": "descending",
    }
    return f"{ARXIV_API}?{urlencode(params)}"


def _parse_arxiv(body: bytes, query: str, cutoff: datetime) -> list[dict[str, object]]:
    root = ET.fromstring(body)
    candidates: list[dict[str, object]] = []
    for entry in root.findall("atom:entry", ATOM_NS):
        title = _normalize_title(entry.findtext("atom:title", default="", namespaces=ATOM_NS))
        published = entry.findtext("atom:published", default="", namespaces=ATOM_NS)
        if not title or not published:
            continue
        published_dt = datetime.fromisoformat(published.replace("Z", "+00:00"))
        if published_dt < cutoff:
            continue
        entry_url = (
            entry.findtext("atom:id", default="", namespaces=ATOM_NS)
            .strip()
            .replace("http://", "https://", 1)
        )
        authors = [
            author.findtext("atom:name", default="", namespaces=ATOM_NS).strip()
            for author in entry.findall("atom:author", ATOM_NS)
        ]
        candidates.append(
            {
                "title": title,
                "authors": [author for author in authors if author][:5],
                "published": published_dt.date().isoformat(),
                "url": entry_url,
                "arxiv_id": entry_url.rsplit("/", 1)[-1],
                "doi": None,
                "source": "arXiv",
                "query": query,
                "status": "candidate_needs_review",
            }
        )
    return candidates


def _openalex_url(query: str, days: int, now: datetime) -> str:
    params = {
        "search": query,
        "filter": f"from_publication_date:{(now - timedelta(days=days)).date().isoformat()}",
        "per-page": str(MAX_RESULTS_PER_QUERY),
        "sort": "publication_date:desc",
    }
    return f"{OPENALEX_API}?{urlencode(params)}"


def _parse_openalex(
    body: bytes,
    query: str,
    cutoff: datetime | None = None,
    upper_bound: datetime | None = None,
) -> list[dict[str, object]]:
    payload = json.loads(body)
    candidates: list[dict[str, object]] = []
    for work in payload.get("results", []):
        title = _normalize_title(str(work.get("title") or ""))
        if not title:
            continue
        publication_date = _date_or_none(work.get("publication_date"))
        if publication_date and cutoff and publication_date < cutoff.date().isoformat():
            continue
        if publication_date and upper_bound and publication_date > upper_bound.date().isoformat():
            continue
        primary_location = work.get("primary_location") or {}
        landing_page = primary_location.get("landing_page_url")
        doi = str(work.get("doi") or "").replace("https://doi.org/", "") or None
        url = landing_page or (f"https://doi.org/{doi}" if doi else work.get("id"))
        if not url:
            continue
        authors = [
            str((authorship.get("author") or {}).get("display_name") or "")
            for authorship in work.get("authorships", [])
        ]
        candidates.append(
            {
                "title": title,
                "authors": [author for author in authors if author][:5],
                "published": publication_date,
                "url": url,
                "arxiv_id": None,
                "doi": doi,
                "source": "OpenAlex",
                "query": query,
                "status": "candidate_needs_review",
            }
        )
    return candidates


def _deduplicate(candidates: list[dict[str, object]]) -> list[dict[str, object]]:
    by_key: dict[str, dict[str, object]] = {}
    aliases: dict[str, dict[str, object]] = {}
    for candidate in candidates:
        keys = {_candidate_key(candidate), _title_key(candidate)}
        if candidate.get("doi"):
            keys.add(f"doi:{str(candidate['doi']).lower().strip()}")
        if candidate.get("arxiv_id"):
            keys.add(f"arxiv:{str(candidate['arxiv_id']).lower().strip()}")
        existing = next((aliases.get(key) for key in keys if key in aliases), None)
        if existing is None:
            by_key[_candidate_key(candidate)] = candidate
            for key in keys:
                aliases[key] = candidate
            continue
        queries = sorted({str(existing["query"]), str(candidate["query"])})
        existing["query"] = "; ".join(queries)
        if existing["source"] != candidate["source"]:
            existing["source"] = "arXiv + OpenAlex"
        for key in keys:
            aliases[key] = existing
    return sorted(
        by_key.values(),
        key=lambda item: (str(item.get("published") or ""), str(item["title"])),
        reverse=True,
    )[:MAX_CANDIDATES]


def _load_snapshot(path: Path) -> dict[str, object] | None:
    if not path.exists():
        return None
    return json.loads(path.read_text())


def _candidate_fingerprint(candidate: dict[str, object]) -> str:
    material = json.dumps(candidate, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(material.encode("utf-8")).hexdigest()


def _changes(
    previous: dict[str, dict[str, object]],
    current: list[dict[str, object]],
) -> list[str]:
    changes: list[str] = []
    seen: set[str] = set()
    for candidate in current:
        key = _candidate_key(candidate)
        seen.add(key)
        old = previous.get(key)
        if old is None:
            changes.append(f"New paper candidate: {candidate['title']}")
        elif _candidate_fingerprint(old) != _candidate_fingerprint(candidate):
            changes.append(f"Changed paper metadata: {candidate['title']}")
    for key in sorted(set(previous) - seen):
        changes.append(f"Candidate left the bounded window: {previous[key]['title']}")
    return changes


def _write_outputs(
    snapshot_path: Path,
    review_path: Path,
    candidates: list[dict[str, object]],
    changes: list[str],
    status: str,
    queries: tuple[str, ...],
) -> None:
    observed_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    snapshot = {
        "schema_version": SCHEMA_VERSION,
        "observed_at": observed_at,
        "scope": "metadata_only",
        "queries": list(queries),
        "candidates": candidates,
    }
    snapshot_path.parent.mkdir(parents=True, exist_ok=True)
    review_path.parent.mkdir(parents=True, exist_ok=True)
    snapshot_path.write_text(json.dumps(snapshot, indent=2, sort_keys=True) + "\n")

    lines = [
        "# Paper candidate review",
        "",
        f"- Observed: {observed_at}",
        f"- Status: {status}",
        "- Scope: metadata only; titles, authors, dates, identifiers, and links are recorded.",
        "- Sources: fixed arXiv and OpenAlex searches; results are deduplicated and bounded.",
        "- Publication rule: this report proposes review work; it does not update the public Research tab.",
        "",
        "## Observed changes",
        "",
    ]
    lines.extend(f"- {change}" for change in changes)
    lines.extend(
        [
            "",
            "## Candidate papers",
            "",
            "| Title | Published | Source | Query | Link | Status |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
    )
    for candidate in candidates:
        title = str(candidate["title"]).replace("|", "\\|")
        lines.append(
            f"| {title} | {candidate.get('published') or 'unknown'} | "
            f"{candidate['source']} | {candidate['query']} | "
            f"{candidate['url']} | {candidate['status']} |"
        )
    lines.extend(
        [
            "",
            "## Human review checklist",
            "",
            "- [ ] Confirm the paper identity, authorship, date, and primary landing page.",
            "- [ ] Read the paper or publisher record; do not rely on the title or search match.",
            "- [ ] Check scope, method, data, limitations, and whether the result transfers to the intended decision.",
            "- [ ] Decide: adopt, watch, no change, or needs review.",
            "- [ ] If adopted, update the owning course, lab, design guide, or Research tab manually.",
            "",
            "This report is a candidate inbox. It is not a literature review, quality ranking, or publication approval.",
            "",
        ]
    )
    review_path.write_text("\n".join(lines))


def run(
    snapshot_path: Path,
    review_path: Path,
    days: int = 180,
    now: datetime | None = None,
) -> int:
    observed_now = now or datetime.now(timezone.utc)
    cutoff = observed_now - timedelta(days=days)
    candidates: list[dict[str, object]] = []
    for query in QUERIES:
        candidates.extend(_parse_arxiv(_fetch(_arxiv_url(query)), query, cutoff))
        candidates.extend(
            _parse_openalex(
                _fetch(_openalex_url(query, days, observed_now)),
                query,
                cutoff,
                observed_now,
            )
        )
    current = _deduplicate(candidates)
    previous_snapshot = _load_snapshot(snapshot_path)
    previous = {
        _candidate_key(candidate): candidate
        for candidate in (previous_snapshot or {}).get("candidates", [])
    }
    changes = _changes(previous, current)
    if not changes:
        print("NO_CHANGE")
        return 0
    status = "baseline_created" if previous_snapshot is None else "changed"
    _write_outputs(snapshot_path, review_path, current, changes, status, QUERIES)
    print(f"CHANGED {status}: {len(changes)} observation(s), {len(current)} candidate(s)")
    return 0


def main() -> int:
    args = _parse_args()
    try:
        return run(args.snapshot, args.review, args.days)
    except Exception as exc:  # noqa: BLE001 - scheduled failures must be explicit
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
