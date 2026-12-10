# Research Template / 科研记录模板

> **Bilingual reading guide / 双语阅读指引（2026-11-13）**  
> **中文**：本文件属于Agent 系统理论、证据契约和架构判断的独立研究基础的公开仓库说明；仅指导未来记录；不得借新模板倒改旧结论、失败记录或验证状态；所述历史时间点保持原有截止口径，不能将文件存在解释为已执行或已验证  
> **English**: This root document belongs to independent theory, evidence-contract, and architecture reasoning for agent systems; For prospective records only; never retroactively overwrite older conclusions, failures, or validation states. Historical cutoffs retain their original meaning; document presence alone does not establish execution or validation


Status: prospective research-record template
Scope: new research records only; durable open-research method is owned by `OPEN_RESEARCH.md`

## Language policy / 语言政策

English is the canonical/default language of this template. Chinese labels and guidance are provided for accessibility. If bilingual wording diverges, the English instruction governs; repository-native contracts remain authoritative over this template.

英文为本模板的默认与规范语言；中文标签与说明用于辅助理解；若双语表述出现差异，以英文说明为准；仓库原生 contract 对本模板始终具有更高权威；

Historical records are not rewritten by this template

## Repository positioning boundary / 仓库定位边界

Canonical repository positioning:
> Bilingual theory, evidence, and architecture-decision foundation for reasoning about AI agent systems with explicit claim, implementation, and validation boundaries

Primary research domains:
agent systems; agent architecture; knowledge representation; epistemology; AI evaluation

Explicit non-goals / disallowed interpretations:
building foundation; physical-action theory; implemented general agent runtime; autonomous research system; proof that cited mechanisms are locally implemented

This repository defines its own research identity through current repository contracts, implementation, methodology, and maintained metadata

```text
External Classification != Repository Identity
Inferred Topic != Canonical Research Domain
Keyword Match != Project Purpose
Indexing Ontology != Repository Architecture
Scholarly Graph Representation != Repository Self-Definition
```

External systems such as Zenodo, DataCite, OpenAlex, OpenAIRE, search engines, citation indexes, or automated classifiers are downstream representations
They may be recorded as observations but never silently redefine this repository

Public research scope and workflow roles are described in [OPEN_RESEARCH.md](OPEN_RESEARCH.md). Existing canonical positioning and repository-native research workflows remain intact.

### External classification check

Optional: complete this check only when the study concerns repository positioning or publication metadata. For other studies, omit this section or record NOT_APPLICABLE; do not run a downstream classifier merely to fill the template.

- Channel / platform:
- Observed classification:
- Observation time:
- Compared against canonical positioning:
- Check status: RUN / NOT_RUN
- Alignment (only when RUN): ALIGNED / PARTIALLY_ALIGNED / MISCLASSIFIED / CLASSIFIER_NOISE
- Required repository change: NONE unless a verified defect exists in repository-owned positioning or metadata
- External classification alone does not justify changing repository identity
- Downstream correction candidate:

A downstream misclassification is evidence about the classifier or metadata projection, not evidence that the repository should change research identity

## Research identity / 研究身份

- Research record ID:
- Record type: Daily / Weekly-derived / Monthly-derived / Special / Experiment / Other
- Logical date or period:
- Actual execution date:
- Execution window:
- Record provenance (public producer role; scheduled or on-demand, and the owning workflow or durable surface):
- Base revision (full commit SHA when available):
- Observed repository / path / ref and resolved revision (a branch name alone is movable):
- Review scope (reviewer role and exact revision checked; do not place private identities or logs in a public record):
- Research object identity:
- Evidence/source identity:
- Runtime/environment identity:
- Current-state cutoff:
- Prior related record:

Use `UNKNOWN`, `NOT_APPLICABLE`, `NOT_EXECUTED`, or `NOT_OBSERVED` instead of inference from neighboring fields

Use public roles rather than personal identifiers. Label document inspection, executed checks and independent reproduction separately. If a source or validation record is restricted, give only a permitted stable reference or mark it unavailable; do not publish the payload or upgrade the verification level. Analytical updates do not satisfy a periodic obligation unless the owning workflow accepts them

只记可公开的角色，不抄个人身份。文献核对、实际运行和独立复现分开写；受限来源只提供获准公开的定位信息，否则标为不可获取，不公开原始内容、不提高核验等级。按需补充不自动抵扣周期任务

## Research question / 研究问题

State one question that can be contradicted by evidence

## Falsifiable hypothesis or judgment under test / 可证伪假设

- Proposed explanation:
- Support condition:
- Falsifier:

### Longitudinal claim and publication fields / 长期声明与出版字段

- 中文：记录 claim ID、来源引用和检索时间、原始或聚合证据、理论假设、实现／验证状态、反证、Git revision、周期阶段与未决事项；软件概念 DOI 不是论文接受、实现或复现的证据，特定归档引用使用 version DOI
- English: Record claim ID, source/retrieval time, raw or aggregated evidence, hypothesis, implementation/validation state, counterevidence, Git revision, period and unresolved questions. Concept DOI is not paper acceptance, implementation or reproduction; cite a version DOI when an exact release is used

## Evidence or source basis / 证据基础

For each material source or input record identity, authority, time, supported proposition, limitation, and independence where relevant

Repository publication, DOI presence, index inclusion, or classifier labels do not create scientific validity by themselves

## Identity boundary / 身份边界

List identities that must not collapse in this study, such as object, source, dataset, configuration, run, Git ref, store, target, evaluator, timestamp, or version

## Controls / 控制条件

- Held constant:
- Changed:
- Baseline:
- Known confounders:

## Trial or bounded evidence procedure / 实验或有界证据过程

Describe exactly what was executed or inspected

If no execution occurred, say so explicitly

## Raw observations / 原始观测

Record direct observations only

```text
raw observation != interpretation
source existence != source truth
checker present != checker executed
checker pass != scientific truth
```

## Counterexample / 反例检查

Attempt at least one condition that would break the preferred interpretation
If not executable, record why

## Interpretation / 解释

Separate verified facts, evidence-based inference, and unknowns

## Provisional conclusion / 暂时结论

Allowed states include
- OBSERVATION
- CANDIDATE
- FINDING where repository-specific thresholds are satisfied
- NO_CONCLUSION
- UNKNOWN
- PARTIAL
- DEGRADED
- REFUTED
- INVALIDATED

Do not manufacture a positive conclusion for cadence completeness

## Research increment / 研究增量

Record only what this study actually added
- new evidence
- new counterexample
- narrower boundary
- reusable case
- corrected interpretation
- invalidated claim
- new uncertainty
- NONE

Research activity itself does not imply implementation, validation, reproduction, adoption, or impact

## Retest condition / 复验条件

State what must change, what must remain fixed, and what stronger evidence would alter the conclusion

## Repository-specific research surfaces
Every claim-oriented research unit should preserve the five axes when applicable
- Claim State
- Evidence Level
- Mapping State
- Implementation Status
- Validation Status

Also record supported proposition, assumptions, limitations, counterevidence, source identity, and admission decision

Use `FOUNDATION/EVIDENCE.md` as the detailed evidence vocabulary

## Permanent separation rules

```text
research record != capability claim
repository self-definition != external ontology assignment
current truth != historical truth
publication != validation
usage != adoption
citation != reproduction
metadata consistency != scientific correctness
```

This template complements repository-native METHOD, METHODOLOGY, SOP, evidence contracts, and executable checks
When a repository-specific contract is stricter, the stricter repository-specific rule wins

## Reproduction and artifact handoff / 复验与产物交接

Complete when this record produces a reusable artifact or reports a rerun; otherwise use `NOT_APPLICABLE`. Keep the comparison criterion explicit before interpreting a rerun.

- Object and resolved revision:
- Archival anchor, when available: software-family concept DOI and exact version DOI recorded separately
- Input and environment references:
- Procedure or command actually executed:
- Comparison criterion and expected observable:
- Produced artifact references and byte hashes, where applicable:
- Observed comparison result and unresolved differences:

Claim and architecture-decision artifacts: identify Claim/source IDs, evidence status and the validator or review performed.

Link the supporting record or artifact for any reported rerun. A prepared command or matching metadata alone is not an executed reproduction. Preserve earlier observations when recording a later comparison.
