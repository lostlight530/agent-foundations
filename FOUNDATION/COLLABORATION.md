> [!NOTE]
> **Current architecture interpretation — 2026-10-04**
> - **Subject class:** `SUBJECT / CLAIM MAP`
> - **Role:** Current collaboration research/evidence map
> - **Authority:** Current repository-native authority for Collaboration topology, attribution, message contracts, consensus/coordination claims and their implementation/validation states
> - **Current meaning:** Read every claim through its explicit claim/evidence/mapping/implementation/validation fields and current repository-realization boundary. Historical research and external literature remain evidence inputs rather than automatic capability promotion
> - **Evidence / implementation boundary:** External literature, documentary support, schema/validator presence or a current path never upgrades local implementation or validation state automatically
> - **Cross-document relation:** ARCHITECTURE provides whole-system boundaries; SOURCES/EVIDENCE/PROVENANCE/REVIEW provide identity, semantics and disposition without collapsing into runtime capability
> - **Update trigger:** Update when collaboration claims, evidence mapping or repository realization materially changes
> - **Preservation rule:** Existing claim text, source history and dated examples remain in the same file. This pass clarifies current authority and repairs confirmed drift without rewriting historical evidence

# Collaboration System / 协作系统

## Source-bound interpretation / 原文证据边界

**EN.** The original W row/column-sum conditions concern averaging, not proof of global optimum or factual correctness. AF-COLLAB-005 and AF-COLLAB-006 retain separate subject and validation boundaries.

**ZH.** 原 W 的行列和条件针对平均迭代，不证明全局最优或事实正确；AF-COLLAB-005/006 保持共识对象及验证边界

[English source reading](../docs/en/Collaboration_System.md#current-collaboration-worked-boundary) · [中文源码解读](../docs/zh/Collaboration_System.md#current-collaboration-worked-boundary)

Current interpretation of the preserved theory text, not a new experiment or claim-state update / 仅对保留理论原文作现行解释，不新增实验或更新声明状态

## Repository realization boundary / 本仓实现边界

Agent Foundations does **not** implement a multi-agent collaboration runtime, inter-agent transport, consensus protocol, task arbiter, role router, or trajectory-capture service.

The claims below are research/evidence maps. `REFERENCE_ONLY` and `NOT_IMPLEMENTED` describe their local implementation state and must not be promoted by analogy, source prestige, or repeated discussion.

本仓没有实现多智能体协作运行时、Agent 间传输、共识协议、任务仲裁器、角色路由器或轨迹捕获服务；下列条目属于研究/证据映射，本地实现状态以每条 Claim 的明确字段为准

## AF-COLLAB-001 — Topology is a tradeoff, not an ideology / 拓扑是权衡而非信条

- **State / 状态:** `SUPPORTED`
- **Evidence / 证据:** `E2_PEER_REVIEWED`
- **Mapping / 映射:** `COUNTEREVIDENCE`
- **Implementation / 实现:** `REFERENCE_ONLY`
- **Validation / 验证:** `STATIC_CHECKED`
- **Sources / 来源:** S11

**EN.** Centralized, hierarchical, and decentralized coordination expose different failure, observability, latency, and consistency properties. CHMAS is a concrete counterexample to rejecting every central strategic component while retaining distributed tactical execution.

**ZH.** 中心化、分层和去中心化协作具有不同的故障、可观测性、延迟和一致性属性；CHMAS 是“保留分布式战术执行但不排除中心战略层”的具体反例

**Scope and limits / 范围与局限:** CHMAS results belong to its MARL setting and assumptions, not general LLM teams. `STATIC_CHECKED` here is documentary/source review only. / CHMAS 结果属于其 MARL 设置和假设，不代表一般 LLM 团队；此处 `STATIC_CHECKED` 仅指文档/来源核对

## AF-COLLAB-002 — Decentralization removes only specified single points / 去中心化只消除特定单点

- **State / 状态:** `SUPPORTED`
- **Evidence / 证据:** `E4_PREPRINT`
- **Mapping / 映射:** `COUNTEREVIDENCE`
- **Implementation / 实现:** `REFERENCE_ONLY`
- **Validation / 验证:** `STATIC_CHECKED`
- **Sources / 来源:** S12

**EN.** Removing a central dispatcher can remove one availability dependency, but semantic errors can still propagate through peer communication and topology. Resilience claims must name the failure model.

**ZH.** 移除中心调度器可以消除一个可用性依赖，但语义错误仍可能沿对等通信和拓扑传播；韧性声明必须明确故障模型

**Scope and limits / 范围与局限:** HalluProp estimates risk; it does not prove prevention or an Agent Foundations resilience property. / HalluProp 估计风险，并不证明能够阻止故障，也不证明 Agent Foundations 具有对应韧性

## AF-COLLAB-003 — Attribution requires preserved trajectories / 归因需要保留轨迹

- **State / 状态:** `SUPPORTED`
- **Evidence / 证据:** `E2_PEER_REVIEWED`
- **Mapping / 映射:** `CANDIDATE_MECHANISM`
- **Implementation / 实现:** `NOT_IMPLEMENTED`
- **Validation / 验证:** `NOT_TESTED`
- **Sources / 来源:** S13, S14

**EN.** Multi-agent failure localization needs ordered messages, tool calls, state changes, role assignments, and evaluator decisions. Final output alone is weak evidence of the responsible agent or earliest decisive step.

**ZH.** 多智能体故障定位需要有序消息、工具调用、状态变化、角色分配和评估器判断；只有最终输出，难以证明责任智能体或最早决定性错误步骤

**Scope and limits / 范围与局限:** This repository does not implement trajectory capture or multi-agent attribution. / 本仓没有实现轨迹捕获或多智能体归因

## AF-COLLAB-004 — Messages carry contracts and provenance / 消息携带契约与来源

- **State / 状态:** `PROPOSED`
- **Evidence / 证据:** `E1_PRIMARY_STANDARD`
- **Mapping / 映射:** `DIRECT_REQUIREMENT`
- **Implementation / 实现:** `NOT_IMPLEMENTED`
- **Validation / 验证:** `NOT_TESTED`
- **Sources / 来源:** S01, S02

**EN.** Inter-agent messages should declare schema version, sender, intended recipient, task and correlation IDs, authority, evidence references, expiry, and integrity metadata. Receivers validate them as untrusted input.

**ZH.** 智能体间消息应声明 Schema 版本、发送者、预期接收者、任务与关联 ID、权限、证据引用、过期时间和完整性元数据；接收方必须按不可信输入进行验证

**Scope and limits / 范围与局限:** This is a proposed message-contract requirement; no inter-agent message schema/transport is implemented here. / 这是候选消息契约要求；本仓没有实现 Agent 间消息 schema 或传输层

## AF-COLLAB-005 — Consensus has typed subjects / 共识必须指明对象

- **State / 状态:** `PROPOSED`
- **Evidence / 证据:** `E2_PEER_REVIEWED`
- **Mapping / 映射:** `DIRECT_REQUIREMENT`
- **Implementation / 实现:** `NOT_IMPLEMENTED`
- **Validation / 验证:** `NOT_TESTED`
- **Sources / 来源:** S10, S11, S12

**EN.** Agreement on parameters, replicated state, task ownership, evidence sufficiency, and factual truth are different consensus problems. A convergence result for one typed state must not be presented as agreement on another.

**ZH.** 参数、复制状态、任务归属、证据充分性和事实真伪是不同的共识问题；某类状态的收敛结果不能表述为另一类对象已经达成一致

**Scope and limits / 范围与局限:** Agent Foundations has no consensus protocol; the claim only bounds how external convergence results may be interpreted. / Agent Foundations 没有共识协议；该条只约束如何解释外部收敛结果


## AF-COLLAB-006 — Consensus and factual correctness are separate evaluation axes / 共识与事实正确性是独立评估轴

- **State / 状态:** `SUPPORTED`
- **Evidence / 证据:** `E4_PREPRINT`
- **Mapping / 映射:** `COUNTEREVIDENCE`
- **Implementation / 实现:** `REFERENCE_ONLY`
- **Validation / 验证:** `NOT_TESTED`
- **Sources / 来源:** S57

**EN.** High semantic agreement inside an interacting language-model population does not by itself establish factual correctness. A collaboration system should treat agreement/cohesion and externally grounded factuality as separate evidence axes. The S57 source provides direct counterevidence to any rule that equates consensus with truth inside the source's studied population and interaction conditions.

**ZH.** 交互式语言模型群体中的高语义一致性本身不能证明事实正确；协作系统应把一致性/内聚度与有外部依据的事实性作为独立证据轴；S57 在其研究群体和交互条件内，直接构成“共识等于真理”这一假设的反证

**Scope and limits / 范围与局限:** S57 is a preprint and its reported dynamics remain source/model/topology specific. The repository does not implement semantic magnetisation, factuality scoring, a consensus protocol, a truth oracle, or a multi-agent runtime. The Daily extraction and this claim-map admission do not establish independent reproduction, theorem-level verification, or general convergence across all LLM populations. / S57 属于预印本，其结果仍受论文使用的模型、拓扑和实验条件约束；本仓库没有实现语义磁化率、事实性评分、共识协议、真值判定器或多智能体运行时；Daily 摘要与本条 claim-map 准入都不代表独立复现、定理级验证或对所有 LLM 群体的一般收敛证明

```text
AGREEMENT
!= FACTUAL_CORRECTNESS

SEMANTIC_COHESION
!= TRUTH

PAPER_RESULT
!= REPOSITORY_RUNTIME
```

## 2026-11-15 typed agreement and topology experiment design / 有类型的共识与拓扑

`AF-COLLAB-001` and `AF-COLLAB-006` jointly prohibit two shortcuts: (1) assuming decentralized topology is always superior and (2) assuming high agreement establishes factual truth. The unit of analysis should include participant/model identities, messaging graph, sender provenance, task/evaluation target, prompt/harness conditions, and the independent truth or task-success measurement method.

**Three distinct propositions:**

- `MESSAGE_AGREEMENT`: participants produce compatible messages or decisions under a declared similarity/consensus metric.
- `STATE_CONVERGENCE`: distributed replicas reach compatible state under a specified algorithm, membership/transport/failure model and time condition.
- `FACTUAL_CORRECTNESS`: produced propositions agree with independently grounded facts under the evaluation's declared data and scoring assumptions.

No one proposition logically follows from another without additional premises. Counterexample: agents share the same inaccurate upstream source and all repeat it; agreement can increase while correctness remains poor. Likewise removing a central coordinator can increase failure exposure through network partitions, authentication failures and conflict-resolution costs.

**Versioned collaborative trace design:** record actors, incoming source IDs, message/event IDs, roles, tool permissions, delivery/order, retry/timeout, dispute state and external evaluation. The repository stores the research argument and Claim IDs; it does not implement message transport, a consensus engine, an evaluator or a multi-agent runtime. The paper-backed S57 example remains scoped to its own population and method; this section adds no new source certification.

<a id="2026-12-10-evidence-boundary"></a>
## 2026-12-10 documentary comparator / 文献对照

**Measure received handoff context separately / 单独核对接收方获得的交接上下文** · Existing claim context: AF-COLLAB-003, AF-COLLAB-004, AF-COLLAB-006

Specify the send projection, delivered projection, receiver binding, authority scope, and task/oracle separately. Compare whether a decision cites an included source, whether the receiver is authorized, and whether the externally scored outcome is correct as independent outcomes, not as a single collaboration success score.

分别记录发送投影、实际投递投影、接收方绑定、权限范围与任务／评估基准。决定是否引用实际收到的来源、接收者是否有权行动、外部评定的结果是否正确，这三项独立判定，不压成一个协作成功分数

[Versioned external source](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.6) · [English analysis](../docs/en/Collaboration_System.md#2026-12-10-evidence-boundary) · [中文论证](../docs/zh/Collaboration_System.md#2026-12-10-evidence-boundary)

Source-bounded interpretation only; no claim-map status, runtime boundary or verification status changed / 仅作有界文献解释，不变更声明图谱、运行时或验证状态


## 2026-12-30 original theory source reread / 原始理论文献复核

The event-triggered consensus study was delivered in the explicitly Jules-coauthored commit [e411a6d](https://github.com/lostlight530/agent-foundations/commit/e411a6db69457d95d82c14c65e300fec6897ea2a). The reread of [S64 v1, Theorem 1](https://arxiv.org/html/2402.03174v1#Thmtheorem1) describes probabilistic ε-average consensus on a connected undirected graph with stated individual dynamics, a Gaussian-process prior, independent Gaussian measurement noise and event-triggered addition of data pairs. It bounds the probability of asymptotic proximity to an average target by at least 1−Nδ, with δ in (0,1/N); it does not establish exact consensus or correctness of messages. Consequently an experiment using this analogue would need measurable numerical states and dynamics, a defined topology and error model as well as a separate external criterion of whether the agreed proposition is correct. No GP controller or consensus engine is implemented here. [S45 v2](https://arxiv.org/abs/2311.07939v2) was submitted 2024-03-26 rather than 2023-11-14, and [S47 v3](https://arxiv.org/abs/2312.08484v3) uses the Self-Play title, dated 2025-12-19; the source records preserve those metadata corrections without changing the historical theoretical text.

事件触发共识研究见明确记录 Jules 共同作者的提交 [e411a6d](https://github.com/lostlight530/agent-foundations/commit/e411a6db69457d95d82c14c65e300fec6897ea2a)，重读 [S64 v1 定理 1](https://arxiv.org/html/2402.03174v1#Thmtheorem1)，结果要求连通无向图、指定个体动力学、Gaussian Process 先验、独立 Gaussian 测量噪声及事件触发数据增补，给出状态渐近接近平均目标的概率至少为 1−Nδ，其中 δ 属于 (0,1/N)，并非精确共识或消息正确性保证，若将其用于类比实验需定义可测数值状态与动力学、拓扑及误差模型，并独立评价共识对象是否真实，本仓未实现 GP 控制器或共识引擎；[S45 v2](https://arxiv.org/abs/2311.07939v2) 提交于 2024-03-26 而非 2023-11-14，[S47 v3](https://arxiv.org/abs/2312.08484v3) 标题含 Self-Play，版本日期为 2025-12-19，登记字段纠正不改写历史理论原文

The paper's theorem text and assumptions were reread in the fixed-version HTML; no independent theorem derivation, paper experiment reproduction or local runtime validation was performed. Commit coauthorship is historical delivery provenance, not an upstream retrieval receipt. Existing Claim IDs and five-axis statuses are unchanged.

本次读取固定版本 HTML 中的定理正文与假设，未独立推导定理、复现论文实验或验证本仓运行时，共同作者信息仅为历史交付溯源，不代表上游采集回执，既有声明 ID 与五轴状态不变
