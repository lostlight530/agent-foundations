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

## Worked analytical boundary / 可计算的理论边界

**EN.** For the unit query (1,0), the unit vectors (1,0), (4/5,3/5), (3/5,4/5) have cosine scores 1, 4/5 and 3/5. If the first record is superseded, the second belongs to another entity and only the third is currently applicable, top-2 recall does not contain an eligible answer. Filter by exact entity identity, time and supersession under the actual request before interpreting the scores; for an earlier as-of time the eligible record may instead be the old one.

**ZH.** 单位查询 (1,0) 与单位向量 (1,0)、(4/5,3/5)、(3/5,4/5) 的余弦分别为 1、4/5、3/5；若第一条已替代、第二条属于另一实体、仅第三条当前适用，则 top-2 没有适格答案；需依据实际请求核验实体、时间和替代关系再解释排序，历史 as-of 查询可能反而适用旧记录

[English derivation](../docs/en/Memory_System.md#current-memory-worked-boundary) · [中文推导](../docs/zh/Memory_System.md#current-memory-worked-boundary)

This is a bounded mathematical example for AF-MEM-001, AF-MEM-003, AF-MEM-005; the existing claim identities, five-axis metadata and research history remain unchanged. It does not constitute an agent-runtime experiment / 这是针对既有声明的有界数学示例，不修改五轴状态或历史科研记录，不属于智能体运行时实测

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
