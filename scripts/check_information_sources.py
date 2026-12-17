#!/usr/bin/env python3
"""Compare metadata from public research and product-change sources."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urldefrag, urljoin, urlparse
from urllib.request import Request, urlopen


SCHEMA_VERSION = 1
USER_AGENT = "julie-elkins-research-review/1.1"
SOURCE_URLS = (
    "https://bdlund.github.io/ai-information-seeking/",
    "https://bdlund.github.io/ai-information-seeking/reading-list.html",
    "https://bdlund.github.io/ai-information-seeking/research.html",
    "https://claude.com/changelog",
    "https://github.com/sebkrier/intelligence-as-a-resource",
    "https://github.com/kgkazakos/twin-litmus",
    "https://arxiv.org/abs/2612.02442",
    "https://cs329z.stanford.edu/index.html",
    "https://ericmjl.github.io/blog/2026/10/14/agent-assisted-data-science-with-marimo/",
)
TRACKED_HOSTS = {
    "bdlund.github.io",
    "anthropic.com",
    "claude.com",
    "docs.anthropic.com",
    "doi.org",
    "arxiv.org",
    "openalex.org",
    "github.com",
    "stanford.edu",
    "ericmjl.github.io",
}
# The changelog is rendered dynamically, so its page hash can change without
# a meaningful source update. Use stable metadata for that source; retain
# content-hash comparison for the research site.
CONTENT_HASHED_HOSTS = {"bdlund.github.io", "ericmjl.github.io"}
LAST_UPDATED_PATTERN = re.compile(
    r"last updated\s+([0-9]{4}-[0-9]{2}-[0-9]{2})",
    re.IGNORECASE,
)


class MetadataParser(HTMLParser):
    """Extract only bounded metadata, never page body content."""

    def __init__(self) -> None:
        super().__init__()
        self.title_parts: list[str] = []
        self.text_parts: list[str] = []
        self.links: set[str] = set()
        self._in_title = False
        self._ignored_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in {"script", "style", "noscript"}:
            self._ignored_depth += 1
        if tag == "title":
            self._in_title = True
        if tag == "a":
            href = dict(attrs).get("href")
            if href and not href.startswith(("#", "mailto:", "javascript:")):
                self.links.add(href)

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False
        if tag in {"script", "style", "noscript"} and self._ignored_depth:
            self._ignored_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._ignored_depth:
            return
        normalized = " ".join(data.split())
        if not normalized:
            return
        self.text_parts.append(normalized)
        if self._in_title:
            self.title_parts.append(normalized)


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--snapshot",
        type=Path,
        default=Path("reports/information-source-snapshot.json"),
    )
    parser.add_argument(
        "--review",
        type=Path,
        default=Path("reports/information-source-review.md"),
    )
    return parser.parse_args()


def _fetch(url: str) -> bytes:
    request = Request(url, headers={"User-Agent": USER_AGENT})
    with urlopen(request, timeout=30) as response:
        return response.read()


def _tracked_links(base_url: str, links: set[str]) -> list[str]:
    tracked: set[str] = set()
    for link in links:
        absolute, _fragment = urldefrag(urljoin(base_url, link))
        parsed = urlparse(absolute)
        if parsed.scheme not in {"http", "https"}:
            continue
        if parsed.hostname in TRACKED_HOSTS:
            tracked.add(absolute)
    return sorted(tracked)


def _summarize(url: str, body: bytes) -> dict[str, object]:
    parser = MetadataParser()
    parser.feed(body.decode("utf-8", errors="replace"))
    text = " ".join(parser.text_parts)
    updated_match = LAST_UPDATED_PATTERN.search(text)
    tracked_links = _tracked_links(url, parser.links)
    return {
        "url": url,
        "title": " ".join(parser.title_parts),
        "content_sha256": hashlib.sha256(body).hexdigest(),
        "last_updated": updated_match.group(1) if updated_match else None,
        "tracked_link_count": len(tracked_links),
        "tracked_links": tracked_links,
    }


def _load_snapshot(path: Path) -> dict[str, object] | None:
    if not path.exists():
        return None
    return json.loads(path.read_text())


def _snapshot_sources(snapshot: dict[str, object] | None) -> dict[str, dict[str, object]]:
    if not snapshot:
        return {}
    return {
        str(source["url"]): source
        for source in snapshot.get("sources", [])
    }


def _changes(
    previous: dict[str, dict[str, object]],
    current: list[dict[str, object]],
) -> list[str]:
    changes: list[str] = []
    for source in current:
        url = str(source["url"])
        old = previous.get(url)
        if old is None:
            changes.append(f"New source page observed: {url}")
            continue
        fields = ["title", "last_updated", "tracked_links"]
        if urlparse(url).hostname in CONTENT_HASHED_HOSTS:
            fields.insert(1, "content_sha256")
        changed_fields = [
            field for field in fields if old.get(field) != source.get(field)
        ]
        if changed_fields:
            changes.append(
                f"Changed {url} ({', '.join(changed_fields)})."
            )
    for url in sorted(set(previous) - {str(source["url"]) for source in current}):
        changes.append(f"Source page no longer observed: {url}")
    return changes


def _write_outputs(
    snapshot_path: Path,
    review_path: Path,
    sources: list[dict[str, object]],
    changes: list[str],
    status: str,
) -> None:
    observed_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    snapshot = {
        "schema_version": SCHEMA_VERSION,
        "observed_at": observed_at,
        "sources": sources,
    }
    snapshot_path.parent.mkdir(parents=True, exist_ok=True)
    review_path.parent.mkdir(parents=True, exist_ok=True)
    snapshot_path.write_text(json.dumps(snapshot, indent=2, sort_keys=True) + "\n")

    lines = [
        "# Weekly information source review",
        "",
        f"- Observed: `{observed_at}`",
        f"- Status: `{status}`",
        "- Scope: metadata only; page text and article content are not copied.",
        "- Comparison: content hashes are used for the stable research pages; "
        "the dynamic changelog is compared by title, update date, and tracked links.",
        "",
        "## Observed changes",
        "",
    ]
    lines.extend(f"- {change}" for change in changes)
    lines.extend(
        [
            "",
            "## Source metadata",
            "",
            "| Source | Title | Last updated | Tracked links |",
            "| --- | --- | --- | ---: |",
        ]
    )
    for source in sources:
        lines.append(
            f"| {source['url']} | {source['title']} | "
            f"{source['last_updated'] or 'not exposed'} | "
            f"{source['tracked_link_count']} |"
        )
    lines.extend(
        [
            "",
            "## Human review checklist",
            "",
            "- [ ] Confirm the source scope and freshness.",
            "- [ ] Check whether any claim is supported by the source.",
            "- [ ] Check for contradictions or missing evidence.",
            "- [ ] Decide: adopt, watch, no change, or needs review.",
            "- [ ] If material changes, update the owning repository rather than this report alone.",
            "",
            "This report proposes review work. It does not authorize an automatic "
            "course, lab, design-guide, or production change.",
            "",
        ]
    )
    review_path.write_text("\n".join(lines))


def run(snapshot_path: Path, review_path: Path) -> int:
    current = [_summarize(url, _fetch(url)) for url in SOURCE_URLS]
    previous_snapshot = _load_snapshot(snapshot_path)
    previous = _snapshot_sources(previous_snapshot)
    changes = _changes(previous, current)
    if not changes:
        print("NO_CHANGE")
        return 0

    status = "baseline_created" if previous_snapshot is None else "changed"
    _write_outputs(snapshot_path, review_path, current, changes, status)
    print(f"CHANGED {status}: {len(changes)} observation(s)")
    return 0


def main() -> int:
    args = _parse_args()
    try:
        return run(args.snapshot, args.review)
    except Exception as exc:  # noqa: BLE001 - make scheduled failures explicit
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
