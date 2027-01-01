# Contributing

> **Bilingual reading guide / 双语阅读指引（2026-11-13）**  
> **中文**：本文件属于Agent 系统理论、证据契约和架构判断的独立研究基础的公开仓库说明；贡献应依当前代码、证据契约与审查流程，不以模型回答替代维护者验收；所述历史时间点保持原有截止口径，不能将文件存在解释为已执行或已验证  
> **English**: This root document belongs to independent theory, evidence-contract, and architecture reasoning for agent systems; Contributions follow current repository contracts and review, not model-generated completion claims. Historical cutoffs retain their original meaning; document presence alone does not establish execution or validation


## Open research contributions

For research-method or positioning changes, start with [`OPEN_RESEARCH.md`](./OPEN_RESEARCH.md). For new bounded research records, use [`RESEARCH_TEMPLATE.md`](./RESEARCH_TEMPLATE.md). The FOUNDATION verified core, evidence/provenance vocabulary, implementation and validation states, and historical records remain authoritative.

Contributions are welcome when they improve Agent Foundations' verified core, source registry, reproducibility, documentary tooling, bilingual consistency, or repository infrastructure without strengthening claims beyond their evidence.

## Start from the current core

Use [`FOUNDATION/INDEX.md`](FOUNDATION/INDEX.md) to locate the current owning surface. In particular:

- `FOUNDATION/EVIDENCE.md` owns claim/evidence semantics;
- `FOUNDATION/SOURCES.md` owns canonical external-source identities;
- `FOUNDATION/PROVENANCE.md` owns source/version, producer, reproducibility, correction, and AI-use provenance;
- `FOUNDATION/ARCHITECTURE.md`, `MEMORY.md`, `TOOLS.md`, and `COLLABORATION.md` own their research domains;
- `FOUNDATION/REVIEW.md` owns review disposition;
- `FOUNDATION/MAINTENANCE.md` owns verified-core maintenance rules;
- validator/schema/test files own structural executable checks;
- root metadata, `.github/`, security, citation, and release files are repository infrastructure.

Historical audits and generated research streams remain inputs or point-in-time evidence. They are not automatically current verified-core authority.

## Claim and source changes

Keep the repository's dimensions separate:

```text
source registered != claim supported
claim supported != implemented
implemented != validated
reviewed != reproduced
repository DOI != external scientific source
```

Preserve stable Claim IDs unless a deliberate migration is required. When a claim changes, update both language surfaces that share the Claim ID and keep evidence, mapping, implementation, and validation states aligned.

For an external source, preserve canonical source identity. A later arXiv version is provenance for the same paper identity unless the source itself is genuinely different. Pair version and date only when that pairing has been verified.

## Executable and schema changes

For validator, schema, helper, or other executable changes:

1. define the behavior or defect at a named revision;
2. add or update proportionate regression coverage;
3. keep structural validation distinct from theorem/claim validation;
4. document any compatibility or protected-path effect.

Current verification entry points include:

```bash
python FOUNDATION/validate.py
python -m unittest FOUNDATION.test_contract -v
python FOUNDATION/validate.py --base-ref origin/main
```

Record only checks actually executed. A validator present in the repository is not an executed result.

### 阶段数据和独立核验 / Stage data and independent verification

对长期研究指标或 FOUNDATION 索引的贡献应说明来源独立性、索引更新规则、声明身份、观察截止点与可执行验证的有无；引用同一文章的多份摘要不是独立验证；外部发布、GitHub PR 和实际研究结论属于不同身份；通过贡献审查不能自动使模型推断成为已验证事实

For longitudinal metrics or FOUNDATION index changes, specify source independence, indexing rule, claim identity, cutoff and whether executable verification exists. Multiple summaries of one paper are not independent evidence; external publication, GitHub PR and scientific conclusion are different identities. Contribution review does not validate a model inference by itself

## Evidence and provenance

A material research change should make it possible to recover the source identity/version, checked surface, supported proposition, assumptions, limitation, current status, and repository mapping.

Do not silently rewrite historical material merely because later evidence improves the current interpretation. Preserve conflicts and insufficient evidence explicitly.

AI assistance may support drafting, translation, organization, or candidate-source discovery. Generated output is not evidence by itself; contributors remain responsible for every claim, citation, and validation result.

## Pull requests

Use the repository pull-request template and include:

- the problem and bounded change;
- affected Claim IDs, sources, core documents, executable checks, or metadata;
- evidence/rationale and current status impact;
- validation actually performed;
- material checks or source surfaces not examined;
- bilingual, compatibility, historical, and provenance impact;
- security/privacy impact when relevant;
- a practical rollback.

For on-demand work on a claim or source record, name the owning surface and pinned public evidence. Keep the claim, evidence, mapping, implementation and validation states separate; document review does not change executable validation status

For review, pin the revision actually examined. Use public role labels and put only traceable, permitted evidence in the PR; same-producer checks and independent review are distinct

按需更新说明归属文件及固定版本的公开证据，不代替既有周期交付；评审标明实际核对的版本，使用可公开的角色称谓；同一产出者的自查不等于独立核验

## Security, privacy, license, and attribution

Follow `SECURITY.md` for sensitive reports. Do not publish credentials, private data, or exploit details requiring coordinated disclosure.

Contributions to repository-owned work are submitted under the current `LICENSE`. Third-party sources retain their own attribution and licensing. Git/PR history remains the source of contribution attribution.

## Repository infrastructure

See the [GitHub contribution and automation index](.github/INDEX.md) for the local template, workflow and maintenance boundaries. The repository-root README remains the public project entry point.
