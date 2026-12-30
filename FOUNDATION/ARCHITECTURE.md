> [!NOTE]
> **Current architecture interpretation — 2026-09-18**
> - **Subject class:** `ARCHITECTURE`
> - **Role:** Current verified-core architecture map
> - **Authority:** Current repository-native authority for Architecture, repository-realization boundary, AF-ARCH claims and implementation-state separation
> - **Current meaning:** Read every claim through its explicit claim/evidence/mapping/implementation/validation fields and current repository-realization boundary. Historical research and external literature remain evidence inputs rather than automatic capability promotion
> - **Evidence / implementation boundary:** External literature, documentary support, schema/validator presence or a current path never upgrades local implementation or validation state automatically
> - **Cross-document relation:** ARCHITECTURE provides whole-system boundaries; SOURCES/EVIDENCE/PROVENANCE/REVIEW provide identity, semantics and disposition without collapsing into runtime capability
> - **Update trigger:** Update when durable system architecture or local realization boundaries materially change
> - **Preservation rule:** Existing claim text, source history and dated examples remain in the same file. This pass clarifies current authority and repairs confirmed drift without rewriting historical evidence

# Architecture Principles / 架构原则

## Source-bound interpretation / 原文证据边界

**EN.** The historical English gradient-vector description and the Chinese Fisher-spectrum wording do not establish one formal metric; the existing AF-ARCH-002/003/004 states distinguish proposed controls, theorem scope and evaluator evidence.

**ZH.** 历史英文梯度向量场与中文费舍尔谱表述尚未建立统一正式指标；AF-ARCH-002/003/004 分别规定候选控制、定理范围与评估证据

[English source reading](../docs/en/Architecture_Principles.md#current-architecture-worked-boundary) · [中文源码解读](../docs/zh/Architecture_Principles.md#current-architecture-worked-boundary)

Current interpretation of the preserved theory text, not a new experiment or claim-state update / 仅对保留理论原文作现行解释，不新增实验或更新声明状态

## AF-ARCH-001 — System boundary / 系统边界

- **State / 状态:** `SUPPORTED`
- **Evidence / 证据:** `E1_PRIMARY_STANDARD`
- **Mapping / 映射:** `DIRECT_REQUIREMENT`
- **Implementation / 实现:** `REFERENCE_ONLY`
- **Validation / 验证:** `STATIC_CHECKED`
- **Sources / 来源:** S01, S03

**EN.** An evaluated agent is the complete configured system: model, instructions, tools, permissions, memory, control loop, safeguards, retries, budgets, environment, and scoring procedure. Model identity alone is insufficient to reproduce or compare an agent result.

**ZH.** 被评估的智能体是完整配置系统：模型、指令、工具、权限、记忆、控制循环、防护、重试、预算、环境和评分过程；仅凭模型名称不足以复现或比较智能体结果

**Scope and limits / 范围与局限:** This is an evaluation/documentation boundary. The repository does not contain an agent runtime. / 这是评估与文档边界；本仓不包含智能体运行时

## AF-ARCH-002 — Deterministic shell, stochastic component / 确定性外壳与随机组件

- **State / 状态:** `PROPOSED`
- **Evidence / 证据:** `E1_PRIMARY_STANDARD`
- **Mapping / 映射:** `CANDIDATE_MECHANISM`
- **Implementation / 实现:** `NOT_IMPLEMENTED`
- **Validation / 验证:** `NOT_TESTED`
- **Sources / 来源:** S01, S02, S03

**EN.** Deterministic validation, schemas, permissions, budgets, idempotency keys, and state transitions can constrain an agent without making the underlying model deterministic. The correct engineering claim is bounded behavior at enforced interfaces, not deterministic cognition.

**ZH.** 确定性验证、Schema、权限、预算、幂等键和状态迁移可以约束智能体，但不会使底层模型变成确定性系统；正确工程表述是“在强制接口上约束行为”，而不是“确定性认知”

**Scope and limits / 范围与局限:** This is a proposed architecture principle only; Agent Foundations does not implement the described runtime controls. / 这只是候选架构原则；Agent Foundations 未实现这些运行时控制

## AF-ARCH-003 — Theorem scope is not agent scope / 定理适用域不等于智能体适用域

- **State / 状态:** `SUPPORTED`
- **Evidence / 证据:** `E2_PEER_REVIEWED`
- **Mapping / 映射:** `COUNTEREVIDENCE`
- **Implementation / 实现:** `REFERENCE_ONLY`
- **Validation / 验证:** `STATIC_CHECKED`
- **Sources / 来源:** S10, S11

**EN.** RAFA’s regret result and CHMAS’s convergence result apply under their stated formal models and assumptions. They do not establish convergence, safety, or sample efficiency for arbitrary LLM-agent deployments.

**ZH.** RAFA 的遗憾界和 CHMAS 的收敛结果只在各自形式模型与假设下成立，不能证明任意 LLM 智能体部署的收敛性、安全性或样本效率

**Scope and limits / 范围与局限:** Exact assumptions must accompany any reused formula or bound. `STATIC_CHECKED` here is documentary/source review, not a local runtime experiment. / 复用公式或边界必须保留精确假设；此处 `STATIC_CHECKED` 仅指文档/来源核对，不是本地运行时实验

## AF-ARCH-004 — Evaluators create evidence, not truth / 评估器产生证据而非真理

- **State / 状态:** `SUPPORTED`
- **Evidence / 证据:** `E1_PRIMARY_STANDARD`
- **Mapping / 映射:** `DIRECT_REQUIREMENT`
- **Implementation / 实现:** `REFERENCE_ONLY`
- **Validation / 验证:** `STATIC_CHECKED`
- **Sources / 来源:** S03, S04, S05, S17

**EN.** Executable evaluators, trace inspection, and independent review can strengthen a claim. Their coverage, false positives, false negatives, contamination, reward hacking, and evaluation awareness remain part of the result.

**ZH.** 可执行评估器、轨迹检查和独立评审可以增强证据，但其覆盖率、误报、漏报、污染、奖励投机和评估意识仍属于结果的一部分

**Scope and limits / 范围与局限:** Passing a finite evaluator establishes only the tested properties; this repository's validator is structural/documentary, not an agent evaluator. / 通过有限评估器只证明被检查属性；本仓自身 validator 属于结构/文档检查器，并不是智能体评估器

## AF-ARCH-005 — Constitutions are governed policies / 宪法是受治理的策略

- **State / 状态:** `SUPPORTED`
- **Evidence / 证据:** `E1_PRIMARY_STANDARD`
- **Mapping / 映射:** `DESIGN_ANALOGY`
- **Implementation / 实现:** `REFERENCE_ONLY`
- **Validation / 验证:** `STATIC_CHECKED`
- **Sources / 来源:** S06, S07, S16

**EN.** Natural-language constitutions and policies can shape behavior, yet compliance is empirical and revision remains necessary. Policy generation and policy following are different capabilities.

**ZH.** 自然语言宪法和策略可以塑造行为，但遵循程度必须通过实证评估，且需要持续修订；策略生成与策略遵循是不同能力

**Scope and limits / 范围与局限:** A document is neither a runtime guard nor a safety proof; this repository does not implement a constitution-execution engine. / 文档既不是运行时防护，也不是安全证明；本仓没有实现宪法执行引擎

## AF-ARCH-006 — Release claims require reconstructable records / 发布声明需要可重建记录

- **State / 状态:** `PROPOSED`
- **Evidence / 证据:** `E1_PRIMARY_STANDARD`
- **Mapping / 映射:** `DIRECT_REQUIREMENT`
- **Implementation / 实现:** `PARTIAL_PROTOTYPE`
- **Validation / 验证:** `STATIC_CHECKED`
- **Sources / 来源:** S01, S03, S18

**EN.** A release claim should identify the relevant tree/revision, configuration, fixtures or evidence inputs, commands/results where they actually exist, metrics, and limitations. The repository's current partial prototype is its structured evidence/document core, not a release orchestrator.

**ZH.** 发布声明应标识相关代码树/版本、配置、夹具或证据输入，以及真实存在时的命令/结果、指标与局限；本仓当前的部分原型是结构化证据/文档核心，而不是发布编排器

**Scope and limits / 范围与局限:** `claim.schema.json`, domain claim documents, source registry, provenance records, validator, and arXiv helper support documentary reconstruction only; they do not reproduce external experiments or execute an agent runtime. / `claim.schema.json`、领域声明、来源登记、溯源记录、validator 与 arXiv helper 只支持文档型重建，不复现外部实验，也不执行智能体运行时

## Repository realization / 本仓真实实现

The six architecture claims above are theory/evidence statements. Agent Foundations itself is implemented primarily as documentary and provenance infrastructure.

| Repository surface | Actual repository function | Evidence boundary |
|---|---|---|
| `ARCHITECTURE.md`, `MEMORY.md`, `TOOLS.md`, `COLLABORATION.md` | structured domain claim maps with stable Claim IDs and explicit implementation states | claims remain bounded by their source/evidence fields |
| `claim.schema.json` | machine-readable claim-record vocabulary/enums | schema validity is structural, not semantic truth |
| `validate.py` | required-file, Claim-ID/metadata, contiguous source-range/reference, restricted-overclaim, action-reference and protected-path checks | does not verify theorem meaning, formula accuracy, source-version identity, or agent behavior |
| `arxiv_probe.py` | arXiv identity and submission-history version/date helper | bibliographic identity only; does not verify theorem semantics |
| `SOURCES.md` | canonical contiguous source registry; recover the current highest `Sxx` from this file rather than hard-coding a historical ceiling | source registration does not imply implementation |
| `EVIDENCE.md`, `PROVENANCE.md`, `REVIEW.md` | public claim/evidence/provenance/review semantics | documentary interpretation only |
| August errata | explicit corrections to historical generated research | correction does not rewrite original generation history |

Current repository-wide implementation classification:

`DOCUMENTARY_AGENT_FOUNDATION_WITH_STRUCTURED_EVIDENCE_AND_PROVENANCE_SUPPORT`

not:

`IMPLEMENTED_AUTONOMOUS_AGENT_RUNTIME`.

## 2026-11-15 system-level evaluation boundary / 系统级评估边界

**EN — Concrete unit of comparison.** AF-ARCH-001 is stronger when the evaluated object is represented as a versioned configuration tuple rather than a model string:

`(model and version, system/developer instructions and their revisions, harness/control loop, tools and tool versions, delegated authorities, memory snapshot, environment, retry/timeout/budget policy, evaluator and scoring policy)`.

A single missing component can invalidate a cross-run attribution claim: equal model IDs with different tool permissions are different agent systems; equal prompts under different evaluator versions may produce scores that are not directly comparable. This is an **evaluation method and proposed record design**, not an implementation provided by this repository.

**ZH — 不可跨越的证明对象，** AF-ARCH-002 的 deterministic shell 是候选工程约束：可确定的输入检查或授权接口，并不意味着模型推理路径确定，更不意味着开放环境中任务结果必然相同，AF-ARCH-003 要求区分数学定理的变量、假设、概率事件、结论对象与真实 Agent 任务的状态和副作用，若没有将任务行为映射进定理对象的明确定义及验证，不能把定理结论升级为端到端保证

**Falsification questions / 反证问题：** Can a model/version-constant system with different authority or memory produce a different result? Does a proposed invariant still hold under timeout, tool error, stale authorization or evaluator drift? What is the controlled variable, counterexample and observability surface? Record failures as potential disconfirming evidence rather than rewriting the intended theorem.

**Repository realization:** `FOUNDATION/claim.schema.json`, `validate.py`, the domain documents and `SOURCES.md` offer documentary representation/structural checking. They do not implement any of these agent-system transitions or mathematically certify convergence. This section does not create new `AF-ARCH-*` claims or change their five-axis statuses.

<a id="2026-12-10-evidence-boundary"></a>
## 2026-12-10 documentary comparator / 文献对照

**Compare configured systems, not model names / 比较已配置系统，而不是模型名** · Existing claim context: AF-ARCH-001, AF-ARCH-004

Under a model-constant comparison, pin the SDK/harness and entry path, resolved provider and model, explicit budget and counter semantics, stop condition, task inputs, tool policies, and evaluator revision. Report budget exhaustion separately from task failure. If the harness paths account for calls or handoffs differently, retain separate cohorts rather than pooling their scores.

固定模型比较时，也要固定 SDK／harness 与入口、解析后的提供方与模型、实际预算和计数规则、终止条件、任务输入、工具策略及评估器版本；预算耗尽单独记录，不并入任务失败。不同入口若以不同方式统计调用或交接，就分组报告，不合并分数

[Versioned external source](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.6) · [English analysis](../docs/en/Architecture_Principles.md#2026-12-10-evidence-boundary) · [中文论证](../docs/zh/Architecture_Principles.md#2026-12-10-evidence-boundary)

Source-bounded interpretation only; no claim-map status, runtime boundary or verification status changed / 仅作有界文献解释，不变更声明图谱、运行时或验证状态


## 2026-12-30 original theory source reread / 原始理论文献复核

The original PIN research chunk was delivered in [8938d1e](https://github.com/lostlight530/agent-foundations/commit/8938d1eba596d899c2161c6489d48e072a6d48d2), whose commit records Jules as coauthor. The present reread of [S60 v1, Theorem 2](https://arxiv.org/html/2410.22820v1#Thmtheorem2) identifies a stationary-distribution result for finite-state pairwise interaction network models on asymptotically totally mixing interaction networks. Its conclusion takes the population-size limit first (liminf), then the perturbation parameter to zero; for every positive threshold the stationary probability of the specified low-dissipation region tends to one. This is not a finite-population trajectory convergence or deterministic safety guarantee. To relate this to an architecture quantitatively one would need an explicit finite state space, transition law, graph family and stationary-measure observable; none is supplied by the documentary validator. Separately, the historical AV-AIVAT entry links to [arXiv:2408.06362v1](https://arxiv.org/abs/2408.06362v1), whose actual title is Certain Aspects of Deferred Statistical Convergence of Sequences in Probabilistic Normed Spaces (26 July 2024). The link therefore cannot support the stated agent-evaluation claim. The existing [August 10 erratum](https://github.com/lostlight530/agent-foundations/blob/a0b264c578708fa1c717675073159a0376be826a/historical-audits/01-corrections-and-errata/2026-08-10--august-source-metadata--errata.md) already identifies the correct [arXiv:2608.06362v1](https://arxiv.org/abs/2608.06362v1), dated 2026-08-06. The present exact-version abstract reread confirms that identity and title, without establishing the original retrieval or independently reproducing the reported result.

原 PIN 研究片段见 [8938d1e](https://github.com/lostlight530/agent-foundations/commit/8938d1eba596d899c2161c6489d48e072a6d48d2)，提交元数据明确记录 Jules 为共同作者，本次重读 [S60 v1 定理 2](https://arxiv.org/html/2410.22820v1#Thmtheorem2)，它研究渐近全混合交互网络上有限状态成对交互网络模型的平稳分布，结论先取群体规模的下极限，再令扰动参数趋零，对任意正阈值，平稳分布落在指定低耗散区域的概率趋于一，不是有限群体轨迹收敛或确定性安全保证，若要定量映射为架构，需要明确定义有限状态空间、转移律、图族与平稳分布观测量，现有文档校验器均不提供；另有历史 AV-AIVAT 条目指向 [arXiv:2408.06362v1](https://arxiv.org/abs/2408.06362v1)，其真实标题为 Certain Aspects of Deferred Statistical Convergence of Sequences in Probabilistic Normed Spaces（2024-07-26），不能支持原智能体评估声明，现有[8 月 10 日勘误](https://github.com/lostlight530/agent-foundations/blob/a0b264c578708fa1c717675073159a0376be826a/historical-audits/01-corrections-and-errata/2026-08-10--august-source-metadata--errata.md) 已明确正确身份为 [arXiv:2608.06362v1](https://arxiv.org/abs/2608.06362v1)，版本日期为 2026-08-06，本次重读固定版本摘要确认题名及身份，不证明历史实际采集或独立复现

The paper's theorem text and assumptions were reread in the fixed-version HTML; no independent theorem derivation, paper experiment reproduction or local runtime validation was performed. Commit coauthorship is historical delivery provenance, not an upstream retrieval receipt. Existing Claim IDs and five-axis statuses are unchanged.

本次读取固定版本 HTML 中的定理正文与假设，未独立推导定理、复现论文实验或验证本仓运行时，共同作者信息仅为历史交付溯源，不代表上游采集回执，既有声明 ID 与五轴状态不变
