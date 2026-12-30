> [!NOTE]
> **Current architecture interpretation — 2026-09-18**
> - **Subject class:** `PROVENANCE CONTRACT`
> - **Role:** Current reproducibility and provenance contract
> - **Authority:** Current repository-native authority for Source/version/check-surface, producer, correction, temporal, software-publication and validation provenance
> - **Current meaning:** Read every claim through its explicit claim/evidence/mapping/implementation/validation fields and current repository-realization boundary. Historical research and external literature remain evidence inputs rather than automatic capability promotion
> - **Evidence / implementation boundary:** External literature, documentary support, schema/validator presence or a current path never upgrades local implementation or validation state automatically
> - **Cross-document relation:** ARCHITECTURE provides whole-system boundaries; SOURCES/EVIDENCE/PROVENANCE/REVIEW provide identity, semantics and disposition without collapsing into runtime capability
> - **Update trigger:** Update when provenance objects, version/check-surface rules or revision-matched validation requirements change
> - **Preservation rule:** Existing claim text, source history and dated examples remain in the same file. This pass clarifies current authority and repairs confirmed drift without rewriting historical evidence

# Reproducibility and Provenance / 可复现性与溯源

Current calibration: 2026-10-04

This file defines public source, version, claim-surface, temporal, correction, producer, software-publication, and AI-assistance provenance for the Agent Foundations documentary core.

## AI-use and producer disclosure / AI 使用与生产者披露

AI assistance may be used for drafting, translation support, consistency checks, research organization, candidate-source discovery, and repository review. AI output is not automatically evidence and does not become a verified foundation claim by being generated, repeated, or incorporated into prose.

Material conclusions still require the repository's declared claim/evidence chain and, where applicable, independently inspectable repository or public-source evidence. Human maintainer review remains the final merge and governance authority.

Keep producer identity explicit when it matters. A generated artifact remains attached to its original producer; a later correction is a later review/maintenance action; a human merge is a human-governed delivery decision. Later review does not retroactively change who produced the earlier artifact.

This public disclosure does not require publication or reconstruction of private prompts, repository memory, hidden chain-of-thought/reasoning, credentials, tokens, personal data, or unrelated operator context. Process transparency is bounded to evidence and provenance that can be safely and independently inspected.

## Reproducibility target / 可复现目标

A public claim should make it possible to recover:

- stable Claim ID;
- canonical source identity;
- exact cited source version when material;
- date belonging to that version when verified;
- strongest source surface actually inspected;
- supported proposition and assumptions;
- repository mapping/implementation state;
- validation surface and exact command/result when validation is claimed;
- producer/revision identity when material;
- current correction status when historical material was later calibrated.

The goal is reconstruction of the claim/evidence chain, not treating document existence, generated text, model agreement, a DOI, or repository popularity as truth.

## Repository publication provenance / 仓库出版溯源

Agent Foundations has a public software publication at DOI `10.5281/zenodo.22791169`, with publication date 2026-09-16.

This establishes an externally addressable archived publication identity for the repository. It does **not** establish:

- that the DOI is an `Sxx` scientific source for an `AF-*` claim;
- that every claim in the archived object is scientifically supported;
- that a validator/test was executed for the archived object;
- that an external experiment was reproduced;
- that the archive is byte-identical or semantically equivalent to every later `main` revision;
- an exact archive-to-Git-SHA mapping unless that mapping is explicitly retained and independently inspectable.

Keep three identities separate:

```text
external scientific source identity (`Sxx`)
!= repository software-publication identity (DOI)
!= exact executable/document revision identity (Git SHA)
```

`CITATION.cff`, `codemeta.json`, and `RELEASE_POLICY.md` are the public repository-publication metadata surfaces. `SOURCES.md` remains the canonical external evidence-source registry.

## Repository helper boundaries / 仓库辅助工具边界

### `FOUNDATION/validate.py`

The validator is a structural/documentary checker.

It checks declared repository surfaces including required verified-core files, claim-block metadata, unique Claim IDs, canonical source registration/duplication rules, source references, restricted overclaim phrases, pinned action-reference form, protected-path changes when a comparison base is supplied, and basic `claim.schema.json` properties.

It does **not** convert every Markdown Claim into JSON and validate all schema semantics. It also does not prove theorem correctness, formula accuracy, translation equivalence, exact source-version date, experimental reproduction, semantic truth, or agent behavior.

A validator definition in the repository is not an executed validator result. Record the exact revision, command, environment, exit status, and relevant output when claiming validation. If it was not run, use `NOT_EXECUTED`.

### `FOUNDATION/arxiv_probe.py`

The arXiv helper supports bibliographic identity/submission-history checks. It can help recover base identifier, cited `vN`, version/date pairing, and title/author identity.

It does not prove theorem semantics or experimental validity. A successful fetch or parse does not independently verify a downstream claim.

<a id="helper-probe-predicates"></a>
### Probe output is a set of checked predicates, not a verified paper / Probe 输出是有限谓词校验

The current helper's `normalize_arxiv_id` separates the base paper ID from a requested version suffix; `api_metadata` nevertheless queries the *base* ID and returns the Atom entry's identifier, title, author list, published timestamp and updated timestamp. The HTML history parser returns version entries separately. The CLI then chooses `--expect-version` if specified, otherwise the requested suffix, and checks that version's presence plus `--expect-date` if supplied. It does not compare an explicitly requested suffix with an overriding expected version.

Read directly from `main(argv)`: `expected_version` is derived from `--expect-version` when provided; otherwise it uses `requested_version`. `errors` compares that selected version with the parsed submission history and, if provided, its date. A supplied date without an effective version is a mismatch. The response does not explicitly echo the two CLI expectation arguments; `api_id` is returned but is not itself compared to the selected expected version. With neither requested suffix nor explicit expectations, `VERIFIED` only means the probe completed without recorded predicate errors. Errors raised by `probe` (including unsupported identifiers or retrieval/parsing failures) produce `ERROR` (exit 2); unsatisfied version/date predicates produce `MISMATCH` (exit 1). This is a static control-flow reading, not a new executed probe.

Therefore retain the actual requested value, API-returned ID, explicit expected version/date, returned submission-history entry and comparison result. If the request suffix and expectation disagree, a review must resolve the intended version before interpreting the receipt. None of these checks establishes that the associated theorem or formula was read or reproduced. These are properties of the current [helper source](arxiv_probe.py), not a new observation of the remote arXiv service.

现有 helper 将 base ID 与请求版本分开规范化，Atom API 以 base ID 查询，返回的版本、作者及 published/updated 时间与 HTML submission history 分开记录；CLI 优先采用显式 `--expect-version`，否则使用请求后缀，并仅在给出相应条件时检查版本存在与日期匹配；不会自动比较原请求版本与显式覆盖版本

按 main(argv) 源码，显式版本覆盖请求后缀并用于历史表版本及日期核对；指定日期却无有效版本时返回 MISMATCH；结果 JSON 未显式回显两项 CLI 预期参数，返回 api_id 也未直接与选定版本比较；无请求后缀亦无预期条件时 VERIFIED 表示 probe 完成且没有记录谓词错误；probe 异常（含不受支持的标识、读取或解析异常）返回 ERROR（退出码 2），不满足版本日期条件则返回 MISMATCH（退出码 1）；此处是实际源码控制流解释，不新增 probe 执行

因此需保留原请求、API 返回 ID、显式版本/日期条件、实际历史表条目及比较结果；请求后缀与预期版本冲突时先独立确认目标版本，不能以返回成功替代论文正文、定理或实验核验；此处仅解释[当前 helper 源码](arxiv_probe.py)，不宣称新的线上 arXiv 访问

## Canonical source registry / canonical 来源登记

The canonical source registry is `FOUNDATION/SOURCES.md`. The exact current contiguous range must be recovered from current `main`; do not freeze a historical upper bound from an earlier audit into a current maintenance conclusion.

A registered source is eligible documentary evidence. Registration does not imply local implementation.

### Canonical identity uniqueness

A single external source must not have multiple canonical `Sxx` identities.

For arXiv, `arXiv:<base-id>` is the canonical paper identity. Therefore `v1`, `v2`, `v3`, and later revisits are provenance revisions of the same paper, not new source identities by themselves.

Historical duplicate/revisit cases remain useful point-in-time examples; current source identity must still be read from the present registry and relevant corrections.

## Exact-version workflow / 精确版本流程

For a material arXiv source:

1. normalize the base identifier;
2. determine whether that base identifier already has a canonical S ID;
3. record the exact cited `vN` when a version is specified;
4. inspect primary submission history when the version date matters;
5. pair the cited `vN` with its own date only when verified;
6. record title/authors when needed to disambiguate identity;
7. use the existing S ID for later versions/revisits of the same paper;
8. only then use the versioned source in downstream claim interpretation.

The first-submission date is not automatically the date of every later version.

Use `VERSION_DATE_PAIR_VERIFIED` or `VERSION_DATE_NOT_VERIFIED` as appropriate. Historical corrections remain historical evidence and are not silently rewritten into earlier records.

## Claim-surface provenance / 声明表面溯源

Source identity verification and claim verification are separate.

Useful source-surface states include:

- `ABSTRACT_SUPPORTED`
- `FULL_TEXT_SUPPORTED`
- `THEOREM_TEXT_VERIFIED`
- `FORMULA_TRANSCRIPTION_VERIFIED`
- `ASSUMPTIONS_VERIFIED`

A successful fetch, TeX download, parser result, source registration, author correction, validator run, model summary, or repository publication does not automatically establish stronger theorem/formula states.

A theorem or bound retains assumptions, comparator, domain, quantifiers, and source version.

## Primary-source conflict / 一手来源冲突

When checked primary surfaces disagree:

- record the conflicting surfaces/versions;
- use `PRIMARY_SOURCE_CONFLICT`;
- do not select a convenient value without stronger evidence;
- narrow downstream interpretation to the common supported core.

A conflict lowers claim strength; it does not require erasing historical research.

## Temporal and execution provenance / 时间与执行溯源

Keep separate when relevant:

- source publication/version date;
- source check time;
- repository software-publication date;
- historical research logical period;
- generation/producer time;
- Git revision time;
- commit/merge time;
- later correction time;
- validator/checker execution time and revision;
- current repository presence.

A later erratum changes current interpretation without pretending the correction existed at the earlier research time. A current path does not prove an earlier execution. Later success does not prove or erase an earlier unobserved/failed run. A DOI publication date does not substitute for the exact revision and environment of a validation run.

## Generated research provenance

Generated bilingual research chunks are historical evidence inputs, not automatic canonical-source registrations.

Current review may reuse an existing source ID, register a genuinely new source, correct authors/version metadata, narrow a theorem/claim, map historical wording to current vocabulary, or record `INSUFFICIENT_EVIDENCE` / `PRIMARY_SOURCE_CONFLICT` under the repository's admission rules.

Task completion and canonical verified-core acceptance are separate events.

## Maintenance provenance

A maintenance run should retain enough public delivery information to recover the exact base `main` revision, changed owning surfaces, aggregate diff boundary, checks actually run, checks not run, overlap state, and delivery head when those facts are material.

`FOUNDATION/REVIEW.md` records review disposition. `FOUNDATION/MAINTENANCE.md` owns maintenance policy. The memoryless recovery guide owns its declared recovery/delivery discipline. These roles do not imply that a historical producer consumed later governance text.

## Public provenance objects / 公开溯源对象

Target claim object:

`CLAIM + CANONICAL_SOURCE_ID + SOURCE_VERSION + CHECKED_SURFACE + SCOPE + LIMITATION + CURRENT_STATUS`.

Target repository-publication object:

`DOI + PUBLICATION_DATE + ARCHIVED_OBJECT + EXPLICIT_REVISION_MAPPING_WHEN_AVAILABLE`.

Target revision-matched validation object:

`GIT_REVISION + ENVIRONMENT + COMMAND + INPUT/FIXTURE + RESULT + UNTESTED_BOUNDARY`.

These objects are intentionally distinct and must not inherit authority from one another.


## 2026-10-04 special provenance closeout — S57 / AF-COLLAB-006

Current provenance object:

- Canonical source identity: `S57`.
- Base source identity: `arXiv:2609.39211`.
- Cited version: `v1`.
- Version date retained by the registry: `2026-09-30`.
- Strongest checked source surface retained by the Daily research record: LaTeX source.
- Durable claim object: `AF-COLLAB-006`.
- Claim scope: consensus/agreement and factual correctness remain separate evaluation axes within the cited source's bounded setting.
- Repository implementation state: `REFERENCE_ONLY`.
- Repository validation state: `NOT_TESTED`.
- Independent reproduction: `NOT_PERFORMED`.
- Repository validator execution for this special closeout: `NOT_EXECUTED`.

The Daily research event, Weekly documentary cascade, canonical source registration and verified-core claim admission are distinct events.

```text
DAILY_RESEARCH_EVENT
!= SOURCE_IDENTITY
!= VERIFIED_CORE_CLAIM
!= IMPLEMENTATION
!= VALIDATION_EXECUTION
```

The source version/date and claim admission are current documentary provenance. They do not retroactively change the 2026-10-04 Daily producer event or imply that the Daily producer executed repository validation.

## 2026-11-15 source-versus-runtime provenance example

Two independent IDs matter even inside one document: **source bibliographic identity** (such as an arXiv base identifier with version/date history) and **repository claim identity** (`AF-ARCH-*`, `AF-MEM-*`, `AF-TOOL-*`, `AF-COLLAB-*`). An identical `Sxx` literal can be ambiguous in historical text; `SOURCES.md` explicitly documents the S63 collision. The safe bridge is:

`repository claim -> exact proposition -> source object / version / inspected surface -> mapping -> local implementation -> retained validation result`.

A summary generated from one paper and a later revision of that same paper are not independent external corroboration. Likewise English and Chinese restatements of one underlying source are not separate implementation experiments.

**Concrete negative case:** a mathematically themed historical `docs/en/Architecture_Principles.md` passage may claim universal deterministic safety, while the canonical `FOUNDATION/ARCHITECTURE.md` classifies the mapped mechanism as `PROPOSED` / `NOT_IMPLEMENTED` / `NOT_TESTED`. The latter is the current repository-owned realization boundary; preserve the former as an inspectable research draft rather than silently changing the original producer or inventing its execution.

A future runtime claim would additionally need code revision, input fixture, executable command, environment, result, failure record and artifact identity. No such runtime evidence is created by revising the research prose here.
