# Agent Foundations maintenance contract / 长期维护契约

Status: `CANONICAL_PUBLIC_MAINTENANCE_CONTRACT`

Effective: 2026-09-17

## Scope / 范围

This contract governs the verified-core maintenance/control plane: native producer-generated research inputs as repository evidence, including current GPT Native prospective records and retained historical Jules records, verified-core admission, Independent Review, Independent GPT recovery/repair, cadence interpretation, validator/checker ownership, concurrency, and delivery discipline.

It does not by itself authorize changes to historical `docs/**`, domain claim maps, sources, schemas, runtime/dependency surfaces, `.github/**`, private producer-side task controls, or generated research content. Those surfaces may be read as evidence and changed only when the current owning repository authority or maintainer explicitly makes them part of a repair.

本契约负责可验证核心的维护/控制平面：当前 GPT Native 与历史 Jules 等原生生产者的研究产物均作为带独立来源身份的仓库证据，核心准入、独立审核、Independent GPT 恢复/修复、周期解释、验证器职责、并发和交付纪律仍分别适用，本契约不授权改写历史研究流或重建私有生产者控制

## Research cadence and admission / 科研周期与准入

A Daily research chunk records source identity, version/date/authors, source surface, claims, and limitations. Weekly cascade/conflict audits identify inheritance, duplicate identities, contradiction, and status promotion. Monthly blueprints remain provisional until the natural month ends. A historical `docs/**` chunk does not enter the verified core merely because generation succeeded.

A 30-day provisional ledger may summarize 30 logical dates, but it is not a natural-month seal. Keep `MONTH_OPEN` until the final calendar date is retained or explicitly classified as missing after it becomes due.

Verified-core admission requires canonical source deduplication plus five independent axes: Claim State, Evidence Level, Mapping State, Implementation State, and Validation State. Paper truth does not imply mapping relevance; mapping does not imply implementation; implementation does not imply validation. `STATIC_CHECKED` is documentary structure evidence, not experimental reproduction.

Canonical source identity is based on stable identifiers such as normalized arXiv identity, not date or revisit. Version, submission date, authors, and inspected source surface must be checked independently. Abstract-only inspection is `ABSTRACT_SUPPORTED`; unverified theorem/formula text cannot be promoted. English and Chinese counterparts must carry equivalent five-axis states and limitations.

## 2026-10-26 forward producer reconciliation / 后向历史保留与前向生产者归属

Status: `CURRENT_CONTROL_PLANE_RECONCILIATION / OCT25_A2_RETAINED`

- The merged 2026-10-25 A2 relation at `historical-audits/2026-10/2026-10-25-a2-month-relation.md` (blob `3c7b95c356ead2a7aecb46033b2cd40f0c945841`) says `Original daily/weekly/monthly production: Jules` globally
- The 2026-10-25 bilingual native Daily input was merged through PR #327 (`docs/en/Collaboration_System.md` and `docs/zh/Collaboration_System.md`); that PR expressly declares `GPT Native prospective Daily research`, not a Jules execution
- Read producer identity from each dated Native input and its exact delivery provenance, rather than inheriting a single producer label from a month-level summary. The A2 maintenance author is an Independent GPT relation reviewer, not the native research producer
- Preserve earlier Jules-attributed artifacts and the original merged A2 text as point-in-time records. This forward interpretation is not an independent research run, external reproduction, validator PASS, source-registry promotion, or October natural-month close
- Subsequent A1/A2 and monthly handoffs must carry this explicit producer-boundary reconciliation without silently altering historical evidence

## Maintenance identity and concurrency / 维护身份与并发

A maintenance run is identified by repository, maintenance surface/task, logical period when applicable, producer, exact base `main` revision, and run identifier when one exists.

Before any write:

1. recover the default branch and fresh merged `main` SHA;
2. inspect relevant open pull requests and active maintenance branches;
3. identify the owning verified-core maintenance/control file and direct synchronized projections;
4. check whether the same logical repair already exists or has merged;
5. refresh assumptions if `main` advances materially.

If another live PR or branch owns the same maintenance surface or logical period, use `COORDINATE` instead of creating a parallel repair. Never create or mutate a branch merely to test write permission.

## Correction, authority, and history / 纠错、权威与历史

Preserve historical generated text. Use errata for factual metadata, reconciliation for cross-record conflict/duplication, and retirement for superseded identities. Authority order for verified-core claim interpretation remains: targeted erratum/reconciliation; `SOURCES.md`; `EVIDENCE.md`/`PROVENANCE.md`/`REVIEW.md`; domain verified-core claims; historical `docs/**` stream.

For maintenance/control-plane state, use current merged `main` and the most specific current owning contract before historical audit records, prior handoffs, or model recollection.

Legacy `CONCEPTUAL_MAPPING` maps to `DESIGN_ANALOGY`. Legacy implementation `EVIDENCE_INSUFFICIENT` maps to `NOT_IMPLEMENTED` or `REFERENCE_ONLY`; legacy test status maps to `NOT_TESTED`. Evidence level is assigned from source type and inspected surface, never guessed from a legacy label.

Historical record != current state. Current path presence != earlier execution. Later success != earlier success. Correction != history rewrite. Unknown remains unknown.

Native producer-generated research is repository input and is not self-authenticating. Historical Jules research retains Jules provenance; GPT Native prospective research retains its distinct producer identity and does not retroactively replace Jules. The verified-core validator checks declared structural/documentary surfaces only. Independent Review calibrates interpretation. Independent GPT may recover maintenance state and prepare bounded repairs. A human maintainer reviews and merges.

Private producer task prompts, repository memory, credentials, and hidden reasoning are not reconstructed into public repository files by default. This repository currently has no public `AGENTS.md`; do not infer one from private automation or prior conversations.

## Validator and execution boundary / 验证器与执行边界

`FOUNDATION/validate.py` and `FOUNDATION.test_contract` provide revision-scoped repository evidence only when actually executed.

Keep distinct:

```text
validator contract reviewed != validator executed
validator exited 0 != semantic truth
workflow file exists != workflow ran
current file exists != historical producer consumed it
```

An unrun validator, test, command, or workflow is `NOT_EXECUTED`. Do not convert document inspection into PASS.

### Executable check coverage / 可执行检查覆盖范围

The current [validator](validate.py), [contract tests](test_contract.py) and [claim schema](claim.schema.json) have different responsibilities. Interpret an executed command against the actual code path rather than treating the commands as interchangeable

| Check | Current implementation and test coverage | What the check does not establish |
| --- | --- | --- |
| `python FOUNDATION/validate.py` | Reads the current required files, schema vocabulary, source registry, domain blocks and root workflow files. No comparison base is supplied | Changed-path compliance against main, theorem correctness, full JSON Schema validation or runtime behavior |
| `python FOUNDATION/validate.py --base-ref origin/main` | Adds `git diff --name-only origin/main...HEAD` and exact protected-path intersection; repeatable `--allow-protected` allowances normalize path separators only | Uncommitted and untracked working-tree changes; permission to edit protected files; remote branch protection or required checks |
| `python -m unittest FOUNDATION.test_contract -v` | Existing ParsingTests assert Claim boundaries, canonical axis rejection, source-block boundaries, duplicate source IDs and a full-SHA action-reference example; SchemaTests checks schema declaration and closed top-level properties; ProtectedPathTests use mocked changed paths; ReadmeNarrativeTests check banned phrases, ordered links, tokens and bilingual heading shape | Comprehensive Git integration, exhaustive Markdown or workflow parsing, translation equivalence, remote source validity or independent scientific replication |

The action-reference checker uses the line-oriented `USES_RE`, on direct `*.y*ml` files in `.github/workflows`. Detected local references beginning with `./` are exempt; other detected references must match the full 40-character lowercase hexadecimal SHA format. This test is a reference-format check, not an Actions execution receipt. The present [Pages workflow](../.github/workflows/deploy-pages.yml) copies `index.html` and `docs/` into the published artifact and is triggered by pushes to main or manual dispatch, not a contract-test workflow. The separate [documentary-contract workflow](../.github/workflows/verify-foundation-contracts.yml) runs the existing `FOUNDATION/validate.py` current-tree checks and `FOUNDATION.test_contract` tests on relevant changes; comparison-aware scope checks retain their separate documented interpretation

Run structural checks on the exact proposed HEAD, inspect `git status --porcelain` separately for working-tree changes, and record the actual base and complete return statuses when checking delivery scope. A mocked path test is not a real Git diff; a Pages build is not execution of the Foundation tests

当前 validator、测试与 Schema 各有边界：不提供比较基线时不执行保护路径检查；提供基线时仅检查基线至 HEAD 的三点 Git 差分，显式豁免仅按路径匹配，不检查未提交或未追踪文件；应另行核对工作树状态；现有测试覆盖声明分块、五轴拒绝、来源分块及重复 ID、Action 引用示例、Schema 声明、模拟保护路径和 README 结构，不等于完整 Git 集成、语义验真或实验复现；Workflow 引用扫描为直接目录中匹配行格式的静态检查，亦不等于在线执行；当前 Pages 构建并未运行 Foundation 合同测试，不能用页面发布通过替代对应检查

## Independent maintenance decision / 独立维护判定

Use repository truth first:

- no confirmed maintenance defect or drift → `NO_CHANGE_REQUIRED`; no activity-only commit/branch/PR;
- confirmed maintenance defect with safe local ownership → `REPAIR`;
- overlapping live ownership → `COORDINATE`;
- missing authority, unrecoverable state, or unsafe delivery boundary → `BLOCKED`.

`HEALTHY` or `NO_CHANGE_REQUIRED` applies only to the reviewed maintenance surface and is not a universal correctness certificate.

## Delivery, rollback, and escalation / 交付、回滚与升级

For a justified maintenance repair:

1. branch from exact fresh `main`;
2. change only the owning maintenance/control file(s) and direct synchronized projections;
3. preserve failed, missing, provisional, blocked, non-canonical, insufficient-evidence, and unknown states;
4. run available targeted validation supported by the actual environment;
5. refresh current `main` and overlap state before delivery;
6. inspect the aggregate `main...branch` diff;
7. open one Draft PR and stop for maintainer review.

Done requires unique source identity where relevant, complete five-axis state where admission is in scope, bilingual equivalence where affected, aligned authority links, retained conflicts, a clean aggregate maintenance diff, actual validation results for checks that ran, and explicit `NOT_EXECUTED` for checks that did not.

Do not push directly to `main`, rewrite history, force-push, auto-merge, or silently promote generated research into verified-core knowledge.

Revert the maintenance commit if validation or authority links regress. Escalate unresolved identity, author/version conflict, semantic translation mismatch, status promotion, overlapping ownership, or unsafe delivery to human review.

Final doctrine and merge authority remains with the maintainer.


## 2026-10-04 special closeout — Daily/Weekly to verified core

This special maintenance pass closes the S57 research path without collapsing generation into implementation.

Observed repository sequence:

- Daily research PR #242 registered S57 and added bilingual generated research material.
- Weekly PR #244 preserved the bilingual research sections and performed a bounded documentary cascade.
- Current source registry retains S57 as one canonical source identity.
- Current verified core admits AF-COLLAB-006 as a bounded documentary claim.
- Repository implementation remains `REFERENCE_ONLY`.
- Repository validation remains `NOT_TESTED`.
- Validator execution by this special closeout is `NOT_EXECUTED`.

The following remain permanent boundaries:

```text
RESEARCH_GENERATION
!= SOURCE_REGISTRATION
!= VERIFIED_CORE_ADMISSION
!= IMPLEMENTATION
!= VALIDATION

AGREEMENT
!= TRUTH

DOCUMENTARY_CASCADE
!= RUNTIME_COMPATIBILITY
```

No historical Daily or Weekly artifact is rewritten by this closeout.
