from __future__ import annotations

import importlib.util
import json
import unittest
import tempfile
from pathlib import Path
from html.parser import HTMLParser
from collections import Counter
from unittest.mock import patch


MODULE_PATH = Path(__file__).with_name("validate.py")
SPEC = importlib.util.spec_from_file_location("foundation_validator", MODULE_PATH)
assert SPEC and SPEC.loader
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)
README_PATH = MODULE_PATH.parents[1] / "README.md"
README_TEXT = README_PATH.read_text(encoding="utf-8")


class ParsingTests(unittest.TestCase):
    def test_unknown_and_duplicate_axis_values_are_rejected(self):
        text = validator.DOMAIN_FILES[0].read_text(encoding="utf-8")
        variants = (
            text.replace('`SUPPORTED`', '`UNKNOWN_STATE`', 1),
            text.replace('- **State / 状态:** `SUPPORTED`',
                         '- **State / 状态:** `SUPPORTED`\n- **State / 状态:** `SUPPORTED`', 1),
        )
        for variant in variants:
            with self.subTest(variant=variant[:30]), tempfile.TemporaryDirectory() as directory:
                file = Path(directory) / "domain.md"
                file.write_text(variant, encoding="utf-8")
                with patch.object(validator, "DOMAIN_FILES", (file,)):
                    errors = validator.validate()
                self.assertTrue(any("canonical state value" in error for error in errors), errors)

    def test_claim_blocks_preserve_boundaries(self) -> None:
        text = "# T\n## AF-MEM-001 — A\nbody\n## AF-MEM-002 — B\nnext\n"
        blocks = validator.claim_blocks(text)
        self.assertEqual([claim_id for claim_id, _ in blocks], ["AF-MEM-001", "AF-MEM-002"])
        self.assertNotIn("AF-MEM-002", blocks[0][1])

    def test_registered_sources(self) -> None:
        text = "# Sources\n## S01 — One\n## S18 — Last\n"
        self.assertEqual(validator.registered_sources(text), {"S01", "S18"})

    def test_source_blocks_stop_at_non_source_level_two_heading(self) -> None:
        text = (
            "# Sources\n"
            "## S01 — One\n- Identifier: arXiv:1111.11111\n"
            "## S02 — Two\n- Identifier: arXiv:2222.22222\n"
            "## Annotation\nS01 revisited at https://arxiv.org/abs/1111.11111\n"
        )
        blocks = dict(validator.source_blocks(text))
        self.assertNotIn("1111.11111", blocks["S02"])

    def test_duplicate_source_id_rejected_for_same_or_distinct_identity(self) -> None:
        source_path = validator.FOUNDATION / "SOURCES.md"
        original = source_path.read_text(encoding="utf-8")
        blocks = validator.source_blocks(original)
        source_id, existing_block = max(blocks, key=lambda item: int(item[0][1:]))
        distinct_block = (
            f"## {source_id} — Synthetic duplicate ID control\n"
            "- Identifier: synthetic-test:duplicate-source-id\n"
            "- URL: https://example.invalid/synthetic-source\n"
        )
        self.assertEqual(sum(identifier == source_id for identifier, _ in blocks), 1)
        real_read_text = Path.read_text
        for extra in (existing_block, distinct_block):
            with self.subTest(extra=extra[:70]):
                mutated = original + "\n\n" + extra + "\n"

                def read_text(path, *args, **kwargs):
                    if path == source_path:
                        return mutated
                    return real_read_text(path, *args, **kwargs)

                with patch.object(Path, "read_text", read_text):
                    errors = validator.validate()
                self.assertIn(f"duplicate source IDs: ['{source_id}']", errors)

    def test_action_reference_parser(self) -> None:
        text = "steps:\n  - uses: actions/checkout@" + "a" * 40 + " # v6\n"
        self.assertEqual(validator.action_references(text), ["actions/checkout@" + "a" * 40])


class SchemaTests(unittest.TestCase):
    def test_schema_is_draft_2020_12_and_closed(self) -> None:
        schema = json.loads((validator.FOUNDATION / "claim.schema.json").read_text(encoding="utf-8"))
        self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
        self.assertFalse(schema["additionalProperties"])


class ProtectedPathTests(unittest.TestCase):
    def test_root_readme_is_denied_by_default(self) -> None:
        with patch.object(validator, "changed_paths", return_value={"README.md", "FOUNDATION/INDEX.md"}):
            errors = validator.validate("origin/main")
        self.assertIn("protected paths changed: ['README.md']", errors)

    def test_root_readme_is_allowed_only_when_explicit(self) -> None:
        with patch.object(validator, "changed_paths", return_value={"README.md", "FOUNDATION/INDEX.md"}):
            errors = validator.validate("origin/main", {"README.md"})
        self.assertFalse(any(error.startswith("protected paths changed") for error in errors))

    def test_root_readme_allowance_does_not_allow_other_protected_paths(self) -> None:
        changed = {"README.md", "index.html", "LICENSE", "docs/en/README.md", "docs/zh/README.md"}
        with patch.object(validator, "changed_paths", return_value=changed):
            errors = validator.validate("origin/main", {"README.md"})
        self.assertIn(
            "protected paths changed: ['LICENSE', 'docs/en/README.md', 'docs/zh/README.md', 'index.html']",
            errors,
        )

    def test_allowed_paths_normalize_slashes_but_remain_exact(self) -> None:
        changed = {"docs/en/README.md", "docs/zh/README.md"}
        with patch.object(validator, "changed_paths", return_value=changed):
            errors = validator.validate("origin/main", {"docs\\en\\README.md"})
        self.assertIn("protected paths changed: ['docs/zh/README.md']", errors)

    def test_foundation_only_change_passes_protected_gate(self) -> None:
        with patch.object(validator, "changed_paths", return_value={"FOUNDATION/INDEX.md"}):
            errors = validator.validate("origin/main")
        self.assertFalse(any(error.startswith("protected paths changed") for error in errors))

class ReadmeNarrativeTests(unittest.TestCase):
    def test_obsolete_guarantees_and_monthly_claims_are_absent(self) -> None:
        forbidden = (
            "fully deterministic",
            "deterministic behavioral guarantees",
            "guarantee convergence",
            "guarantees convergence",
            "inevitable convergence",
            "officially deployed",
            "theoretically immune",
            "monthly strategic blueprint",
            "this month, industry",
            "完全确定性",
            "确定性行为保证",
            "保证收敛",
            "必然稳定",
            "正式部署的 decdpo",
            "理论免疫",
            "月度理论防线",
            "本月业内",
        )
        lowered = README_TEXT.casefold()
        for phrase in forbidden:
            with self.subTest(phrase=phrase):
                self.assertNotIn(phrase.casefold(), lowered)

    def test_verified_core_links_follow_index_reading_order(self) -> None:
        paths = (
            "FOUNDATION/EVIDENCE.md",
            "FOUNDATION/SOURCES.md",
            "FOUNDATION/PROVENANCE.md",
            "FOUNDATION/ARCHITECTURE.md",
            "FOUNDATION/MEMORY.md",
            "FOUNDATION/TOOLS.md",
            "FOUNDATION/COLLABORATION.md",
        )
        positions = [README_TEXT.index(f"({path})") for path in paths]
        self.assertEqual(positions, sorted(positions))

    def test_bilingual_sections_share_evidence_and_status_axes(self) -> None:
        shared_tokens = (
            "E0_REPOSITORY_TEST",
            "E1_PRIMARY_STANDARD",
            "E2_PEER_REVIEWED",
            "E3_REPRODUCIBLE_PREPRINT",
            "E4_PREPRINT",
            "E5_BACKGROUND",
            "E6_UNVERIFIED",
            "DIRECT_REQUIREMENT",
            "DESIGN_ANALOGY",
            "CANDIDATE_MECHANISM",
            "COUNTEREVIDENCE",
            "OUT_OF_SCOPE",
            "NOT_IMPLEMENTED",
            "REFERENCE_ONLY",
            "PARTIAL_PROTOTYPE",
            "IMPLEMENTED",
            "NOT_TESTED",
            "STATIC_CHECKED",
            "EXPERIMENTALLY_TESTED",
            "REPRODUCED",
            "EXTERNALLY_REVIEWED",
        )
        for token in shared_tokens:
            with self.subTest(token=token):
                self.assertIn(token, README_TEXT)
        level_two_headings = [
            line for line in README_TEXT.splitlines() if line.startswith("## ")
        ]
        self.assertTrue(level_two_headings)
        for heading in level_two_headings:
            with self.subTest(heading=heading):
                self.assertIn(" / ", heading)


class EvidenceReaderParser(HTMLParser):
    """Inspect static schema projections independently of scientific validation."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.axes = {}
        self.current = None
        self.code = None
        self.ids = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "a" and "href" in a:
            self.links.append(a["href"])
        if tag == "details" and "af-axis" in a.get("class", "").split():
            key = a.get("data-evidence-axis")
            if not key or key in self.axes:
                raise ValueError("missing or duplicate evidence axis")
            self.current = {"values": [], "summaries": 0, "figures": 0, "languages": set()}
            self.axes[key] = self.current
        if self.current is not None:
            if tag == "summary":
                self.current["summaries"] += 1
            if tag == "svg" and a.get("aria-hidden") == "true":
                self.current["figures"] += 1
            if a.get("lang") in {"en", "zh"}:
                self.current["languages"].add(a["lang"])
            if tag == "code":
                self.code = []

    def handle_data(self, data):
        if self.code is not None:
            self.code.append(data)

    def handle_endtag(self, tag):
        if tag == "code" and self.code is not None:
            self.current["values"].append("".join(self.code).strip())
            self.code = None
        if tag == "details":
            self.current = None


class PagesReaderTests(unittest.TestCase):
    def test_five_independent_evidence_axes(self):
        root = MODULE_PATH.parents[1]
        page = (root / "index.html").read_text(encoding="utf-8")
        schema = json.loads(MODULE_PATH.with_name("claim.schema.json").read_text(encoding="utf-8"))
        keys = ("state", "evidence", "mapping", "implementation", "validation")
        parsed = EvidenceReaderParser()
        parsed.feed(page)
        parsed.close()
        self.assertEqual(set(parsed.axes), set(keys))
        self.assertFalse([item for item, count in Counter(parsed.ids).items() if count > 1])
        for key in keys:
            axis = parsed.axes[key]
            self.assertEqual(axis["values"], schema["properties"][key]["enum"], key)
            self.assertEqual(axis["summaries"], 1)
            self.assertEqual(axis["figures"], 1)
            self.assertEqual(axis["languages"], {"en", "zh"})
        self.assertIn("evidence-contract", parsed.ids)
        self.assertIn("#evidence-contract", parsed.links)
        for path in ("EVIDENCE.md", "claim.schema.json"):
            self.assertIn(f"https://github.com/lostlight530/agent-foundations/blob/main/FOUNDATION/{path}", parsed.links)
        self.assertNotIn("\u3002", page)
        self.assertIn("https://lostlight530.github.io/agent-foundations/#evidence-contract", README_TEXT)
        self.assertIn("native disclosure controls", (root / "docs/PAGES_MAINTENANCE.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()

