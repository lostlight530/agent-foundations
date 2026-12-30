> [!NOTE]
> **Current architecture interpretation — 2026-09-18**
> - **Subject class:** `SUBJECT / CLAIM MAP`
> - **Role:** Current tools research/evidence map
> - **Authority:** Current repository-native authority for Tool authority, untrusted-input handling, inspectable plans, debugging/monitoring and bounded-side-effect claims
> - **Current meaning:** Read every claim through its explicit claim/evidence/mapping/implementation/validation fields and current repository-realization boundary. Historical research and external literature remain evidence inputs rather than automatic capability promotion
> - **Evidence / implementation boundary:** External literature, documentary support, schema/validator presence or a current path never upgrades local implementation or validation state automatically
> - **Cross-document relation:** ARCHITECTURE provides whole-system boundaries; SOURCES/EVIDENCE/PROVENANCE/REVIEW provide identity, semantics and disposition without collapsing into runtime capability
> - **Update trigger:** Update when tool claims/evidence mapping or repository realization materially changes
> - **Preservation rule:** Existing claim text, source history and dated examples remain in the same file. This pass clarifies current authority and repairs confirmed drift without rewriting historical evidence

# Tool System / 工具系统

## Source-bound interpretation / 原文证据边界

**EN.** The historical policy probability and trust region do not specify independently checked authority or durable effects. AF-TOOL-001/005/006 retain separate documentary requirements.

**ZH.** 原策略概率与信任域不提供独立核验的权限或持久效果；AF-TOOL-001/005/006 保持各自的文档要求

[English source reading](../docs/en/Tool_System.md#current-tools-worked-boundary) · [中文源码解读](../docs/zh/Tool_System.md#current-tools-worked-boundary)

Current interpretation of the preserved theory text, not a new experiment or claim-state update / 仅对保留理论原文作现行解释，不新增实验或更新声明状态

## Repository realization boundary / 本仓实现边界

Agent Foundations does **not** implement an agent tool runtime, permission broker, sandbox, monitor service, replay engine, approval service, or idempotent side-effect control layer.

The claims below are research/evidence maps. `SUPPORTED` describes source support within scope; it does not mean the repository implements the mechanism.

本仓没有实现 Agent tool runtime、permission broker、sandbox、monitor service、replay engine、approval service 或幂等副作用控制层；下列 Claim 属于研究/证据映射，`SUPPORTED` 只描述有边界的来源支持，并不表示本仓已经实现对应机制

## AF-TOOL-001 — Authority is explicit and per action / 权限按动作明确授予

- **State / 状态:** `SUPPORTED`
- **Evidence / 证据:** `E1_PRIMARY_STANDARD`
- **Mapping / 映射:** `DIRECT_REQUIREMENT`
- **Implementation / 实现:** `NOT_IMPLEMENTED`
- **Validation / 验证:** `NOT_TESTED`
- **Sources / 来源:** S01, S02

**EN.** Tool availability is not authority. Each consequential action needs an authenticated actor, allowed operation, bounded target, validated arguments, least privilege, and an auditable result.

**ZH.** 工具可用不等于获得授权；每个有后果的动作都需要认证参与者、允许操作、受限目标、已验证参数、最小权限和可审计结果

**Scope and limits / 范围与局限:** This is a proposed control requirement; Agent Foundations has no tool-authorization runtime. / 这是候选控制要求；Agent Foundations 没有工具授权运行时

## AF-TOOL-002 — Untrusted content never becomes instruction / 不可信内容不得成为指令

- **State / 状态:** `SUPPORTED`
- **Evidence / 证据:** `E1_PRIMARY_STANDARD`
- **Mapping / 映射:** `DIRECT_REQUIREMENT`
- **Implementation / 实现:** `NOT_IMPLEMENTED`
- **Validation / 验证:** `NOT_TESTED`
- **Sources / 来源:** S02

**EN.** Web pages, documents, tool output, retrieved memory, and inter-agent messages are data. A control layer must prevent them from silently changing goals, permissions, destinations, or approval requirements.

**ZH.** 网页、文档、工具输出、检索记忆和智能体间消息都是数据；控制层必须阻止它们静默改变目标、权限、目标地址或审批要求

**Scope and limits / 范围与局限:** Agent Foundations does not implement such a control layer or adversarial isolation runtime. / Agent Foundations 没有实现对应控制层或对抗隔离运行时

## AF-TOOL-003 — Plans are inspectable state / 计划是可检查状态

- **State / 状态:** `SUPPORTED`
- **Evidence / 证据:** `E4_PREPRINT`
- **Mapping / 映射:** `DESIGN_ANALOGY`
- **Implementation / 实现:** `NOT_IMPLEMENTED`
- **Validation / 验证:** `NOT_TESTED`
- **Sources / 来源:** S15

**EN.** Externalized plans can make supervision, localized correction, and resumption easier than opaque internal planning. A plan remains a proposal and must not substitute for state observation or permission checks.

**ZH.** 外显计划比不透明内部规划更利于监督、局部修正和恢复执行，但计划仍是提案，不能替代状态观测和权限检查

**Scope and limits / 范围与局限:** Plover evaluates GUI workflows; this repository does not implement that interface or a plan-state runtime. / Plover 评估 GUI 工作流；本仓没有实现该界面或计划状态运行时

## AF-TOOL-004 — Debugging is a closed loop / 调试是闭环

- **State / 状态:** `SUPPORTED`
- **Evidence / 证据:** `E4_PREPRINT`
- **Mapping / 映射:** `CANDIDATE_MECHANISM`
- **Implementation / 实现:** `NOT_IMPLEMENTED`
- **Validation / 验证:** `NOT_TESTED`
- **Sources / 来源:** S14

**EN.** Useful observability connects detection, causal attribution, recovery, and rerun while preserving the original trajectory and intervention. Logging without attribution and replay is insufficient for long-horizon failures.

**ZH.** 有效可观测性应连接检测、因果归因、恢复和重跑，并保留原始轨迹与干预；只有日志而没有归因和回放，不足以处理长时程失败

**Scope and limits / 范围与局限:** AgentDebugX results are external/model-dependent; this repository has no debugging/replay runtime. / AgentDebugX 结果属于外部实现并依赖所测模型；本仓没有 debugging/replay runtime

## AF-TOOL-005 — Monitors are guarded components / 监控器自身也需要防护

- **State / 状态:** `SUPPORTED`
- **Evidence / 证据:** `E1_PRIMARY_STANDARD`
- **Mapping / 映射:** `DIRECT_REQUIREMENT`
- **Implementation / 实现:** `NOT_IMPLEMENTED`
- **Validation / 验证:** `NOT_TESTED`
- **Sources / 来源:** S04, S05, S07

**EN.** A monitor adds a control layer but has its own observation limits, attack surface, latency, thresholds, and error rates. High-impact actions need fail-closed behavior or human review where monitor confidence is insufficient.

**ZH.** 监控器增加了一层控制，但也具有观测边界、攻击面、延迟、阈值和错误率；高影响动作在监控置信不足时需要失败关闭或人工复核

**Scope and limits / 范围与局限:** Agent Foundations has no monitor service; this is a bounded architecture requirement, not a local control guarantee. / Agent Foundations 没有 monitor service；这是有边界的架构要求，不是本地控制保证

## AF-TOOL-006 — Side effects are idempotent and bounded / 副作用必须幂等且受限

- **State / 状态:** `PROPOSED`
- **Evidence / 证据:** `E1_PRIMARY_STANDARD`
- **Mapping / 映射:** `DIRECT_REQUIREMENT`
- **Implementation / 实现:** `NOT_IMPLEMENTED`
- **Validation / 验证:** `NOT_TESTED`
- **Sources / 来源:** S01, S02

**EN.** Mutating tools should expose dry-run or preview where practical, use idempotency keys, verify resolved targets, record before/after state, and provide a tested compensation or rollback path.

**ZH.** 变更型工具应在可行时提供预演，使用幂等键，核验解析后的目标，记录变更前后状态，并提供经过测试的补偿或回滚路径

**Scope and limits / 范围与局限:** This is a proposed side-effect contract; Agent Foundations has no side-effect execution layer. / 这是候选副作用契约；Agent Foundations 没有副作用执行层

## 2026-11-15 action-authority research contract / 动作授权研究边界

AF-TOOL-001, AF-TOOL-002 and AF-TOOL-006 can be connected with a candidate **per-action decision tuple**, not a newly implemented broker:

`(authenticated actor, delegated principal, tool operation, resolved resource identity, argument digest, policy revision, authority scope/expiry, decision time, approval binding, execution receipt, effect verification)`.

A tool appearing in a model's menu means capability **availability**, not a grant to mutate every target. An approval for one resolved target or payload version must not automatically authorize another target after name resolution, dependency or content changes. A successful API response also does not prove a durable effect: authoritative read-back or another sink-specific receipt may be needed to distinguish `accepted`, `effect_observed`, `completed`, and `unknown_outcome`.

**Failure model / 失败模型：** if a mutating call times out after reaching the server, blindly retrying may repeat an effect; if authorization expires before retry, preserving the old approval is insufficient; if the tool result contains attacker-written instructions, data provenance must not become higher-priority control instructions. A design must separately specify idempotency-key retention, freshness of permission, receipt identity, reconciliation of unknown outcomes, and human approval for material effects.

**Evidence boundary:** this is an explicit design decomposition of existing claims, with no local executor, policy engine, effect sink, sandbox, approval service, replay engine or observed decision traces. `FOUNDATION/validate.py` checks documentary claim structure, not these operational properties. No five-axis claim status changes are made by this prose.

<a id="2026-12-10-evidence-boundary"></a>
## 2026-12-10 documentary comparator / 文献对照

**Trace linkage is not effect acceptance / 追踪关联不等于效果验收** · Existing claim context: AF-TOOL-001, AF-TOOL-006

Keep execution owner/run scope alongside call ID, preserve the unjoined case when a projection omits it, and keep start/end linkage distinct from acceptance. For a mutating operation require a destination-side receipt tied to the target incarnation and intended effect, or report an unknown outcome without assuming a retry is safe.

调用 ID 与执行归属及运行作用域绑定；投影省略它时保留未关联状态，并把起止事件关联和效果验收分开。变更操作需关联目标代际与预期效果的接收侧回执，否则报告结果未知，不默认安全重试

[Versioned external source](https://github.com/openai/openai-agents-python/releases/tag/v0.27.0) · [English analysis](../docs/en/Tool_System.md#2026-12-10-evidence-boundary) · [中文论证](../docs/zh/Tool_System.md#2026-12-10-evidence-boundary)

Source-bounded interpretation only; no claim-map status, runtime boundary or verification status changed / 仅作有界文献解释，不变更声明图谱、运行时或验证状态


## 2026-12-30 original theory source reread / 原始理论文献复核

The locally private contextual bandit study is preserved in Jules-coauthored commit [0def85e](https://github.com/lostlight530/agent-foundations/commit/0def85e368ced66748ad08422fd82f627ab13456). In [S66 v1, Theorem 3.2 and Theorem 4.7](https://arxiv.org/html/2404.09413v1), Algorithm 1 satisfies the paper's local differential privacy definition and its regret statement depends on estimator success conditions. Theorem 4.7 uses specified epoch lengths and layered private linear regression parameters; its explicit bound includes horizon exponent 1/2+2β and depends on privacy parameter α, action count and feature dimension. This is a specific statistical learning problem, not tool-call authorization, secrecy of arbitrary text, prompt-injection prevention or API correctness. Historical ToolChain* S43 author metadata is corrected to eight authors in the registry; S59's exact paper lists Afsharrad, Oftadeh, Moradipari and Lall rather than the two previously listed names. A tool policy needs separately defined authority and action effects; this repository has neither the paper's private estimator nor a real authorization executor.

本地隐私上下文 bandit 研究保留于 Jules 共同署名提交 [0def85e](https://github.com/lostlight530/agent-foundations/commit/0def85e368ced66748ad08422fd82f627ab13456)，[S66 v1 定理 3.2 与定理 4.7](https://arxiv.org/html/2404.09413v1) 中算法 1 满足论文自身的本地差分隐私定义，遗憾界依赖估计器成功条件，定理 4.7 使用指定的 epoch 长度及分层隐私线性回归参数，显式上界包含时间跨度指数 1/2+2β，且依赖隐私参数 α、动作数量与特征维度，这是特定统计学习问题而非工具调用授权、任意文本保密、提示注入防护或 API 正确性；历史 ToolChain* S43 作者字段现已按八位作者纠正，S59 真实论文作者为 Afsharrad、Oftadeh、Moradipari、Lall 而非之前登记的两位作者，工具策略仍需要独立界定授权与动作效果，本仓未实现论文隐私估计器或真实授权执行器

The paper's theorem text and assumptions were reread in the fixed-version HTML; no independent theorem derivation, paper experiment reproduction or local runtime validation was performed. Commit coauthorship is historical delivery provenance, not an upstream retrieval receipt. Existing Claim IDs and five-axis statuses are unchanged.

本次读取固定版本 HTML 中的定理正文与假设，未独立推导定理、复现论文实验或验证本仓运行时，共同作者信息仅为历史交付溯源，不代表上游采集回执，既有声明 ID 与五轴状态不变
