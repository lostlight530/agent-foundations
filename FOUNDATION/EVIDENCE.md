> [!NOTE]
> **Current architecture interpretation — 2026-09-18**
> - **Subject class:** `EVIDENCE CONTRACT`
> - **Role:** Canonical documentary evidence semantics
> - **Authority:** Current repository-native authority for Claim state, evidence class, mapping, implementation, validation, source identity and verified-core admission semantics
> - **Current meaning:** Read every claim through its explicit claim/evidence/mapping/implementation/validation fields and current repository-realization boundary. Historical research and external literature remain evidence inputs rather than automatic capability promotion
> - **Evidence / implementation boundary:** Evidence class, source registration, structural validation and repeated citation do not establish truth, local implementation, theorem correctness or experimental reproduction
> - **Cross-document relation:** SOURCES owns source identity; PROVENANCE owns versions/check surfaces/timing; REVIEW owns disposition; domain claim maps consume these vocabularies
> - **Update trigger:** Update when evidence vocabulary/admission semantics change or current source-identity ownership becomes inconsistent
> - **Preservation rule:** Existing claim text, source history and dated examples remain in the same file. This pass clarifies current authority and repairs confirmed drift without rewriting historical evidence

# Evidence Contract / 证据契约

## Executable vocabulary boundary / 可执行词汇边界

The documentary validator reads the five state vocabularies from `claim.schema.json` and requires exactly one backtick-delimited metadata value per axis in each canonical Claim block. A label's mere presence is not sufficient. This rejects unknown or duplicate state declarations, but does not independently verify a paper, theorem, translation or implementation claim.

验证器按现有 schema 检查每条 Claim 五轴值的唯一性与合法词汇，不把标签存在当成状态有效，也不因此提供科学验真

Effective: 2026-08-27  
Current calibration: 2026-10-04  
Machine-readable vocabulary: [claim.schema.json](./claim.schema.json)

## Purpose / 目的

This contract defines how Agent Foundations records public claims, evidence strength, mapping, implementation status, validation status, source identity, and limitations.

It is a documentary evidence contract. It is not an agent runtime, evaluator, source-truth oracle, theorem prover, or research-paper execution engine.

## Claim states / 声明状态

- `OBSERVED`
- `SUPPORTED`
- `PROPOSED`
- `HYPOTHESIS`
- `CONTESTED`
- `RETIRED`

`SUPPORTED` means supported only within the cited system, assumptions, data, configuration, metric, and source version.

## Evidence levels / 证据等级

- `E0_REPOSITORY_TEST`
- `E1_PRIMARY_STANDARD`
- `E2_PEER_REVIEWED`
- `E3_REPRODUCIBLE_PREPRINT`
- `E4_PREPRINT`
- `E5_BACKGROUND`
- `E6_UNVERIFIED`

An evidence class describes the evidence object. It does not automatically determine implementation status.

## Mapping states / 映射状态

- `DIRECT_REQUIREMENT`
- `DESIGN_ANALOGY`
- `CANDIDATE_MECHANISM`
- `COUNTEREVIDENCE`
- `OUT_OF_SCOPE`

A mapping is documentary interpretation, not runtime implementation.

Historical generated chunks may contain older labels. Current canonical interpretation must map them onto this vocabulary or explicitly mark them as historical/non-canonical wording.

## Implementation status / 实现状态

- `NOT_IMPLEMENTED`
- `REFERENCE_ONLY`
- `PARTIAL_PROTOTYPE`
- `IMPLEMENTED`

`IMPLEMENTED` requires a concrete repository artifact implementing the claimed behavior. A paper, formula, schema, source registry, or research summary cannot create an implementation by citation.

## Validation status / 验证状态

- `NOT_TESTED`
- `STATIC_CHECKED`
- `EXPERIMENTALLY_TESTED`
- `REPRODUCED`
- `EXTERNALLY_REVIEWED`

`STATIC_CHECKED` on a documentary/reference claim is not a runtime experiment.

## Canonical source identity / canonical 来源身份

The canonical source registry is [SOURCES.md](./SOURCES.md).

The current contiguous `Sxx` range must be recovered from the current merged revision of `SOURCES.md`. This evidence contract must not freeze a historical upper bound into current evidence semantics.

A legitimate source addition can extend the highest canonical `Sxx` identifier without changing the evidence vocabulary itself.

Source IDs are documentary source identities, not a daily counter, execution counter, research-batch counter, or evidence-strength score.

Keep these dimensions separate:

```text
canonical source identity
!= research event identity
!= source version
!= observation date
!= evidence strength
!= claim truth
!= local implementation
```

The registry invariant is continuity from `S01` through the highest currently registered identifier unless an explicit reconciliation records an exception. Historical examples below illustrate identity/revisit rules; they do not define the current registry ceiling.

### Identity rule

One external source identity must have one canonical `Sxx` ID.

For arXiv, canonical identity is the **base arXiv paper identifier**. Therefore:

- a later `vN` is provenance for the same source, not a new source
- a later Daily Research Chunk revisiting the same paper is not a new source
- a changed title rendering or citation style is not a new source

The August 27 RAFA revisit is the reference case: `arXiv:2309.17382` was already S10, so the later attempted S36 registration is retired as a duplicate identity while the historical research chunk remains preserved.

The August 31 Independent NPG paper is a distinct base identity, `arXiv:2310.09727`, and is registered as S38 after targeted reconciliation.

### Version provenance

For explicit arXiv `vN` citations, keep distinct:

- base paper identity
- cited version
- date belonging to that version

Use `VERSION_DATE_PAIR_VERIFIED` only when that exact version/date pair is checked. Otherwise use `VERSION_DATE_NOT_VERIFIED` or a narrower source-identity statement.

## Claim-surface evidence / 声明表面证据

Useful labels include:

- `ABSTRACT_SUPPORTED`
- `FULL_TEXT_SUPPORTED`
- `THEOREM_TEXT_VERIFIED`
- `FORMULA_TRANSCRIPTION_VERIFIED`
- `ASSUMPTIONS_VERIFIED`

Source reachability or registry presence does not automatically establish theorem/formula-level verification.

A theorem/bound retains its assumptions, comparator, domain, quantifiers, and source version.

## Repository validator boundary / 仓库 validator 边界

`FOUNDATION/validate.py` is a structural/documentary validator.

It currently checks, among other things:

- required verified-core files
- Claim block/metadata presence
- unique Claim IDs
- source IDs form one contiguous range from S01 through the current highest ID
- every source block exposes a canonical Identifier or URL identity
- the same canonical source identity is not registered under multiple S IDs
- domain Claim source references resolve to registered sources
- restricted absolute-overclaim phrases
- existing workflow action references use the repository's full-SHA rule
- protected-path changes when a comparison base is supplied
- basic `claim.schema.json` properties

The validator **does not** require code edits whenever a legitimate new source is appended. It derives the current contiguous range from `SOURCES.md`.

It also does not prove:

- source truth
- theorem meaning
- formula transcription accuracy
- source-version date identity
- translation equivalence
- experimental reproduction
- agent behavior

Therefore:

`STRUCTURAL_VALIDATOR_PRESENT != CLAIM_SEMANTICS_VERIFIED`.

<a id="claim-structural-predicate-boundary"></a>
### Structural acceptance and actual semantic predicates / 结构通过与实际语义谓词

The current validator requires the metadata label texts, validates exactly one enumerated value per five axes, and searches `Sxx` tokens across each complete Claim block. The block parser ends at the next canonical Claim heading (or end of the file), not at every generic Markdown level-two heading. Consequently, the presence of a valid registered source token elsewhere in the same block does not by itself show which source supports the proposition, or even prove that the Sources field contains that token. This is a checker-coverage boundary, not evidence of a current malformed Claim. Structural validation also does not evaluate `scope` and `limitations` as separate JSON arrays against the full schema.

A semantic review must independently bind the exact proposition to the contents of its explicit Sources field, the current registered identity and checked text, scope and limitations. Do not cite one structurally valid source token as independent evidence for a different proposition. The source association and version/date checks belong to the provenance and review surfaces.

现有 validator 检查标签存在、每个五轴枚举值恰好一次，并在完整 Claim 区块内搜索注册的 `Sxx` token；区块以下一规范 Claim 标题或文件末尾分界，并非任意二级标题结束；因此区块其他正文存在合法来源 token 不证明该来源支持主张，也不证明 Sources 字段实际包含这一 token；此为校验器覆盖边界，并不说明当前正式 Claim 已有此错误；完整 Schema 中 scope 与 limitations 为字符串数组，当前 Markdown 校验没有将它们逐项转成 JSON 后验证

语义审查仍需将准确主张、显式 Sources 字段、当前来源身份、已读证据、范围与局限独立对应，不能把结构有效的 token 当成另一主张的证据，版本日期与证据表面由溯源及审核文档进一步处理

## Daily research → verified core SOP

A Daily Research Chunk is historical research input, not automatic verified-core expansion.

A later canonical review decides separately:

1. whether the external source identity is new or already registered
2. whether bibliographic metadata is correct
3. what source surface was actually inspected
4. what proposition/assumptions are supported
5. which mapping vocabulary applies
6. whether any local implementation exists
7. whether the chunk requires an erratum/reconciliation

A valid Daily research addition can therefore end in any of these states:

- new canonical source registered
- existing canonical source reused
- source metadata corrected
- claim narrowed
- mapping downgraded
- insufficient evidence
- source/claim conflict

Daily generation success is not itself `ACCEPTED_FOR_VERIFIED_CORE`.

## Weekly / monthly synthesis SOP

Weekly/monthly synthesis may aggregate and calibrate research history but must not:

- turn repeated use of one paper into independent corroboration
- turn a paper mechanism into repository implementation
- convert unverified formulas into verified theorems
- silently change historical research dates
- manufacture future-day research

At the 2026-08-27 cutoff the August month was still `OPEN`.

Current natural-month authority after the 2026-09-01 reconciliation is the [archived August final evidence ledger](../historical-audits/04-evidence-and-closure-ledgers/2026-08-31--august-01-31--evidence-ledger.md) (original path `docs/AUGUST_2026_01_31_EVIDENCE_LEDGER.md`): August is closed with the 08-06 missing Daily date retained and W36 still open.

## Historical and temporal interpretation / 历史与时间解释

Historical generated research remains point-in-time evidence. Later reconciliation changes current interpretation without pretending the correction existed at the earlier research time.

Keep separate:

- research logical date
- source publication/version date
- source check time
- later correction time
- canonical source identity
- current verified-core disposition

## Minimum public claim record / 最小公开声明记录

A domain claim retains:

- stable Claim ID
- state
- evidence class
- mapping
- implementation status
- validation status
- canonical source IDs
- supported proposition
- scope/assumptions
- limitations

Structure improves consistency. It does not prove the proposition itself.


## 2026-10-04 special admission example — S57

S57 / AF-COLLAB-006 is the current reference example for admitting a bounded preprint-backed documentary claim without implementation inflation.

```text
SUPPORTED + E4_PREPRINT + COUNTEREVIDENCE + REFERENCE_ONLY + NOT_TESTED
```

is a valid five-axis record.

It does not collapse into:

```text
SUPPORTED
=> IMPLEMENTED
=> EXPERIMENTALLY_TESTED
=> REPRODUCED
```

The admission preserves the source's assumptions and the repository's non-runtime boundary.

## 2026-11-15 admission decision table for existing scholarly claims

A rigorous five-axis record should be interpreted as a product of **independent dimensions**, not one ascending confidence ladder:

| Documentary observation | Supported change | Change explicitly not justified |
|---|---|---|
| A registered `Sxx` identity with known URL | Source identity / eligibility to inspect | `SUPPORTED`, `IMPLEMENTED` or a verified theorem |
| Source abstract supports a bounded proposition | Source surface and scoped proposition | Full-text equations, source-version dates or independent reproduction without inspection |
| A matching equation appears in third-party literature | Theorem-specific mapping, only with conditions | Agent-wide safety, convergence or runtime ownership |
| `validate.py` checks Claim metadata | Structural/documentary check at a named revision | Truth, translation equivalence, local behavior, all tests passing |
| A current local implementation exists | `IMPLEMENTED` only for the exact mechanism | `EXPERIMENTALLY_TESTED` / `REPRODUCED` without retained execution |
| A paper receives a later version | Same canonical paper identity plus new version provenance | A new source ID or automatic stronger proof |

**Concrete repository caveat:** `SOURCES.md` retains a documented historical `S63` label collision: the canonical current registry and an earlier architecture research passage have used the same label for different paper objects. Resolve such cases by *exact paper identity, version, title and provenance*, never by an isolated `Sxx` string. This note is a source-registry interpretation and does not silently reassign the ID or rewrite historical research.

Claims about tool execution, cross-session memory, distributed consensus or guarantee strength must still cite their owning `AF-*` domain entry and actual implementation/validation dimensions. The five-axis schema checks representation; it cannot adjudicate source propositions.

## 2026-11-15 primary-source spot-check — source identity is not scientific reproduction

This narrow current check reads the public arXiv record surfaces for two **existing** canonical Source IDs, without changing their identity, original producer, five-axis disposition or historical research text

| Existing object | Primary source checked | Directly supported scope | Not promoted |
| --- | --- | --- | --- |
| `S57`, `AF-COLLAB-006`, arXiv:2609.39211v1 | [arXiv record](https://arxiv.org/abs/2609.39211), submitted 2026-09-30 | The paper identifies the title, authors, study population and its abstract-level finding that stronger semantic consensus does not make unanimous answers an independent truth certificate under its investigated language-model interaction configurations | No universal proof about all agent populations, no source-code reproduction, no repository consensus runtime |
| `S67`, arXiv:2409.09869v1 | [arXiv record](https://arxiv.org/abs/2409.09869), submitted 2024-09-15 | The paper discusses a Critic-as-Lyapunov-Function controller for stabilization of a dynamical system and reports mobile-robot-simulator studies, this is a controller-/setting-scoped result | No LLM Agent safety theorem, no implemented local Lyapunov governor, no full mathematical verification |

**Source surface:** official bibliographic page and abstract, checked 2026-11-15, not downloaded source code, full theorem proof, independent experiment or repository runtime trace  
**Resulting disposition:** `PRIMARY_IDENTITY_AND_ABSTRACT_SCOPE_CHECKED`; keep existing `E4_PREPRINT`, source relationships and implementation/validation dimensions unchanged, except through a separately evidenced decision that genuinely meets their definitions

An external source can be current and authoritative for its own paper metadata while remaining inadequate to prove this repository deployed its mechanism, the phrase "latest authoritative November state" describes this documented **November inspection cutoff** and must not be misread as a November publication date for the papers

