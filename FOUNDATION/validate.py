#!/usr/bin/env python3
"""Deterministic documentary contract checks for the Agent Foundations verified core."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[1]
FOUNDATION = ROOT / "FOUNDATION"

DOMAIN_FILES = (
    FOUNDATION / "ARCHITECTURE.md",
    FOUNDATION / "COLLABORATION.md",
    FOUNDATION / "MEMORY.md",
    FOUNDATION / "TOOLS.md",
)

REQUIRED_FILES = (
    FOUNDATION / "INDEX.md",
    FOUNDATION / "EVIDENCE.md",
    FOUNDATION / "SOURCES.md",
    FOUNDATION / "PROVENANCE.md",
    FOUNDATION / "claim.schema.json",
    FOUNDATION / "validate.py",
    FOUNDATION / "test_contract.py",
    *DOMAIN_FILES,
)

PROTECTED_PATHS = {
    "README.md",
    "index.html",
    "LICENSE",
    "docs/en/README.md",
    "docs/zh/README.md",
}

CLAIM_HEADING_RE = re.compile(r"^## (AF-(?:ARCH|COLLAB|MEM|TOOL)-\d{3})\b", re.MULTILINE)
SOURCE_HEADING_RE = re.compile(r"^## (S\d{2})\b", re.MULTILINE)
LEVEL_TWO_HEADING_RE = re.compile(r"^##\s+", re.MULTILINE)
SOURCE_REF_RE = re.compile(r"\bS\d{2}\b")
SOURCE_IDENTIFIER_RE = re.compile(r"^\s*-\s*Identifier:\s*(.+?)\s*$", re.MULTILINE)
SOURCE_URL_RE = re.compile(r"^\s*-\s*URL:\s*(\S+)\s*$", re.MULTILINE)
ARXIV_ID_RE = re.compile(r"(?:arxiv:|arxiv\.org/abs/)(\d{4}\.\d{4,5})(?:v\d+)?", re.IGNORECASE)
USES_RE = re.compile(r"^\s*-?\s*uses:\s*([^\s#]+)", re.MULTILINE)
FULL_SHA_RE = re.compile(r"^[^@\s]+@[0-9a-f]{40}$")

REQUIRED_METADATA = (
    "State / 状态:",
    "Evidence / 证据:",
    "Mapping / 映射:",
    "Implementation / 实现:",
    "Validation / 验证:",
    "Sources / 来源:",
    "Scope and limits / 范围与局限:",
)

FORBIDDEN_PHRASES = (
    "absolutely safe",
    "fully immune",
    "inevitably convergent",
    "zero hallucination",
    "100% mathematical immunity",
    "绝对安全",
    "完全免疫",
    "零幻觉",
    "必然收敛",
)


def claim_blocks(text: str) -> list[tuple[str, str]]:
    matches = list(CLAIM_HEADING_RE.finditer(text))
    blocks: list[tuple[str, str]] = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        blocks.append((match.group(1), text[match.start():end]))
    return blocks


def source_blocks(text: str) -> list[tuple[str, str]]:
    matches = list(SOURCE_HEADING_RE.finditer(text))
    blocks: list[tuple[str, str]] = []
    for match in matches:
        next_heading = LEVEL_TWO_HEADING_RE.search(text, match.end())
        end = next_heading.start() if next_heading else len(text)
        blocks.append((match.group(1), text[match.start():end]))
    return blocks


def registered_sources(text: str) -> set[str]:
    return set(SOURCE_HEADING_RE.findall(text))


def _normalized_url(url: str) -> str:
    parsed = urlsplit(url.strip())
    path = parsed.path.rstrip("/") or "/"
    return urlunsplit((parsed.scheme.casefold(), parsed.netloc.casefold(), path, parsed.query, ""))


def canonical_source_keys(block: str) -> set[str]:
    """Return stable documentary identity keys for one source block.

    arXiv versions collapse to the base paper ID so a later vN or daily revisit cannot be
    re-registered under a second Sxx identifier. Non-arXiv sources fall back to normalized
    Identifier and URL surfaces.
    """
    keys: set[str] = set()

    arxiv_matches = {match.casefold() for match in ARXIV_ID_RE.findall(block)}
    if arxiv_matches:
        return {f"arxiv:{identifier}" for identifier in arxiv_matches}

    for identifier in SOURCE_IDENTIFIER_RE.findall(block):
        value = identifier.strip().casefold()
        if value:
            keys.add(f"identifier:{value}")

    for url in SOURCE_URL_RE.findall(block):
        keys.add(f"url:{_normalized_url(url)}")

    return keys


def action_references(text: str) -> list[str]:
    return USES_RE.findall(text)


def changed_paths(base_ref: str) -> set[str]:
    result = subprocess.run(
        ["git", "diff", "--name-only", f"{base_ref}...HEAD"],
        cwd=ROOT,
        check=False,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or "git diff failed")
    return {line.strip().replace("\\", "/") for line in result.stdout.splitlines() if line.strip()}


def validate(base_ref: str | None = None, allowed_protected: set[str] | None = None) -> list[str]:
    errors: list[str] = []
    axis_enums: dict[str, list[str]] = {}

    for path in REQUIRED_FILES:
        if not path.is_file():
            errors.append(f"missing required file: {path.relative_to(ROOT).as_posix()}")

    schema_path = FOUNDATION / "claim.schema.json"
    if schema_path.is_file():
        try:
            schema = json.loads(schema_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"invalid claim schema JSON: {exc}")
        else:
            properties = schema.get("properties", {})
            for field in ("state", "evidence", "mapping", "implementation", "validation"):
                values = properties.get(field, {}).get("enum")
                if not isinstance(values, list) or not values or not all(isinstance(v, str) for v in values):
                    errors.append(f"claim schema requires a non-empty vocabulary for {field}")
                else:
                    axis_enums[field] = values
            if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
                errors.append("claim schema must declare Draft 2020-12")
            if schema.get("additionalProperties") is not False:
                errors.append("claim schema must reject unknown top-level properties")

    source_path = FOUNDATION / "SOURCES.md"
    source_text = source_path.read_text(encoding="utf-8") if source_path.is_file() else ""
    sources = registered_sources(source_text)
    blocks = source_blocks(source_text)

    duplicate_source_ids = sorted(source_id for source_id, count in Counter(source_id for source_id, _ in blocks).items() if count > 1)
    if duplicate_source_ids:
        errors.append(f"duplicate source IDs: {duplicate_source_ids}")

    if sources:
        numeric_ids = sorted(int(source_id[1:]) for source_id in sources)
        expected_ids = list(range(1, numeric_ids[-1] + 1))
        if numeric_ids != expected_ids:
            errors.append(
                "source registry IDs must form one contiguous range from S01 through "
                f"S{numeric_ids[-1]:02d}"
            )

    source_key_owners: dict[str, list[str]] = defaultdict(list)
    for source_id, block in blocks:
        keys = canonical_source_keys(block)
        if not keys:
            errors.append(f"{source_id} has no canonical Identifier or URL identity")
            continue
        for key in keys:
            source_key_owners[key].append(source_id)

    duplicate_identities = {
        key: sorted(set(owners))
        for key, owners in source_key_owners.items()
        if len(set(owners)) > 1
    }
    if duplicate_identities:
        for key, owners in sorted(duplicate_identities.items()):
            errors.append(f"duplicate canonical source identity {key}: {owners}")

    all_claim_ids: list[str] = []
    for path in DOMAIN_FILES:
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        claim_parts = claim_blocks(text)
        if not claim_parts:
            errors.append(f"no claim blocks in {path.relative_to(ROOT).as_posix()}")
            continue
        for claim_id, block in claim_parts:
            all_claim_ids.append(claim_id)
            for label in REQUIRED_METADATA:
                if label not in block:
                    errors.append(f"{claim_id} missing metadata: {label}")
            for label, field in zip(REQUIRED_METADATA[:5], ("state", "evidence", "mapping", "implementation", "validation")):
                matches = re.findall(r"^\s*-\s*\*\*" + re.escape(label) + r"\*\*\s*`([^`]+)`\s*$", block, re.MULTILINE)
                if len(matches) != 1 or matches[0] not in axis_enums.get(field, []):
                    errors.append(f"{claim_id} requires exactly one canonical {field} value")
            referenced = set(SOURCE_REF_RE.findall(block))
            missing = referenced - sources
            if missing:
                errors.append(f"{claim_id} references unregistered sources: {sorted(missing)}")
            if not referenced:
                errors.append(f"{claim_id} has no registered source")
            lowered = block.casefold()
            found = [phrase for phrase in FORBIDDEN_PHRASES if phrase.casefold() in lowered]
            if found:
                errors.append(f"{claim_id} contains unscoped absolute language: {found}")

    duplicates = sorted(claim_id for claim_id, count in Counter(all_claim_ids).items() if count > 1)
    if duplicates:
        errors.append(f"duplicate Claim IDs: {duplicates}")

    workflow_dir = ROOT / ".github" / "workflows"
    if not workflow_dir.is_dir():
        errors.append("missing .github/workflows")
    else:
        for path in sorted(workflow_dir.glob("*.y*ml")):
            for reference in action_references(path.read_text(encoding="utf-8")):
                if reference.startswith("./"):
                    continue
                if not FULL_SHA_RE.fullmatch(reference):
                    errors.append(
                        f"action not pinned to a full SHA in {path.relative_to(ROOT).as_posix()}: {reference}"
                    )

    if base_ref:
        try:
            changed = changed_paths(base_ref)
        except RuntimeError as exc:
            errors.append(f"unable to inspect protected paths: {exc}")
        else:
            allowed = {path.replace("\\", "/") for path in (allowed_protected or set())}
            violations = sorted((changed & PROTECTED_PATHS) - allowed)
            if violations:
                errors.append(f"protected paths changed: {violations}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-ref", help="base Git ref used to enforce protected paths")
    parser.add_argument(
        "--allow-protected",
        action="append",
        default=[],
        metavar="PATH",
        help="exact protected path permitted by reviewed workflow context",
    )
    args = parser.parse_args()

    errors = validate(args.base_ref, set(args.allow_protected))
    if errors:
        print("Agent Foundations validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Agent Foundations documentary validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

