# Release and Archival Policy

> **Bilingual reading guide / 双语阅读指引（2026-11-13）**  
> **中文**：本文件属于Agent 系统理论、证据契约和架构判断的独立研究基础的公开仓库说明；区分当前 main、发布标签、软件归档、DOI 和逐次运行证据；所述历史时间点保持原有截止口径，不能将文件存在解释为已执行或已验证  
> **English**: This root document belongs to independent theory, evidence-contract, and architecture reasoning for agent systems; Distinguish current main, immutable release tags, archives, DOIs, and run-specific evidence. Historical cutoffs retain their original meaning; document presence alone does not establish execution or validation


This repository treats `main` as the current repository state and release tags as immutable point-in-time snapshots.

## Policy

- Create a release or tag only from a reviewed and merged `main` revision.
- A release records a historical snapshot; it does not override later repository state, governance, contracts, or evidence.
- Release identifiers may be repository-specific. Do not invent a semantic version where the repository has not established one.
- Add `version`, `date-released`, DOI, SWHID, or other archival identifiers to citation metadata only after those identifiers actually exist.
- Do not rewrite historical tags or releases to reflect later corrections; publish a new release or correction record instead.
- Archive externally only after the release snapshot and its metadata have been validated.

For current repository truth, follow the repository's native implementation, evidence, governance, and recovery surfaces rather than citation or archival metadata.

## Initial archived software publication — 2026-09-16

The repository has a public Zenodo software publication dated **2026-09-16**.

- DOI: `10.5281/zenodo.22791169`
- DOI resolver: `https://doi.org/10.5281/zenodo.22791169`
- Code repository: `https://github.com/lostlight530/agent-foundations`

This DOI is an archival publication identifier, not a moving identifier for every later `main` revision. Later repository changes must not be represented as part of the archived publication unless a new archival release explicitly includes them.

A future archived release should preserve this record as point-in-time publication history and use its own confirmed release metadata. DOI presence, citation metadata, or archival availability does not by itself establish claim support, implementation status, validation status, scientific validity, or reproduction.

## Verified archived version lineage (2026-10-10)

The September 16 publication described above is the **initial archival snapshot**; it is not the only release now registered under this software concept. The citation/CodeMeta DOI `10.5281/zenodo.22791169` is the **concept DOI**, not the DOI for the latest specific release.

| Archived release | Published/release date | Immutable version DOI |
| --- | --- | --- |
| `v2026.09-open-research-baseline` | 2026-09-16 | [`10.5281/zenodo.22791170`](https://doi.org/10.5281/zenodo.22791170) |
| `v2026.09-natural-month-close` | 2026-09-30 | [`10.5281/zenodo.23068262`](https://doi.org/10.5281/zenodo.23068262) |
| `v2026.10-open-research-production-framework` | 2026-10-04 | [`10.5281/zenodo.23137207`](https://doi.org/10.5281/zenodo.23137207) |

The October GitHub release [`v2026.10-open-research-production-framework`](https://github.com/lostlight530/agent-foundations/releases/tag/v2026.10-open-research-production-framework) reports `published_at=2026-10-04T13:00:23Z`. These identifiers are confirmed public release/DOI records, **not a claim that present `main` was frozen in that snapshot**. The existing `CITATION.cff` September 16 date remains a recorded archival baseline; do not silently rewrite it into a present-day retrieval or publication date. This documentation note creates **no new software release, DOI, prospective observation, or evidence of external research adoption**. The [independent identity audit](https://github.com/lostlight530/research-software-identity-audit) observes ten fixed software objects and remains an external control repository, not an eleventh research sample.

## Archived checkpoint — 2026-10-14

The fourth archived version is [v2026.10-fourteen-day-evidence-checkpoint](https://github.com/lostlight530/agent-foundations/releases/tag/v2026.10-fourteen-day-evidence-checkpoint).

- Version DOI: [10.5281/zenodo.23365540](https://doi.org/10.5281/zenodo.23365540)
- GitHub `published_at`: `2026-10-14T11:15:39Z`
- Tagged source commit: [`95e95f3ce251c9d88ac3f2931dad694d05231063`](https://github.com/lostlight530/agent-foundations/tree/95e95f3ce251c9d88ac3f2931dad694d05231063)
- Software-family concept DOI: [10.5281/zenodo.22791169](https://doi.org/10.5281/zenodo.22791169)

Use the version DOI for this exact checkpoint and the concept DOI for the software family. `CITATION.cff` and CodeMeta retain the family identifier and recorded September 16 baseline date. Later changes to `main` belong to subsequent repository state; the checkpoint tag remains unchanged.

### Fixed software archives and evolving theory / 冻结归档与演进理论

**中文**：软件家族 concept DOI `10.5281/zenodo.22791169` 不代表每次 `main` 的演进；各个 Git tag 和 version DOI 只能引用当时归档的源码与文档；理论框架、验证图谱或来源判断的后续修正须保留自身时间和来源链，不能借新 Release 回写旧研究命题的证据状态；可复核的验证还需具体修订、输入／文献、方法和结果

**English**: Family concept DOI `10.5281/zenodo.22791169` does not track each evolving `main` revision; tags and version DOIs cite their own archived source and documents. Later revisions to theory, validation maps or source judgments preserve their dates and provenance rather than rewriting old claim states. Reproducibility requires a specific revision, input/literature, procedure and result

## Open-science reuse and research records

- Cite the software family through [CITATION.cff](CITATION.cff) or [CodeMeta](codemeta.json); cite the version DOI above when a result depends on this checkpoint.
- Use the linked tagged source commit for code inspection and retrieval, and record the revision, environment, procedure and observed result when performing a rerun.
- Follow [OPEN_RESEARCH.md](OPEN_RESEARCH.md) and the repository-native research contracts; use [RESEARCH_TEMPLATE.md](RESEARCH_TEMPLATE.md) for a new bounded research record where a more specific native template does not apply.
- Reuse repository-owned material under [LICENSE](LICENSE), preserve [authorship attribution](AUTHORS), and submit changes through [CONTRIBUTING.md](CONTRIBUTING.md).
- Keep later findings and corrections in new dated records so the archived checkpoint remains recoverable.


## Archived checkpoint — 2026-11-10

The November 10 archived repository snapshot is `v2026.11-ten-day-evidence-checkpoint`. See [current GitHub Releases](https://github.com/lostlight530/agent-foundations/releases) for newer tags; the GitHub release list does not by itself verify a Zenodo archive or version DOI.

- GitHub Release: [v2026.11-ten-day-evidence-checkpoint](https://github.com/lostlight530/agent-foundations/releases/tag/v2026.11-ten-day-evidence-checkpoint)
- GitHub release published: `2026-11-10T14:40:33Z`
- Tagged source commit: [`bf29f5414977a842fcdb7fa48850dd2e0c6d420a`](https://github.com/lostlight530/agent-foundations/commit/bf29f5414977a842fcdb7fa48850dd2e0c6d420a)
- Zenodo exact-version record: [10.5281/zenodo.24112465](https://doi.org/10.5281/zenodo.24112465)
- Software-family concept DOI: [10.5281/zenodo.22791169](https://doi.org/10.5281/zenodo.22791169)

The Zenodo version record identifies the exact GitHub tag as its source reference. This is an immutable 2026-11-10 snapshot; subsequent changes on `main` are not part of this archive. The concept DOI remains the software-family identifier and is intentionally distinct from the version DOI.
