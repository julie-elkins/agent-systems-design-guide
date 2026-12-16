import json
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))
import discover_paper_candidates as candidates  # noqa: E402


ARXIV_XML = """<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <entry>
    <id>https://arxiv.org/abs/2612.12345</id>
    <published>2026-12-12T00:00:00Z</published>
    <title>Reliable evaluation of tool-using agents</title>
    <author><name>Example Author</name></author>
  </entry>
</feed>
"""

OPENALEX_JSON = json.dumps(
    {
        "results": [
            {
                "id": "https://openalex.org/W123",
                "title": "Reliable evaluation of tool-using agents",
                "publication_date": "2026-12-12",
                "doi": "https://doi.org/10.1234/example",
                "primary_location": {
                    "landing_page_url": "https://doi.org/10.1234/example"
                },
                "authorships": [
                    {"author": {"display_name": "Example Author"}}
                ],
            },
            {
                "id": "https://openalex.org/W456",
                "title": "Human review gates for AI systems",
                "publication_date": "2026-11-01",
                "doi": None,
                "primary_location": {
                    "landing_page_url": "https://openalex.org/W456"
                },
                "authorships": [],
            },
        ]
    }
).encode()


class PaperCandidateTests(unittest.TestCase):
    def test_parsers_keep_metadata_and_do_not_copy_abstracts(self):
        cutoff = datetime(2026, 1, 1, tzinfo=timezone.utc)
        arxiv = candidates._parse_arxiv(
            ARXIV_XML.encode(), "agent evaluation", cutoff
        )
        openalex = candidates._parse_openalex(
            OPENALEX_JSON,
            "agent evaluation",
            cutoff,
            datetime(2026, 12, 16, tzinfo=timezone.utc),
        )

        self.assertEqual(
            arxiv[0]["title"], "Reliable evaluation of tool-using agents"
        )
        self.assertNotIn("abstract", arxiv[0])
        self.assertNotIn("abstract", openalex[0])
        self.assertEqual(openalex[1]["source"], "OpenAlex")

    def test_openalex_future_records_are_not_candidates(self):
        future_payload = json.dumps(
            {
                "results": [
                    {
                        "id": "https://openalex.org/W999",
                        "title": "Future-dated paper",
                        "publication_date": "2027-01-01",
                        "doi": None,
                        "primary_location": {
                            "landing_page_url": "https://openalex.org/W999"
                        },
                        "authorships": [],
                    }
                ]
            }
        ).encode()
        result = candidates._parse_openalex(
            future_payload,
            "agent evaluation",
            datetime(2026, 1, 1, tzinfo=timezone.utc),
            datetime(2026, 12, 16, tzinfo=timezone.utc),
        )
        self.assertEqual(result, [])

    def test_deduplication_merges_sources_and_queries(self):
        arxiv = candidates._parse_arxiv(
            ARXIV_XML.encode(),
            "agent evaluation",
            datetime(2026, 1, 1, tzinfo=timezone.utc),
        )
        openalex = candidates._parse_openalex(OPENALEX_JSON, "LLM evaluation")
        deduped = candidates._deduplicate(arxiv + openalex)

        match = next(
            item
            for item in deduped
            if item["title"].startswith("Reliable")
        )
        self.assertEqual(match["source"], "arXiv + OpenAlex")
        self.assertIn("agent evaluation", match["query"])
        self.assertIn("LLM evaluation", match["query"])

    def test_run_writes_bounded_human_review_outputs(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            responses = [ARXIV_XML.encode(), OPENALEX_JSON] * len(
                candidates.QUERIES
            )
            with patch.object(candidates, "_fetch", side_effect=responses):
                result = candidates.run(
                    root / "snapshot.json",
                    root / "review.md",
                    now=datetime(2026, 12, 16, tzinfo=timezone.utc),
                )

            self.assertEqual(result, 0)
            snapshot = json.loads((root / "snapshot.json").read_text())
            review = (root / "review.md").read_text()
            self.assertLessEqual(
                len(snapshot["candidates"]), candidates.MAX_CANDIDATES
            )
            self.assertEqual(snapshot["scope"], "metadata_only")
            self.assertIn("Human review checklist", review)
            self.assertIn(
                "does not update the public Research tab", review
            )


if __name__ == "__main__":
    unittest.main()
