> [!NOTE]
> **Current architecture interpretation — 2026-09-18**
> - **Subject class:** `SUBJECT / CLAIM MAP`
> - **Role:** Current memory research/evidence map
> - **Authority:** Current repository-native authority for Memory lifecycle, prospective-memory limits, provenance-before-persistence, compaction fidelity and versioned correction
> - **Current meaning:** Read every claim through its explicit claim/evidence/mapping/implementation/validation fields and current repository-realization boundary. Historical research and external literature remain evidence inputs rather than automatic capability promotion
> - **Evidence / implementation boundary:** External literature, documentary support, schema/validator presence or a current path never upgrades local implementation or validation state automatically
> - **Cross-document relation:** ARCHITECTURE provides whole-system boundaries; SOURCES/EVIDENCE/PROVENANCE/REVIEW provide identity, semantics and disposition without collapsing into runtime capability
> - **Update trigger:** Update when memory claims/evidence mapping or repository realization materially changes
> - **Preservation rule:** Existing claim text, source history and dated examples remain in the same file. This pass clarifies current authority and repairs confirmed drift without rewriting historical evidence

# Memory System / 记忆系统

## Source-bound interpretation / 原文证据边界

**EN.** The historical 0.1-second positive-pair assumption and feature-only retention proposal do not establish entity identity, provenance or current validity. AF-MEM-001/003/005 retain their documentary boundaries.

**ZH.** 原 0.1 秒正样本配对假设与仅特征保留提案不证明实体身份、来源或现行有效性；AF-MEM-001/003/005 保持文档边界

[English source reading](../docs/en/Memory_System.md#current-memory-worked-boundary) · [中文源码解读](../docs/zh/Memory_System.md#current-memory-worked-boundary)

Current interpretation of the preserved theory text, not a new experiment or claim-state update / 仅对保留理论原文作现行解释，不新增实验或更新声明状态

## Repository realization boundary / 本仓实现边界

Agent Foundations does **not** implement an agent-memory runtime, vector store, retrieval service, compaction engine, consolidation service, retention engine, or cross-session memory service.

The claims below are research/evidence maps. Their implementation and validation fields describe the local repository state; external literature does not upgrade those fields automatically.

本仓没有实现 Agent memory runtime、vector store、retrieval service、compaction engine、consolidation service、retention engine 或 cross-session memory service；下列 Claim 属于研究/证据映射，本地实现与验证状态以明确字段为准

## AF-MEM-001 — Memory is a lifecycle / 记忆是生命周期

- **State / 状态:** `SUPPORTED`
- **Evidence / 证据:** `E3_REPRODUCIBLE_PREPRINT`
- **Mapping / 映射:** `CANDIDATE_MECHANISM`
- **Implementation / 实现:** `NOT_IMPLEMENTED`
- **Validation / 验证:** `NOT_TESTED`
- **Sources / 来源:** S09

**EN.** Agent memory includes selection, ingestion, provenance, scope, retrieval, anticipation, compaction, consolidation, retention, and deletion. A vector store alone does not implement this lifecycle.

**ZH.** 智能体记忆包含选择、摄取、来源、作用域、检索、预期、压缩、合并、保留和删除；单一向量库不等于完整记忆生命周期

**Scope and limits / 范围与局限:** S09 reports a specific reference implementation; this repository has none. / S09 报告的是特定参考实现，本仓没有对应实现

## AF-MEM-002 — Prospective memory remains fallible / 前瞻记忆仍会失败

- **State / 状态:** `SUPPORTED`
- **Evidence / 证据:** `E2_PEER_REVIEWED`
- **Mapping / 映射:** `COUNTEREVIDENCE`
- **Implementation / 实现:** `REFERENCE_ONLY`
- **Validation / 验证:** `STATIC_CHECKED`
- **Sources / 来源:** S08

**EN.** PM-Bench reports substantial failure on delayed intentions even in its strongest tested configuration. Reliable recall cannot be inferred from context length, retrieval availability, or a single benchmark score.

**ZH.** PM-Bench 表明，即便最强测试配置在延迟意图任务上仍存在显著失败；不能从上下文长度、可用检索或单个基准分数推断可靠记忆

**Scope and limits / 范围与局限:** The numerical result belongs to the paper’s models, configurations, and metric. `STATIC_CHECKED` here is documentary/source review only. / 数值结果只属于论文所测模型、配置和指标；此处 `STATIC_CHECKED` 仅指文档/来源核对

## AF-MEM-003 — Provenance precedes persistence / 持久化之前先有来源

- **State / 状态:** `PROPOSED`
- **Evidence / 证据:** `E1_PRIMARY_STANDARD`
- **Mapping / 映射:** `DIRECT_REQUIREMENT`
- **Implementation / 实现:** `NOT_IMPLEMENTED`
- **Validation / 验证:** `NOT_TESTED`
- **Sources / 来源:** S01, S02

**EN.** A memory record should carry origin, actor, time, scope, confidence, transformation history, retention rule, and revocation state before it becomes durable or influences a privileged action.

**ZH.** 记忆记录在持久化或影响高权限动作前，应携带来源、参与者、时间、作用域、置信度、变换历史、保留规则和撤销状态

**Scope and limits / 范围与局限:** This is a proposed memory-record contract. Agent Foundations does not implement the persistence layer. / 这是候选记忆记录契约；Agent Foundations 没有实现对应持久化层

## AF-MEM-004 — Compaction requires fidelity checks / 压缩需要保真检查

- **State / 状态:** `PROPOSED`
- **Evidence / 证据:** `E1_PRIMARY_STANDARD`
- **Mapping / 映射:** `CANDIDATE_MECHANISM`
- **Implementation / 实现:** `NOT_IMPLEMENTED`
- **Validation / 验证:** `NOT_TESTED`
- **Sources / 来源:** S03, S09

**EN.** Compaction is a lossy transformation unless critical constraints, unresolved decisions, evidence links, and deferred intentions survive explicit checks. Token reduction alone is not success.

**ZH.** 若关键约束、未决决定、证据链接和延迟意图没有通过明确检查，压缩就是有损变换；仅减少 Token 不代表成功

**Scope and limits / 范围与局限:** This repository has no compaction implementation or task-specific fidelity benchmark. / 本仓没有压缩实现，也没有对应任务级保真 benchmark

## AF-MEM-005 — Versioning enables correction, not correctness / 版本化支持纠错而非自动正确

- **State / 状态:** `PROPOSED`
- **Evidence / 证据:** `E1_PRIMARY_STANDARD`
- **Mapping / 映射:** `DIRECT_REQUIREMENT`
- **Implementation / 实现:** `NOT_IMPLEMENTED`
- **Validation / 验证:** `NOT_TESTED`
- **Sources / 来源:** S01, S02

**EN.** Append-only revisions, explicit supersession, rollback, and deletion tombstones make memory changes inspectable. They do not decide which version is true; validation and authority rules remain necessary.

**ZH.** 追加式修订、明确替代、回滚和删除墓碑使记忆变更可检查，但不会自动决定哪个版本为真；仍需验证和权限规则

**Scope and limits / 范围与局限:** This is a proposed lifecycle principle; Agent Foundations has no memory-versioning runtime. / 这是候选生命周期原则；Agent Foundations 没有 memory-versioning runtime

## 2026-11-15 state and provenance research model / 记忆状态与来源模型

The existing AF-MEM claims permit a **candidate lifecycle** rather than a claimed repository engine:

`candidate -> provenance_checked -> admitted_to_scoped_memory -> retrieved_for_task -> compacted_or_superseded -> retained_or_tombstoned`.

Each arrow would require a separately specified input, authority and failure outcome in an implementing system. In particular, "retrieved" says only that a storage/search mechanism surfaced a record; it does not prove source truth, current applicability or authorization to act. "Compacted" does not prove the critical source-role and delegation boundary survived compression. "Tombstoned" expresses a logical lifecycle record, not a guarantee of physical deletion from backups or downstream copies.

**Counterexample / 反例：** a memory summary containing a forged `[User]:` line can preserve literal words while losing the authenticated origin channel. If the downstream harness trusts the flattened role string, byte-level text fidelity is insufficient for authority fidelity. The appropriate research question is whether the representation preserves both **content and authenticated role/provenance** under retrieval and compaction, not whether the summary looks fluent.

**Evaluation object:** source/actor identity, trust/authority role, document/content version, retrieval time, scope/expiry, derived-from chain, correction/tombstone state, and reconstruction evidence. `AF-MEM-001` through `AF-MEM-005` remain literature-backed documentary claim maps. `FOUNDATION/**` has no local ingestion, retrieval, vector-store, compaction, consolidation or deletion implementation; no test has been run by this amendment.

<a id="2026-12-10-evidence-boundary"></a>
## 2026-12-10 documentary comparator / 文献对照

**Text import is not state recovery / 可见文本导入不等于状态恢复** · Existing claim context: AF-MEM-001, AF-MEM-003, AF-MEM-005

Keep a receipt for source session and revision, admitted projection, and omitted record classes. Compare visible records by identity and order, then independently check state bindings and present authority. For effects check the authoritative destination, not the imported conversation; a missing receipt stays unknown.

记录来源会话及版本、实际导入的投影、未纳入的记录类别。先按身份和顺序对比可见记录，再独立核对状态绑定与现有授权；外部效果按权威接收侧核对，不从导入对话里推断，缺回执就保留未知

[Versioned external source](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.6) · [English analysis](../docs/en/Memory_System.md#2026-12-10-evidence-boundary) · [中文论证](../docs/zh/Memory_System.md#2026-12-10-evidence-boundary)

Source-bounded interpretation only; no claim-map status, runtime boundary or verification status changed / 仅作有界文献解释，不变更声明图谱、运行时或验证状态


## 2026-12-30 original theory source reread / 原始理论文献复核

The predictive-window mechanism entered both theory documents in [5041cce](https://github.com/lostlight530/agent-foundations/commit/5041ccefb9777cc6214a11374c35ce510e01622b), explicitly coauthored by Jules. The reread of [canonical S63 v3, Assumptions 1–3 and Theorem 2](https://arxiv.org/html/2410.23574v3#Thmtheorem2) shows that the result depends on smooth, strongly convex, Lipschitz cost terms; a bounded convex feasible set; and bounded approximation error. Equation (12) separates decaying initialization regret from residual smoothing and feasible-set terms. The history length of decisions in the loss and the look-ahead prediction window are distinct mathematical parameters; neither is a token-context window or persistent memory capacity. Separately, [S42 v2](https://arxiv.org/abs/2309.12673v2) has version date 2023-11-29 rather than 2023-09-22, and [S61 v3](https://arxiv.org/abs/2410.19450v3) is by Hai Zhong, Xun Wang, Zhuoran Li and Longbo Huang (2026-03-04). Interpret historical bibliographic labels through the registry correction, not as changed original retrieval metadata. A future memory experiment would have to define its decision cost, comparator and prediction-access regime before importing the bound; no implementation of Algorithm 1 or local benchmark is present.

预测窗口机制于 [5041cce](https://github.com/lostlight530/agent-foundations/commit/5041ccefb9777cc6214a11374c35ce510e01622b) 同时进入双语理论文档，提交明确记录 Jules 为共同作者，重读 [canonical S63 v3 假设 1–3 与定理 2](https://arxiv.org/html/2410.23574v3#Thmtheorem2)，该结果依赖光滑、强凸、Lipschitz 成本函数，有界凸可行域以及有界近似误差，式（12）区分随预测长度衰减的初始化遗憾与平滑、可行域残余项，损失中的历史决策长度与前瞻预测窗口是不同数学参数，均不等于 token 上下文窗口或持久记忆容量；此外 [S42 v2](https://arxiv.org/abs/2309.12673v2) 版本日期为 2023-11-29 而非 2023-09-22，[S61 v3](https://arxiv.org/abs/2410.19450v3) 作者为 Hai Zhong、Xun Wang、Zhuoran Li、Longbo Huang，版本日期 2026-03-04，历史字段应依登记表纠正解释而非回写为当时采集事实，未来若检验记忆设计需先定义决策成本、比较对象及预测获取条件，本仓未实现算法 1 或对应基准

The paper's theorem text and assumptions were reread in the fixed-version HTML; no independent theorem derivation, paper experiment reproduction or local runtime validation was performed. Commit coauthorship is historical delivery provenance, not an upstream retrieval receipt. Existing Claim IDs and five-axis statuses are unchanged.

本次读取固定版本 HTML 中的定理正文与假设，未独立推导定理、复现论文实验或验证本仓运行时，共同作者信息仅为历史交付溯源，不代表上游采集回执，既有声明 ID 与五轴状态不变
