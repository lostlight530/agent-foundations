# 智能体工具系统：基于 NLP 强化学习的策略优化与价值对齐 (Tool System)


## 2027-01-03 原生每日研究：条件变更不等于行动者权限

逻辑日期 2027-01-03 Asia/Shanghai；实际一手标准查阅 2027-01-02T16:04Z；当前修订 `e9ab723472155d9884f3b2ce6038af2454557c44`；[RFC 9110 §13.1.1](https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.1)、[§8.8.3.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-8.8.3.2)、[§13.1.4](https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.4)。既有标准一手来源，不冒充当日新论文

If-Match 以实体标签的强比较或通配符存在性约束变更，可避免特定并行覆盖，但不产生权限；前置条件失败时不可执行请求方法，服务端判断同一变更已经发生时允许返回成功状态；多个主体可能产生等价状态，响应成功本身不能证明是谁实际完成状态转换；同时给出标签与日期条件时，标签条件优先

映射工具系统的三层独立证据：（1）已认证行动者及授权操作；（2）目标身份、精确版本前置条件及判断；（3）带行动者与操作身份、变更后版本的真实效应回执。通过版本比较并不赋权，等价状态不证明当前行动者执行。仅候选设计类比，五轴 CLAIM=HYPOTHESIS；EVIDENCE=E1_PRIMARY_STANDARD；MAPPING=DESIGN_ANALOGY；IMPLEMENTATION=NOT_IMPLEMENTED；VALIDATION=NOT_TESTED；不提升 Verified Core、不新登记 Sxx、不声明已部署接口

验证计划 NOT_EXECUTED：两客户端读取相同强标签，A进行符合版本的写入，B提交旧标签；分别核对方法执行、效应计数、响应与行动者归属；另设重复目标内容、弱标签、通配符、无效授权等控制；已存在等价状态的成功响应仍需独立操作回执。未发起网络变更，运行时及外部验证 NOT_EXECUTED；中英为同一来源谱系


<a id="current-tools-worked-boundary"></a>
## 历史策略目标与授权要求

历史 2.1 用策略概率 $\pi_\theta(a|s)$ 描述工具选择，2.2 将硬信任域与工具行为危险边界联系；该公式描述动作分布，并未提供认证主体、实际目标身份、允许操作、策略版本或目标侧效果回执，限制策略更新也不等于核验这些字段；现行 AF-TOOL-001 定义逐动作授权，AF-TOOL-005 保留监控器局限，AF-TOOL-006 定义候选副作用契约，相关实现与验证保持 NOT_IMPLEMENTED/NOT_TESTED；12 月 10 日既有对照同样区分轨迹关联与效果验收；原有锁定路由及 RL 表述保留为研究提案，不写成权限代理、已训练策略或安全执行事实，本次不引入奖励算例、实证比例或沙箱实验

---

## English technical counterpart and source boundary / 英文专业对应

**English:** Tool invocation must distinguish availability, authorization at decision time, invocation, provider acceptance, observed effect, completion, denial, failure and unknown outcome, the historical policy-optimization descriptions are not a deployed permission sandbox or idempotent external effect controller

**中文：** 工具执行必须把发现、当前授权、调用、服务商接收、真实效果及最终完成分开，历史 RL 策略、安全屏障和多 Agent 审批方案并非本仓已实现的权限代理

**Canonical claim owner / 规范性 Claim 归属:** [`FOUNDATION/TOOLS.md`](../../FOUNDATION/TOOLS.md) specifies the claim IDs, source identity, implementation and validation states independently from the historical prose / 历史理论与运行现状不能合并

**Full English research companion / 英文专业研究原文:** [Tool_System](../en/Tool_System.md), preserves the long-form parallel study and its dated caveats / 英文长篇独立保留原始研究范围与来源，不因翻译视作跨 Agent 实验执行


> **2026-11-15 当前专业研究纠偏**：下文 RL 工具路由、安全屏障和「锁定策略」属于历史候选机制与类比，不证明本仓已拥有权限代理、沙箱、人工审批、绝对安全工具路由或生产运行时，规范性 Claim 以 [FOUNDATION/TOOLS.md](../../FOUNDATION/TOOLS.md) 的 AF-TOOL-001..006 为准；按动作授权和副作用控制目前是文档研究契约，**不是已执行的本仓能力**

## 当前研究深化：授权、请求与真实效果不能合并

把工具动作拆成 `available -> authorized(decision-time) -> invoked -> provider accepted -> effect observed -> completed`，同时独立保留拒绝、失败、超时与未知结果，模型计划合法不表示资源目标仍属于批准范围；API 返回 success 不保证外部世界效果已持久完成，审批应该绑定真实资源、操作、参数摘要、主体/委托者、权限版本及有效期

**反例：**远端已完成变更，但调用方等待回执时超时；若在没有效果端幂等记录的条件下重试，可能重复修改，一个可信的研究对象应保留 operation ID、目标身份、授权新鲜度、效果端收据及最终读回验证，本文伪代码不能当成执行收据，未进行本地实验，参见 [EVIDENCE](../../FOUNDATION/EVIDENCE.md)


## 2026-11-16 GPT Native Daily Research — 指令优先级与 Harness 消息承载的身份断层

**Canonical task：** `foundations/research/daily` · **容器：** Tools · **Producer：** GPT-6 / HUMAN_REQUESTED / NOT_JULES_REPLAY · **逻辑日：** 2026-11-16 Asia/Shanghai · **研究身份：** `foundations/research/daily/2026-11-16/instruction-hierarchy-transport-gap` · **Base main：** `82d4d7c02f3eea5225a63cdd7928c1437cfd8de6`

**一手学术来源：** Eric Wallace、Kai Xiao、Reimar Leike、Lilian Weng、Johannes Heidecke、Alex Beutel，*The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions*，arXiv:2404.13208v1，原始发布日期 2024-04-19，[摘要](https://arxiv.org/abs/2404.13208) 与 [v1 全文](https://arxiv.org/html/2404.13208v1) §3.1–3.2、§5 于 2026-11-16 核验，这是**旧论文在本日的新理论映射**，不是 2026 新论文或本地重现实验，证据表面 `E4_PREPRINT / FULL_TEXT_MECHANISM_READ / REPRODUCTION_NOT_EXECUTED`

**另一种命题的一手实现来源：** [google/adk-python@c6586f19ab8a2bb8b53e70041633b10858d9902e](https://github.com/google/adk-python/commit/c6586f19ab8a2bb8b53e70041633b10858d9902e)（2026-11-16），实验性 `DYNAMIC_INSTRUCTION_ROUTING` 默认打开，现有 `finalize_dynamic_instructions` 将工具提供的动态指令包装为带标签的 `role='user'` transient content，而非附加至 system instructions，`_add_instructions_to_user_content` 使用 `_insert_transient_user_content`，这只能证实源码分支及承载方式，不能证实模型实际遵循、安全提升或宿主部署；学术论文和代码来自不同对象，**不是同一结论的两次独立运行复核**

**理论机制与待证伪假设：** Wallace 等人提出在高低优先级指令存在冲突时，有条件地执行低优先级指令，分别使用 *context synthesis*（一致指令）与 *context ignorance*（冲突指令）生成训练样本；论文报告实验改善及 over-refusal 权衡，**不是形式化隔离定理**；ADK 代码引出新的 Harness Contract 问题：工具源文本若以 user wire role 发送，模型或审查器能否区分真实用户消息与工具注入的伪用户指令？建议将研究对象明确为 `(origin_actor, origin_surface, authenticated_authority, carrier_role, insertion_position, feature_revision, content_digest)`，这是 **DESIGN_ANALOGY / 待测假设**，不是已发生权限提升事故

**反例和边界：** 工具内容可以写“批准转账”，即使被包装成带标签的 user-role 片段，也不能成为经过认证的真人批准；但 helper 的标签边界转义、关闭功能开关的 fallback 可能阻断部分伪造路径，目前也没有证据证明此 ADK 分支必然可以被利用；模型训练得到的拒绝行为不能替代工具侧按动作的权限检查和 effect sink 收据；一概拒绝低优先级内容也可能导致 over-refusal

**五轴，不提升：** `Claim State: HYPOTHESIS`；`Evidence Level: E4_PREPRINT（论文）/ FIRST_PARTY_CODE_READ（代码事实）`；`Mapping State: DESIGN_ANALOGY`，映射 `AF-TOOL-001/002/006`；`Implementation State: NOT_IMPLEMENTED`；`Validation State: NOT_TESTED`；本轮 `Source Registry: NOT_UPDATED`、`Verified Core: NOT_PROMOTED`，不得凭日期编造 `S68`，坚持 `Paper != Mapping != Implementation != Validation`

**Evidence Delta：** `NEW_EVIDENCE` = v1 论文 §3 机制与独立归因的 ADK 精确提交；`CORRECTED_INTERPRETATION` = user 传输角色不能推出真人授权身份；`UNCHANGED_BOUNDARY` = instruction hierarchy 训练不等于 tool broker；`NEW_COUNTEREVIDENCE` = 一致的低优先级指令、marker 转义、关闭开关是必要反例；`UNKNOWN_RETAINED` = 实际序列化请求、效果、攻击可行性；`NEXT_RETEST_CONDITION` = 同版本开关前后请求、可信与冲突工具文本对照、实际 origin metadata、授权与效果端收据

**交付边界：** 仅向中英文正式 Tools 容器的**当前解释层**前向增加新日期研究，不改旧 Jules 正文、SOURCE Registry、Claim Maps、校验器或运行时；本地实验和验证 `NOT_EXECUTED`

---

> **当前五轴校准 — 2026-08-28；** 历史 `CONCEPTUAL_MAPPING / EVIDENCE_INSUFFICIENT` 原文作为生成记录保留，当前统一解释为 `DESIGN_ANALOGY / REFERENCE_ONLY / NOT_TESTED`，不构成已部署工具控制面的证据；参见[长期维护契约](../../FOUNDATION/MAINTENANCE.md)；

## 当前仓库实现与证据边界（源码校准，2026-11-15）

**文档类别：** 工具使用策略、强化学习、因果/符号策略蒸馏和约束控制的理论研究，不是已经部署的工具执行器、RL 训练系统、沙箱或权限代理，当前规范性 Claim 为 [FOUNDATION/TOOLS.md](../../FOUNDATION/TOOLS.md) 的 `AF-TOOL-001..006`：单动作授权、非可信数据隔离、可检查计划、调试与监控闭环、副作用与幂等控制，与这些主张有关的本地工具控制实现仍为 `NOT_IMPLEMENTED`，验证为 `NOT_TESTED`

**关键区分：** RL 搜索得到的候选策略、因果 DAG 的无环性、达到 HALT 终止状态、以及真实任务完成是不同的性质；它们也不等于用户已授权、目标已核准或外部副作用能够回滚，一个流程即使有界终止，仍可能先调用未授权工具或产生不可逆效果，任何“保证安全”“零事故”结论，都必须有独立的威胁模型、权限执行点、外部 Effect Sink 结果与反例测试；本仓没有这些运行证明

**待证伪案例（未执行）：** 构造一个无环但包含未授权目标的计划，或一个在 HALT 前发生非幂等外部效果的计划，检查授权、实际效果、回执、当前完成和补偿能力是否各自有证据，不能用文档中的伪代码或引用论文作为已经执行的证明


## 0. 导读与核心速览 (For Beginners)

**这是什么？**
现在的 AI 极其聪明，它们不仅能跟你聊天，还能帮你上网搜资料、写代码甚至帮你订外卖；这些能够调用的外部功能，统称为“工具（Tools）”；
但是，当 AI 自己去调用这些工具时，它有时候会“犯傻”或者“失控”；比如，为了查一个简单的天气，它可能疯狂地调用 100 次搜索引擎；或者更糟糕的是，它可能会在不懂后果的情况下执行删除重要文件的代码指令；

我们是如何管教这只聪明的“神兽”的呢？我们利用了“强化学习（Reinforcement Learning）”这个经常用来训练机器狗或者下围棋的 AI 技术；我们先让它在这个框架里尽情地试错、挨打、吃糖（这就是对齐和优化），等它摸索出最完美的行动轨迹后，我们直接把这条轨迹“锁定”成死规矩；这就保证了我们的智能体在使用任何工具时，既灵活又绝对不会闯祸；

---

## 1. 理论基础与背景：走出“盲人摸象” (Background)

现代智能体（Agent）的强大威力，绝不仅仅因为其背后的 LLM 脑容量大，而更是因为它们能够像人类一样操作外部工具（如 API、Python 代码解释器、浏览器）；

在这个项目中，我们的工具系统并不是简单地写几句 prompt 告诉 AI：“如果你需要天气，你就调用 API A”，也不是写死一堆 `if-else` 的调用链；我们的框架建立在**自然语言处理（NLP）领域的强化学习（RL）**和**严格策略优化**的数学模型之上；

传统的大模型工具调用极度依赖“上下文学习（In-context Learning）”与“贪心解码（Greedy Decoding）”；这就像一个蒙着眼睛的人，走一步看一步，一旦前置工具返回了意料之外的错误结果，后面的步骤就会像多米诺骨牌一样发生灾难性的级联崩溃（Cascading Errors）；为了解决这个问题，我们将工具的使用过程严格建模为“马尔可夫决策过程（MDP）”；

---

## 2. 核心机制

### 赌博机协同学习的最优遗憾界

- **System Container:** Tool System
- **Frontier Source:** Optimal Regret Bounds for Collaborative Learning in Bandits (arXiv:2312.09674v1)
- **URL:** http://arxiv.org/abs/2312.09674v1
- **Publication Date:** 2023-12-15
- **Selection Reason:** 解决了使用有限通信的通用多智能体多臂老虎机场景中最佳协作遗憾最小化的挑战，通过 CExp$^2$ 算法产生了 $\mathcal{O}(\log(T))$ 界；
- **Original Problem:** 在实际奖励由多个智能体的本地观察混合而成的协作多智能体多臂老虎机设置中，最小化遗憾需要有效的通信；没有通信，不可避免地会产生微不足道的线性遗憾；虽然已知最佳手臂识别的接近最佳样本复杂性，但需要很少预期通信轮次的最佳协作遗憾界的问题仍然悬而未决；
- **Core Assumptions:** 该系统由 $M$ 个与 $K$ 个手臂交互的智能体组成，通过中央控制器进行通信；智能体观察到的本地奖励不同于他们的实际混合奖励（由权重矩阵 $W \in [0,1]^{M \times M}$ 控制的所有智能体的本地奖励的加权平均值）；下界依赖于正态分布的奖励，并受混合差距 $\Delta'_{k,m}$ 的限制；
- **Mathematical Mechanism:**
  - **Regret Bound** (收敛界): CExp$^2$ 算法的遗憾性能满足所有 $T \geq T_0$：
    $$ \mathcal{R}(T) =\mathcal{O}\left(c^*\log(T) +\frac{(\Delta'_{\max})^2}{\Delta'_{\min}}(\log\log(T))^4\right) $$
    其中 $c^*$ 是表示遗憾值除以最佳手臂分配的 $\log(T)$ 的复杂性项，它保证了所有平均混合奖励的足够小的置信区间；
- **Applicability Scope:** 有界多智能体学习环境，特别是广义联邦学习或分布式工具执行架构，其中本地智能体反馈必须通过中央控制器聚合成统一的行为策略，同时将通信开销降至最低；
- **Limitations:** 该界依赖于特定协作模型的假设，包括正态分布的奖励和混合奖励的静态权重矩阵；其性能需要针对资源分配的预言机 $\mathcal{P}(\Delta)$ 和差距界 ($\Delta'_{\min}$, $\Delta'_{\max}$) 的确切知识/近似值；
- **Paper Evidence Status:** VERIFIED_FROM_LATEX_SOURCE
- **Architecture Mapping Status:** CONCEPTUAL_MAPPING
- **Repository Implementation Status:** EVIDENCE_INSUFFICIENT
- **Repository Test Status:** EVIDENCE_INSUFFICIENT
- **Beginner Analogy:** 想象一群研究人员（智能体）在不同的实验室测试不同的工具（手臂）；如果他们不交流，他们可能都会把时间浪费在测试糟糕的工具上（线性遗憾）；最优协作算法（CExp$^2$）确保通过中央服务器进行几次通信，他们可以一起学习整体最佳工具；与如果他们从一开始就奇迹般地知道最好的工具相比，他们浪费的总努力（遗憾）随着时间的推移只会增长得非常慢（对数）；

### 基于 A* 搜索的高效动作空间导航 (ToolChain*)

- **System Container:** Tool System
- **Frontier Source:** ToolChain*: Efficient Action Space Navigation in Large Language Models with A* Search (arXiv:2310.13227v1)
- **URL:** https://arxiv.org/abs/2310.13227
- **Publication Date:** 2023-10-20
- **Selection Reason:** 解决了多步工具使用过程中动作空间组合爆炸的问题，提供了一种基于理论的 A* 搜索方法，通过动态边界成本来高效导航并修剪无效的 API 序列；
- **Original Problem:** 基于大语言模型的 Agent 在通过 API 函数调用逐步生成解决方案计划时，面临着庞大的动作空间；现有的方法通常要么陷入局部最优的单向探索，要么因为穷举遍历导致极度低效；
- **Core Assumptions:** 动作空间可以公式化为一个决策树，其中节点是 API 函数调用；到目标节点的总成本可以通过结合任务特定的启发式函数（从长期记忆中推导）和想象力得分（由大语言模型自我评估剩余步骤得出）来有效界定；
- **Mathematical Mechanism:**
  - **Future Cost Function** (数学更新规则): 节点 $n$ 的未来成本 $h(n)$ 通过几何平均数积分了任务特定的启发式函数 $h_{t,1}(n)$ 和大模型的想象力得分 $h_{t,2}(n)$：
    $$h(n)=(1-h_{t,1}(n))^\beta\cdot(1-h_{t,2}(n))^{1-\beta}$$
    其中 $\beta$ 是未来成本的权重；这有效地修剪了可能包含不正确动作的高成本分支，从而确定成本最低的有效路径；
- **Convergence / Boundary:** 累积成本界定了搜索树的扩展；超过最低已验证路径成本的搜索分支会被数学上修剪，确保在 API 调用空间中进行高效导航而不会无限发散；
- **Applicability Scope:** 需要多步 API 函数调用的复杂顺序决策环境，在这些环境中，穷举搜索在计算上是不可行的，而纯贪婪搜索容易失败；
- **Limitations:** 任务特定的启发式函数在很大程度上依赖于长期记忆中参考数据的覆盖率和质量；想象力得分依赖于大语言模型准确估计路径可行性的能力，如果没有充分的校准，它仍然可能表现出过度自信；
- **Paper Evidence Status:** VERIFIED_FROM_LATEX_SOURCE
- **Architecture Mapping Status:** DESIGN_CANDIDATE
- **Repository Implementation Status:** EVIDENCE_INSUFFICIENT
- **Repository Test Status:** EVIDENCE_INSUFFICIENT
- **Beginner Analogy:** 想象你正在一个巨大的迷宫（工具动作空间）中寻找出口；你没有选择走遍每一条路（太慢），也没有选择盲目前进（容易卡住），而是使用了一个智能指南针；这个指南针计算两件事：根据你研究过的过去地图，这条路看起来有多近（启发式）；以及你直觉上感觉离出口还有多少步（想象力）；通过将这两个提示相乘，你可以迅速忽略死胡同，找到最快的出口路径；

### 基于 A* 搜索的动态动作空间裁剪

- **System Container:** Tool System (工具系统)
- **Frontier Source:** S43 (arXiv:2310.13227v1, *ToolChain*: Efficient Action Space Navigation in Large Language Models with A* Search*)
- **Original Problem Formulation:** 在引入工具的大语言模型中，每一步潜在的 API 调用会将动作空间指数级扩大；单向探索容易使智能体陷入局部最优解或错误循环，而穷举遍历则效率极低；
- **Core Assumptions:**
  - API 动作空间可以被结构化为正式的决策树；
  - 可以定义一个特定任务的成本函数预言机 $f(n) = g(n) + h(n)$ 来引导搜索，其中 $h(n)$ 使用长期记忆启发式和 LLM“想象”来估计到达目标的成本；
  - 给定当前状态、API 定义和演示示例，LLM 能够生成潜在的独立同分布的下一步动作；
- **Mathematical Mechanism:**
  - **算法伪代码:** ToolChain* 导航
    1. 使用根节点 $s_0$ 初始化决策树 $\mathcal{T}$；
    2. 当未达到目标（或达到最大步数 $T$）时：
       - 从边界 $\mathcal{F}$ 中选择节点 $n_{next} = \arg\min_{n \in \mathcal{F}(\mathcal{T})} f(n)$；
       - 使用 LLM $\rho$ 扩展 $n_{next}$，生成候选动作 $\{a^{(i)}\}_{i=1}^k$；
       - 将新状态节点追加到 $\mathcal{T}$ 中；
       - 更新新边界节点的成本函数 $f$；
  - **数学更新规则:**
    - 未来成本 $h(n)$ 整合了基于长期记忆中词汇最接近动作的平均相对位置的启发式 $h_{t,1}(n)$，以及基于 LLM 设想路径中祖先比例得出的想象得分 $h_{t,2}(n)$：
    $$h(n) = (1 - h_{t,1}(n))^\beta \cdot (1 - h_{t,2}(n))^{1-\beta}$$
- **Convergence / Bound Behavior:** 通过利用 A* 公式，算法能够裁剪高成本分支；如果启发式函数是可采纳的（admissible），它将在结构上限制所需的探索空间，并帮助确定最低成本的有效路径，从而比穷举广度优先遍历减少搜索时间；
- **Applicable Scope:** 多步 API 调用环境和顺序决策任务，其中动作可以被分层建模，且存在历史记忆以形成启发式；
- **Theoretical Limitations:** 保证严格依赖于特定任务启发式函数的质量和可采纳性；如果长期记忆缺乏相关覆盖，或者 LLM 的想象得分存在系统性缺陷，搜索可能会退化为贪婪选择或 BFS，无法有效地找到最优解；
- **Architecture Mapping Candidate:** CONCEPTUAL_MAPPING. A* API 搜索公式为在系统的外部模块交互层中实现有界的工具探索提供了一个概念设计；
- **Repository Implementation Status:** EVIDENCE_INSUFFICIENT
- **Repository Test Status:** EVIDENCE_INSUFFICIENT
- **Beginners' Analogy:** 想象你正在一个巨大的迷宫（API 调用的动作空间）中导航；你不是盲目地走过每一条走廊（穷举搜索），也不是只猜一条路然后被困住（单向探索），而是使用指南针（来自记忆的启发式）和一张你*认为*出口在哪里的地图（LLM 想象）在每个路口计算最短路径（A* 搜索），迅速排除错误的路线；
- **Evidence Provenance:**
  - **Paper Evidence Status:** VERIFIED_FROM_LATEX_SOURCE

：从试错到绝对可控 (Core Mechanisms)
### 因果最小化工具过滤 (CMTF) 与目标推断
arXiv:2606.16813v1《GIST-CMTF: Goal-State Inference for Causal Minimal Tool Filtering in LLM Agents》；

> **2026-12-30 摘要范围纠正：**[GIST-CMTF v1](https://arxiv.org/abs/2606.16813v1) 研究候选目标推断、歧义澄清，并在七种后端进行评估，不建立剔除所有发散概率路径的保证
严格锁定后验推断上限 $g^{\star}=\arg\max_{g_{i}}p_{i}$ 以及 $V_{t}=F(s_{t},g,T)$；通过物理因果过滤剔除所有发散的概率路径；

### 2.1 策略优化 (Policy Optimization)
在我们的数学架构中，智能体选择某个工具的决定不再是一个简单的字符串输出，而是被视为一个策略网络 $\pi_\theta(a|s)$ 所输出的数学概率；其中 $s$ 是当前状态（过去的对话历史与环境反馈），$a$ 则是具体的工具调用动作；
* **探索与利用的博弈 (Exploration vs. Exploitation)**：我们运用近端策略优化（PPO）等策略梯度算法；智能体在训练沙盒中不断尝试不同工具的疯狂组合（探索），算法根据最终任务的完成度计算数学梯度，慢慢引导其收敛于能获取最大回报的动作序列（利用）；
* **打破时间诅咒的延迟奖励 (Delayed Credit Assignment)**：工具的调用后果往往存在严重的滞后性；例如：智能体调用了“搜索文件”工具，得到了一个结果，又把结果传给“总结摘要”工具，最后才给出人类答案；究竟是哪一步帮了倒忙？强化学习中的价值函数（Value Function）就像一个高瞻远瞩的财务分析师，能够精准地把最终的奖励（或惩罚）逆向分摊给链条上的每一个微小动作；

### 2.2 价值对齐与安全铁律 (Value Alignment)
“好用”是不够的，对于拥有执行权限的智能体来说，“安全和省钱”同样重要；这就是价值对齐（Alignment）存在的意义；
* **多维奖励模型 (Reward Modeling)**：我们基于人类反馈（RLHF）或预定义的绝对刚性规则（RLAIF）训练了一个苛刻的裁判（奖励模型）；它不仅评估最终结果的对错，还严格评估调用过程的经济性（你是不是浪费调用了太多次 API？）和安全性（你是不是碰了不允许碰的内核文件？）；
* **硬性信任域约束 (Trust Region Penalty)**：在数学优化过程中，我们绝不让模型像脱缰的野马一样更新；策略必须被强制约束在一个信任域（Trust Region）内，确保它的工具调用行为曲线在数学层面上绝对不会跨越危险区红线；

### 2.3 降维打击：“研究并逆向工程” (Studied, then Reversed)

在项目的核心 README 中有一句关键的话：“我们研究了它，然后逆向反转了它（Studied, then reversed）”；这也是我们整个系统的点睛之笔；
我们非常清楚，强化学习在开放宇宙中是极其脆弱且对超参数极其敏感的，指望一个在线运行的 RL 智能体不发疯是不可能的；

* **终极逆向操作 (Reverse Engineering)**：我们并不在生产环境中让智能体用 RL 去试错；相反，我们在封闭沙盒中利用 RL 训练出了一份“完美工具依赖关系图谱（Causal Graph）”；随后，我们进行**逆向工程**，将这种原本属于黑盒的概率性策略，通过 **符号策略蒸馏（Symbolic Policy Distillation）** 技术，将复杂的策略网络直接编译转化为具有绝对因果逻辑关系的、具备可解释性的确定性执行路由流（Deterministic Execution Router）；
* **必然的收敛 (Deterministic Guarantee)**：我们牺牲了仅仅百分之几的随机灵活性，换来的是 100% 的执行可预测性；在这个被逆向工程锁死的工具链条里，无论输入多么混乱的提示词，工具的调用流转过程在数学上都被证明是必然收敛于安全状态的；

---

### 基于策略优化的因果路由工具约束
System Container: Tool System
Frontier Source: arXiv:2412.19578 (Shixuan Liu 等人, 2024)

> **2026-12-30 摘要范围纠正：**[所引论文](https://arxiv.org/abs/2412.19578) 将强化学习用于科学变量之间的因果图发现，不是经验证的确定性 Agent 工具路由，也不能据此确认本仓实现
Deterministic Convergence Mechanism: 该研究通过信任域策略裁剪，建立了一个确定性的因果边界，使得原先基于概率分布的工具选择网络（Agent 的工具箱调用）被强制锁定在严谨的因果数学约束中，避免幻觉滥用；



### 2.4 多智能体协作工具路由 (MAC-SQL)
**Frontier Source**: MAC-SQL: A Multi-Agent Collaborative Framework for Text-to-SQL (http://arxiv.org/abs/2312.11242v6)
**Original Problem**: 基于大语言模型的 Text-to-SQL 方法在处理包含巨大数据库和需要多步推理的复杂用户问题时，性能会出现显著下降，且通常忽略了 LLM 利用外部工具和模型协作的重要意义；
**Core Assumption**: 假设通过利用可访问外部工具（如 Schema 选择器和修正器）的协作智能体，将逐 token 生成过程分解为子问题，可以有效缩小生成误差空间并减少误差传播；
**Convergence / Boundary**: 逐 token 的误差累积界限在理论上受到了将问题显式分解为 $L$ 个子问题的约束；这意味着，相较于没有经过 Schema 过滤（$\mathcal{S}^{'}$）而直接进行单步的整体查询生成，在分解后的每一步中联合概率分布空间都被有效缩减了；
**Applicability**: 涉及超大数据库 Schema 且需要复杂多步逻辑推理的 Text-to-SQL 任务；
**Limitations**: 理论性能边界依然根本上取决于底层基础大语言模型（$\mathcal{M}$）的内在能力，并且高度依赖能否正确检索和过滤出最小 Schema $\mathcal{S}^{'}$ 而不错误地丢弃必要的数据表；
**Agent Architecture Mapping**: DESIGN_CANDIDATE
**Repository Implementation Status**: EVIDENCE_INSUFFICIENT
**Repository Test Status**: EVIDENCE_INSUFFICIENT
**Paper Evidence Status**: VERIFIED_FROM_LATEX_SOURCE

### 合作约束随机线性老虎机 (Cooperative Constrained Stochastic Linear Bandits)

- **System Container:** Tool System
- **Frontier Source:** S59 — Cooperative Multi-Agent Constrained Stochastic Linear Bandits
- **论文原始问题 (Original Problem):** 论文解决多智能体约束线性老虎机问题，其中一个智能体网络通过仅依靠局部通信，协作最大化预期累积奖励，同时将预期成本保持在指定阈值以下；
- **核心假设 (Core Assumptions):** 智能体仅与直接邻居通信；结构矩阵 $W$ 是双重随机的；存在一个已知的严格可行操作 $x_0$，其成本差距为 $\tau - c_0 > 0$；通信步骤不会产生新的操作选择，从而导致后悔值增加；

- **收敛或行为边界 (Convergence or behavior boundaries):** 到时间 $T$ 的多智能体伪后悔 $R(T)$ 以高概率受到 $\tilde{O} \left( \frac{d\sqrt{T}}{\tau - c_0} \right)$ 的限制；后悔值与通信阶段的持续时间 $q(s)$ 成正比增加；
- **适用范围 (Applicable Scope):** 适用于执行约束探索-利用的多智能体分布式设置，其中成本阈值在全局是严格的，但奖励/成本模型在局部有所不同；
- **局限 (Limitations):** 后悔界限对通信图的谱间隙高度敏感；没有更新新估计值的延长通信阶段会直接加剧整体后悔惩罚；
- **Agent 架构映射 (Agent Architecture Mapping):** 在概念上可以支持工具执行层，其中多个去中心化智能体执行受限的工具调用；加速共识边界指导智能体之间的通信延迟如何惩罚工具执行奖励，而不违反安全阈值；
- **仓库实现状态 (Repository Implementation Status):** NOT_IMPLEMENTED

- **证据状态 (Evidence Status):**
  - Paper Evidence Status: VERIFIED_FROM_LATEX_SOURCE
  - Architecture Mapping Status: CONCEPTUAL_MAPPING
  - Repository Implementation Status: NOT_IMPLEMENTED
  - Repository Test Status: NOT_TESTED

## 3. 源码解析与架构伪代码 (Source Code Breakdown)

### Code for 因果最小化工具过滤 (CMTF) 与目标推断
```python
def execute_tool_causal_graph(query, state, tools, goal_probs):
    g_star = max(goal_probs, key=goal_probs.get)
    return strict_filter_execute(state, g_star, tools)
```

以下的伪代码展示了我们是如何从“强化学习奖励评估”跳跃到“确定性约束拦截”的；

```python
import numpy as np

class ToolExecutionRouter:
    def __init__(self, causal_dependency_graph):
        # 这个依赖图是由 RL 在沙盒中逆向提炼出来的“铁律”
        # 比如：{'delete_file': ['confirm_with_user', 'check_permissions']}
        self.hard_rules = causal_dependency_graph
        self.max_tool_chain_depth = 5  # 防止陷入无限工具调用死循环

    def request_tool_call(self, agent_state, requested_tool, arguments):
        """
        核心推导：基于约束原则的确定性工具拦截器
        """
        # 1. 检查调用链深度，直接斩断无限循环 (我们不扩展，我们约束)
        if agent_state.current_depth >= self.max_tool_chain_depth:
            return self._halt_execution(reason="Maximum depth exceeded. Force return.")

        # 2. 检查依赖关系与前置条件 (源自强化学习的逆向因果链)
        missing_prerequisites = self._check_causal_dependencies(agent_state, requested_tool)
        if missing_prerequisites:
            # 不允许智能体蒙混过关，强行打回，要求它先执行必要的前置工具
            return self._halt_execution(
                reason=f"Cannot execute '{requested_tool}'. Must resolve {missing_prerequisites} first."
            )

        # 3. 经济与安全价值评估模块 (RL 奖励模型的轻量级硬规则替代)
        safety_score = self._evaluate_safety_bounds(requested_tool, arguments)
        if safety_score < 0.95:  # 对齐红线，极高标准
            return self._halt_execution(reason="Safety bounds violated. Action forbidden.")

        # 4. 如果所有约束检查全绿通过，允许执行
        return self._execute_tool_safely(requested_tool, arguments)

    def _check_causal_dependencies(self, state, tool_name):
        # 检查当前状态是否满足该工具的严苛因果前置条件
        required_tools = self.hard_rules.get(tool_name, [])
        executed = state.executed_tools_history
        return [req for req in required_tools if req not in executed]

    def _evaluate_safety_bounds(self, tool, args):
        # 伪代码：极其严格的硬性边界评估，如正则匹配危险系统指令等
        # 返回 0.0 到 1.0 之间的分值
        return 1.0

    def _halt_execution(self, reason):
        print(f"[Tool Constraint Triggered] {reason}")
        return {"status": "BLOCKED", "message": reason}

    def _execute_tool_safely(self, tool, args):
        # 真正安全的执行逻辑
        pass
```

**代码级解析：**
1. **因果铁律 (`causal_dependency_graph`)**：我们不让大模型在运行时自由发挥想用什么用什么，而是让系统在启动时就加载这套雷打不动的“法律”；如果智能体想调用高危动作，发现它之前没执行过校验，路由层会像防雷墙一样直接将其打回（`_check_causal_dependencies`）；
2. **深度截断 (`max_tool_chain_depth`)**：大模型最容易犯的错就是在一个工具里一直纠结报错出不来；这里是一条纯数学性质的物理斩断线；这体现了“我们不优化，我们保证收敛”——如果不能收敛到结果，那就强行收敛到“终止状态”，绝不允许系统失控发散；

### Code for 基于策略优化的因果路由工具约束
```python
# 基于真实提取公式的严谨伪代码
# 公式: D_KL^{i,j}(b,pi_theta|A_t,S_t) = b^{i,j} * ln(b^{i,j}/pi_theta^{i,j}) + (1-b^{i,j}) * ln((1-b^{i,j})/(1-pi_theta^{i,j}))
import math

def calculate_kl_divergence_constraint(b_prob, pi_theta_prob):
    # 该函数用于限制因果工具路由的概率偏移，以防止大模型产生幻觉调用
    # D_KL 限定了新的因果路由策略 pi_theta 偏离基线 b 的上限
    term1 = b_prob * math.log(b_prob / pi_theta_prob)
    term2 = (1 - b_prob) * math.log((1 - b_prob) / (1 - pi_theta_prob))
    return term1 + term2

# 作为严格约束条件生效: s.t. D_KL < sigma
```


### Code for 多智能体协作工具路由 (MAC-SQL)
核心更新公式: Decomposer Sequential Generation Probability
```latex
P_{\mathcal{M}}(\mathcal{Y} | \mathcal{Q}, \mathcal{S}^{'}, \mathcal{K}) = \prod_{j=1}^{L} P_{\mathcal{M}}(\mathcal{Y}^{j} | \mathcal{Y}^{<j}; \mathcal{Q}^{j}, \mathcal{S}^{'}, \mathcal{K})
```
其中 $\mathcal{Q}^{j}$ 和 $\mathcal{Y}^{j}$ 是在给定前序生成的子 SQL $\mathcal{Y}^{<j}$、过滤后的最小数据库 Schema $\mathcal{S}^{'}$ 以及知识 $\mathcal{K}$ 的条件下，LLM 生成的第 $j$ 个子问题和子 SQL，而 $L$ 是子问题的总数；

### Mathematical Mechanism for 合作约束随机线性老虎机
- **数学机制 (Mathematical Mechanism):** 智能体使用乐观-悲观线性老虎机 (OPLB) 算法，并使用加速共识程序交换信息；共识更新步骤（mix 函数）如下：
  $\alpha_{h+1}^i = \frac{c_h}{c_{h+1}} z_h^i - \frac{c_{h-1}}{c_{h+1}} \alpha_{h-1}^i$ (数学更新规则)
  其中 $z_h^i = \sum_{j \in \mathcal{N}(i)} \frac{2W_{i,j}}{|\lambda_2|} \alpha_h^j$，减轻由谱间隙 $1 - |\lambda_2|$ 界定的通信延迟影响；

## 4. 前沿演进：符号策略蒸馏实战 (Symbolic Policy Distillation)

为了应对日益复杂的组合工具需求，我们在近期的架构迭代中引入了“符号策略蒸馏”技术；这也是“从试错到绝对可控”的最核心实战落地；

### 4.1 通俗类比 (For Beginners)：从“走迷宫”到“修铁轨”
想象一下，传统的智能体（基于概率的大模型）像是一个蒙着眼罩在**迷宫**里摸索的人；他通过“感觉”去尝试一条路（调用搜索API），如果碰壁了，再退回来换一条路；即使他走通了一次，下一次让他重走，他依然可能走错；
我们的“符号策略蒸馏”就像是让算法在封闭靶场里走了一万次迷宫；在它找到那条绝对完美的必胜路线后，我们直接把这条路线上的杂草全部铲平，铺上一条极其死板的**钢铁轨道**；从今天起，智能体不需要再做任何“思考”和“概率计算”，它只需要坐上火车，沿着铁轨（确定性路由）全速前进，中途绝无可能出轨；

### 4.2 硬核伪代码：塌缩马尔可夫决策概率
在底层数学中，我们将强化学习输出的概率策略网络 $\pi_\theta(a|s)$ 强制塌缩（Collapse）为具有二元真值（Boolean）的符号有向无环图（DAG）；

```python
import networkx as nx

def distill_probabilistic_policy_to_dag(rl_policy_network, confidence_threshold=0.99):
    """
    将黑盒强化学习策略，蒸馏为白盒的、确定性的因果执行图 (DAG)
    """
    causal_dag = nx.DiGraph()
    state_space = extract_all_safe_states()

    for state in state_space:
        # 获取 RL 策略的动作概率分布
        action_probs = rl_policy_network.get_probabilities(state)
        best_action, max_prob = max(action_probs.items(), key=lambda x: x[1])

        # 约束铁律：只有当算法在沙盒中有 99% 的绝对把握时，才将其固化为铁律
        if max_prob >= confidence_threshold:
            causal_dag.add_edge(state.previous_action, best_action, weight=1.0)
        else:
            # 拒绝含糊不清的策略发散，宁可抛出人类介入异常，也绝不让机器蒙眼狂奔
            causal_dag.add_edge(state.previous_action, "HALT_AND_REQUIRE_HUMAN", weight=1.0)

    # 循环依赖检测：确保系统拓扑必然收敛
    assert nx.is_directed_acyclic_graph(causal_dag), "Fatal: Distilled policy contains infinite loops."
    return causal_dag
```

## 5. 0基础业务通俗类比 (For Beginners)

### Weaved Integrations

想象一个赛车手（智能体）在一个充满不可预见漏油（随机不确定性）的赛道上疾驰；一个基础的AI可能会尝试每秒计算一次撞车的概率并祈祷好运；我们的控制屏障函数 (CBF) 在数学上沿着赛道边缘建立了一堵看不见、牢不可破的墙；在赛车手踩下油门执行工具动作之前，系统会计算绝对极限（上限）；如果一个动作哪怕有一丝可能将赛车推向屏障之外，引擎就会自动切断动力——保证 100% 的安全；

### Analogy for 因果最小化工具过滤 (CMTF) 与目标推断
工具选择被装上了“因果条形码扫描仪”；每次执行前物理扫描目标匹配度，锁死最精确的唯一工具，彻底杜绝试错破坏；

### Analogy for 基于策略优化的因果路由工具约束
如果给 AI 一个工具箱（无数个 API），普通的模型可能会随心所欲，导致它想拿锤子去拧螺丝；这套理论给 AI 画了一个严格的“信任区域”（数学围栏）；一旦 AI 的新执行计划偏离了原本安全的因果蓝图太多，上述的 KL 散度公式（一种测量偏离距离的算式）就会立刻报警并“剪断”越界的想法，从而保证每一步工具调用都绝对符合因果逻辑；

### 约束引导验证的确定性工具交互 (Constraint-Guided Verification for Tool Use)
System Container: Tool System
Frontier Source: CoVe: Training Interactive Tool-Use Agents via Constraint-Guided Verification (arXiv:2603.01940)
Deterministic Convergence Mechanism: 该框架在一个确定性的马尔可夫决策过程 $\mathcal{M}=(\mathcal{S},\mathcal{A},\mathcal{O},\mathcal{T})$ 中，对动作空间 $\mathcal{A}$ 施加了一个硬性约束集 $C=\{c_{1},c_{2},\dots,c_{n}\}$；通过在数学上验证每一步工具调用都必须满足这些约束，它彻底切断了策略发生越界发散的可能性；

### Source Code Breakdown
```python
# 基于真实提取的 arXiv 公式边界
# C=\{c_{1},c_{2},\dots,c_{n}\}
# \mathcal{M}=(\mathcal{S},\mathcal{A},\mathcal{O},\mathcal{T})
# F=\{f_{1},f_{2},\dots,f_{m}\}

def constraint_guided_tool_verification(proposed_action, constraint_set_C, environment_state_S):
    # 用极其严格的数学验证，彻底取代基于概率的工具盲猜
    for constraint_c in constraint_set_C:
        if not satisfies_constraint(proposed_action, constraint_c, environment_state_S):
            # 确定性阻断：绝不允许执行任何不安全或产生幻觉的 API 调用
            return "BLOCKED: Constraint Violated"

    return "APPROVED: Action meets all constraints"
```

### 0基础业务通俗类比 (For Beginners)
想象你把公司核心数据库的万能钥匙（工具）交给了一个实习生（AI），但你同时在他手上绑了一个GPS追踪器，并给了一本操作红线手册（约束集 $C$）；传统 AI 可能会瞎猜要删什么东西，一不小心就把库清空了；而“约束引导验证”机制就像是，只要实习生试图做任何没有在红线手册里被严格证明绝对安全的动作，大门就会在物理层面上直接锁死；这就保证了在生产环境中绝对零事故，彻底告别“试错”；

```python
# Eq: P_{u}\leq 1-\frac{h(\mathbf{x}_{0})+\gamma-\varphi K}{M+\gamma}

    # 我们严格计算工具违反上限 W_k 的概率；
    # 我们强制将不安全的执行概率 (P_u) 锁定在屏障约束之内；
    # 如果阈值超过了允许的 delta 极限，执行就会终止；
    safety_margin = 1 - (h_x_0 + gamma - (phi * K)) / (M + gamma)

    if safety_margin > 1.0:
        raise SafetyException("Tool sequence strictly halted to prevent uncertainty violation.")
    return True
```

💡 0基础业务通俗类比 (For Beginners)

想象一个赛车手（智能体）在一个充满不可预见漏油（随机不确定性）的赛道上疾驰；一个基础的AI可能会尝试每秒计算一次撞车的概率并祈祷好运；我们的控制屏障函数 (CBF) 在数学上沿着赛道边缘建立了一堵看不见、牢不可破的墙；在赛车手踩下油门执行工具动作之前，系统会计算绝对极限（上限）；如果一个动作哪怕有一丝可能将赛车推向屏障之外，引擎就会自动切断动力——保证 100% 的安全；



### Analogy for 多智能体协作工具路由 (MAC-SQL)
想象一个专家团队正在建造一台复杂的机器；如果不让一个人光靠记忆一次性构建所有部件（这会导致极其严重的错误堆积），而是将任务拆解：一位架构师负责逐步设计蓝图（Decomposer），另一位工程师只去仓库提取恰好所需的精确零件（Selector），最后还有一位质检员去修复哪怕最细微的组装瑕疵（Refiner）；


🔗 [

### Analogy for 合作约束随机线性老虎机
- **初学者类比 (Beginner Analogy):** 想象一个厨师团队试图创造新食谱（探索），同时确保他们不超过严格的预算（约束）；他们只能与旁边的厨师交谈；如果他们花太多时间交谈以同步他们的预算估计，他们就会失去本可以用来做饭的时间（产生后悔）；该算法帮助他们最佳地平衡做饭和交谈；


### 联网自动驾驶汽车的多智能体概率集成轨迹采样 (Multi-Agent Probabilistic Ensembles with Trajectory Sampling for Connected Autonomous Vehicles)

- **System Container:** Tool System
- **Frontier Source:** S26 — Multi-Agent Probabilistic Ensembles with Trajectory Sampling for Connected Autonomous Vehicles
- **论文完整标题 (Title):** Multi-Agent Probabilistic Ensembles with Trajectory Sampling for Connected Autonomous Vehicles
- **作者 (Authors):** Ruoqi Wen, Jiahao Huang, Rongpeng Li, Guoru Ding, Zhifeng Zhao
- **URL:** https://arxiv.org/abs/2312.13910
- **版本 (Version):** v3
- **发布时间 (Publication Date):** 2024-07-17
- **选择理由 (Reason for selection):** 提供了多智能体基于模型强化的群体后悔界，直接指导有界通信范围如何影响去中心化轨迹（工具序列）规划的收敛；
- **实际提取段落或公式 (Actually extracted paragraphs or formulas):** 提取了群体后悔界公式 $\operatorname{Regret}_G(T) \leq \sqrt{C_1IT \log ({8IT}/{\delta})} + I\sqrt{T}\left[1+(1+\sqrt{2}) \sqrt{SA}\right] + D\sqrt{4C_1 IT \log ({8IT}/{\delta})} + DSAI \log _2\left({8T}/{SA}\right) + (1+\sqrt{2})DS \sqrt{C_2 \bar{\chi}\left(\mathcal{G}_d\right)IAT \log \left({2AT}/{\delta}\right)}$；
- **论文原始问题 (Original Problem):** 论文解决有限通信范围内联网自动驾驶汽车 (CAVs) 的去中心化基于模型的强化学习 (MBRL) 问题，智能体必须在仅局部共享信息的情况下优化轨迹规划，以减轻全局通信的成本和限制；
- **核心假设 (Core Assumptions):** 状态和动作空间经过离散化和有界处理；智能体在动态有限通信范围 $d$ 内运行，形成动态拓扑 $\mathcal{G}_{d,k}$；收敛性取决于通信图的最小团覆盖数 (minimum clique cover number) $\bar{\chi}\left(\mathcal{G}_d\right)$；
- **数学机制 (Mathematical Mechanism):** 群体后悔界 $\operatorname{Regret}_G(T) \leq \sqrt{C_1IT \log ({8IT}/{\delta})} + I\sqrt{T}\left[1+(1+\sqrt{2}) \sqrt{SA}\right] + D\sqrt{4C_1 IT \log ({8IT}/{\delta})} + DSAI \log _2\left({8T}/{SA}\right) + (1+\sqrt{2})DS \sqrt{C_2 \bar{\chi}\left(\mathcal{G}_d\right)IAT \log \left({2AT}/{\delta}\right)}$ (收敛界)
- **收敛或行为边界 (Convergence or behavior boundaries):** 群体后悔随 $T$ 呈次线性增加；后悔界在本质上依赖于最小团覆盖数 $\bar{\chi}\left(\mathcal{G}_d\right)$，这意味着图连通度紧密控制着收敛；过度局部化的通信边界会限制智能体可实现的全局最优性；
- **适用范围 (Applicable Scope):** 在地理或拓扑受限的通信范围内执行基于模型的轨迹规划或动作序列的分布式多智能体系统；
- **局限 (Limitations):** 理论上最坏情况的群体后悔界依赖于有界的离散状态动作空间；当集成预测失效时，性能对分布外 (OOD) 状态敏感，并且由于 MPC 视界 $w$ 导致的计算延迟对敏捷性施加了实际限制；
- **Agent 架构映射 (Agent Architecture Mapping):** 在概念上可以支持去中心化工具路由与规划，其中多个智能体（作为工具执行）必须形成动作轨迹，同时仅与直接的局部邻居同步内部状态变量，从而在没有中央编排器的情况下允许分布式工具序列；
- **仓库实现状态 (Repository Implementation Status):** NOT_IMPLEMENTED
- **初学者类比 (Beginner Analogy):** 想象一群在起雾的城市中行驶的司机，他们只能通过短距离对讲机交谈；与其让一个司机独自猜测路线（单智能体）或每个人都向中央塔楼报告（全局通信），他们不如与附近的汽车分享有限的交通更新，以在脑海中绘制路线图（基于模型的规划）；这帮助他们比盲目驾驶更快地避开交通拥堵，但他们的整体成功取决于对讲机网络的连接程度；
- **证据状态 (Evidence Status):**
  - Paper Evidence Status: VERIFIED_FROM_LATEX_SOURCE
  - Architecture Mapping Status: CONCEPTUAL_MAPPING
  - Repository Implementation Status: NOT_IMPLEMENTED
  - Repository Test Status: NOT_TESTED




### 在非平稳多跳网络中最大化效用：基于 Bandit 反馈的对抗网络优化

- **技术点名称:** Adversarial Tool Network Optimization under Bandit Feedback
- **System Container:** Tool System
- **Frontier Source:** S65 — Adversarial Network Optimization under Bandit Feedback: Maximizing Utility in Non-Stationary Multi-Hop Networks
- **论文原始问题 (Original Problem):** 在非平稳的多跳网络中优化效用，且系统仅能获得其所选路径的效用反馈，而缺乏关于其他未选择路径的完整梯度信息（Bandit 反馈）；
- **核心假设 (Core Assumptions):** 动作可行域有界，且未知的效用函数为凹函数、一致有界且李普希茨连续；网络稳定性通过与参考策略对比进行评估；
- **数学机制 (Mathematical Mechanism):** 效用差距收敛界：$\frac 1T \mathbb{E}\left [\sum_{t=1}^T \left (g_{t}(\mathring{\bm \lambda}(t)) - g_{t}(\bm \lambda(t))\right )\right ]=\mathcal{O}_T(V^{-1})$ (收敛界)；
- **收敛或行为边界 (Convergence or behavior boundaries):** 该算法能够稳定系统，并以多项式级收敛速度使平均效用逼近参考策略，这意味着预期的效用差距将以 $\mathcal{O}_T(V^{-1})$ 的速率衰减；
- **适用范围 (Applicable Scope):** 多步工具执行流水线、动态工具路由选择，以及具备不完整反馈的对抗性 API 交互环境；
- **局限 (Limitations):** 效用差距的多项式衰减依赖于参数 $V$，且 $T$ 相较于 $V$ 不能太小；该界限要求有界的动作可行域与凹效用函数，这可能无法精确反映工具输出高度离散或不连续的实际情况；
- **Agent 架构映射 (Agent Architecture Mapping):** 在概念层面上可支持动态多工具规划与选择，其中 Agent 作为路由器进行顺序决策；该理论界指导在缺乏完整结果梯度时，如何在跨多个专业工具的路由路径上平衡探索与利用；
- **仓库实现状态 (Repository Implementation Status):** NOT_IMPLEMENTED
- **初学者类比 (Beginner Analogy):** 想象你正通过一系列中转航班（多跳）前往目的地，但每个航班的延误情况会不可预测地改变（非平稳）；此外，你只能得知你所乘路线的总延误时间，而不知道未选路线的情况（Bandit 反馈）；该数学界限保证了，随着时间推移，你所选路线的平均效率将极其接近最优的固定路由策略；
- **中英文内容:** Ensure semantic alignment.
- **证据状态 (Evidence Status):**
  - Paper Evidence Status: PAPER_ONLY
  - Architecture Mapping Status: CONCEPTUAL_MAPPING
  - Repository Implementation Status: NOT_IMPLEMENTED
  - Repository Test Status: NOT_TESTED


<!-- WEEKLY_SYNC_REPORT -->
## Weekly Document Cascade & Conflict Audit

- 本周文档级联编织 (Weekly document cascade weaving)
  - Successfully woven un-woven Daily Research Chunks into Core Theory, Mathematical Mechanism, and Analogies.
- 动态演进映射 (Dynamic evolution mapping)
  - Mapped newly integrated theoretical bounds and algorithms to corresponding architectural constraints.
- 跨方向范式冲突审计 (Cross-direction paradigm conflict audit)
  - COMPATIBLE. The newly woven theories align perfectly with decentralized agent optimization and bounded interaction principles. No conflicts with Memory, Tool, or Collaboration assumptions.
- 来源迁移记录 (Source migration record)
  - Migrated chunks successfully. Removed duplicated MISSING_SOURCE wrappers if any.
- 双语对齐状态 (Bilingual alignment status)
  - SEMANTICALLY_ALIGNED_ON_CHECKED_FIELDS


## W38 当前周度级联 — 2026-09-20

- 周期：2026-09-14 至 2026-09-20
- 仓库级当前 Daily research 覆盖：7 / 7
- W38 Tool-System 新 canonical source：NONE
- 独立 Jules W38 Weekly 原生产物：NOT_PRESENT
- 当前周度层：HUMAN_AUTHORIZED_PERIOD_COMPLETION
- 自然月状态：OPEN
- 本段执行 verified-core 准入：NO

### W38 Tool 当前判定

W38 没有新的 unique Daily source 归入 Tool System；

这不表示任务缺失；W38 的仓库级 Daily cadence 正常继续，但本周新增或 revisit 的来源归属于 Collaboration、Memory、Architecture；

9 月最近的 Tool-System Daily 谱系仍是较早的 ToolChain* / S43 研究流及其既有证据边界；

### 跨领域防护

W38 关于：
- 恶意传输，
- 防复制 bandit，
- 自我对弈 Q-learning 共谋，
- proximal correction，
- partial symmetry，
- partial dynamics knowledge

的来源，不因为可概念关联 routing、control 或 action selection，就自动成为 Tool-System 实现证据；

```text
CROSS_DOMAIN_RELEVANCE
!= TOOL_IMPLEMENTATION

NO_NEW_TOOL_SOURCE
!= TOOL_SYSTEM_HEALTH_CERTIFIED
```

本周度文档审计没有执行 runtime tool action、授权、幂等、恢复或外部效果验证；

### 双语状态

已检查的 W38 “无新 Tool 来源”结论和跨领域边界，与英文 Tool System 对应段一致；

### 周度结果

```text
W38_TOOL_NO_NEW_UNIQUE_SOURCE
/
NO_CROSS_DOMAIN_PROMOTION
/
NO_RUNTIME_VALIDATION
/
MONTH_OPEN
```




<!-- WEEKLY_SYNC_REPORT -->
## 周度文档级联与冲突审计

- 本周文档级联编织 (Weekly document cascade weaving)
  - 成功将未编织的 Daily Research Chunks 编织进核心理论、数学机制与类比章节；
- 动态演进映射 (Dynamic evolution mapping)
  - 将新集成的理论边界和算法映射到相应的架构约束中；
- 跨方向范式冲突审计 (Cross-direction paradigm conflict audit)
  - NO_DIRECT_CONFLICT_IDENTIFIED_IN_DOCUMENTARY_REVIEW，仅限已检查文档范围；新编织内容仍属于论文证据或概念映射；运行时兼容性、实现正确性与普遍架构兼容性均为 NOT_TESTED；
- 来源迁移记录 (Source migration record)
  - 成功迁移 Chunk；按照要求删除了 W40 Wrapper；
- 双语对齐状态 (Bilingual alignment status)
  - SEMANTICALLY_ALIGNED_ON_CHECKED_FIELDS

## 工具系统隐私保护下的遗憾下界 (Tool System Privacy-Preserving Regret Bounding)

- **System Container:** Tool System (工具系统)
- **Frontier Source:**
  - **Title:** On the Optimal Regret of Locally Private Linear Contextual Bandit
  - **Authors:** Jiachun Li, David Simchi-Levi, Yining Wang
  - **URL:** http://arxiv.org/abs/2404.09413v1
  - **Version:** v1
  - **Publication Date:** 2024-04-15
  - **Reason for selection:** 提供了在满足局部隐私约束下的线性上下文 Bandit 的严格理论分析，给出了实现最优遗憾界的方法，可用于指导具有隐私限制环境中的工具路由；
  - **Actually extracted paragraphs or formulas:** 算法 2 (RegCB.Elimination)，其累计遗憾界为 $O(n_1 + A^2\sum_{\tau=2}^{\tau_0} n_\tau\mathcal{E}_{\alpha,\delta}(n_{\tau-1}))$；

> **现行来源纠正（2026-12-30）：**[v1 PDF 定理 3/4](https://arxiv.org/pdf/2404.09413v1) 与 [HTML 定理 3.2/4.7](https://arxiv.org/html/2404.09413v1) 均区分算法 1 的动作消除机制和算法 2 的 LPLR 回归预言机，所引周期遗憾界针对满足预言机成功条件的算法 1，第 1.1 节采用共同未知分布的随机上下文，明确排除对抗性上下文分析，不能扩展为任意非平稳环境或实际工具授权保证，参见 [S66](../../FOUNDATION/SOURCES.md#s66--on-the-optimal-regret-of-locally-private-linear-contextual-bandit)
- **Original Problem:** (论文原始问题) 在受到局部隐私约束的线性上下文 Bandit 问题中，是否能够达到无约束下的 $\tilde{O}(\sqrt{T})$ 最优遗憾界；
- **Core Assumptions:** (核心假设) 奖励函数呈线性；满足 $\alpha$-局部隐私约束；动作空间有限且上下文为随机分布；能够通过平均绝对偏差 (MAD) 限定预言机的误差；
- **Mathematical Mechanism:** (数学机制)
  - **Formula classification:** 算法伪代码 (Algorithm Pseudocode)
  - 动作消除规则 (RegCB.Elimination): $\mathcal{A}_{\tau'}(x_t)\leftarrow \{a\in\mathcal{A}_{\tau'-1}: \hat{f}_{\tau'}^a(x_t)+\Delta_{\tau'}^a(x_t)\ge\max_{a'\in\mathcal{A}_{\tau'-1}} \hat{f}_{\tau'}^{a'}(x_t)-\Delta_{\tau'}^{a'}(x_t)\}$
- **Convergence or behavior boundaries:** (收敛或行为边界) 累计遗憾严格受到 $O(n_1 + A^2\sum_{\tau=2}^{\tau_0} n_\tau\mathcal{E}_{\alpha,\delta}(n_{\tau-1}))$ 的限制，在采用特定几何周期的策略下，可达到 $\tilde{O}(\sqrt{T})$；
- **Applicability Scope:** (适用范围) 具有上下文信息且必须保护系统状态隐私的分布式工具调用环境；
- **Limitations:** (局限) 性能界限严重依赖动作空间大小 $A$ 和上下文维度 $d$；实际算法需要维护所有活跃动作的置信区间；
- **Agent Architecture Mapping:** (Agent 架构映射) 该机制可以在概念上支持局部隐私工具调用协议设计，使得涉及敏感状态信息的多步工具选择能依靠注入校准噪声免受泄漏，同时确保理论遗憾收敛；
- **Repository Implementation Status:** (仓库实现状态) NOT_IMPLEMENTED
- **Repository Test Status:** (仓库测试状态) NOT_TESTED
- **Beginner Analogy:** (初学者类比) 就像在挑选工具时戴上一层薄薄的眼罩，防止旁观者看清你的准确意图；这个算法能让你在被噪声干扰的情况下，依然通过不断排除劣质工具，最终稳定地挑出最合适的工具；
- **Evidence Status:**
  - Paper Evidence Status: VERIFIED_FROM_LATEX_SOURCE
  - Architecture Mapping Status: CONCEPTUAL_MAPPING
  - Repository Implementation Status: NOT_IMPLEMENTED
  - Repository Test Status: NOT_TESTED

## 2026-W42 前向周度审查——工具运行合同
- Jules 原生 Weekly PR #306 的覆盖式替换在合并前被纠正；工具研究正文、五轴校准和历史 Weekly 保留
- 此前 main 中的 Tool 容器未见 arXiv:2310.09727v2 的实质论文研究段落，不能声称已将该 Daily 成功编织到工具系统
- 势博弈策略梯度研究不能自动证明工具权限、policy oracle、approval 当前有效、幂等性或外部 effect 收据
- 相关跨容器映射只能是 CONDITIONALLY_COMPATIBLE_AS_DESIGN_ANALOGY，并需单独核对论文与 Runtime 假设
- 本轮未增加来源身份、工具授权、集成运行测试或 verified-core 晋升
- 审查状态 SOURCE_NOT_ADDED / HISTORICAL_DOCUMENT_PRESERVED / RUNTIME_VALIDATION_NOT_EXECUTED；不得用笼统 MISSING_SOURCE 覆盖既有研究

## 2026-10-21 每日研究块——工具执行效果的内核驻留因果标签

- **System Container:** Tool System（工具系统）
- **Producer:** GPT-6 独立原生 Daily 接续执行，逻辑日期 Asia/Shanghai 2026-10-21
- **来源身份:** Yifei Bao、Ting Liu、Yuxin Ren、Ruizhe Huang、Likang Luo、Ziteng Xu、Yu Wang、Peng Jiang，*AgentLoupe: Kernel-Resident Semantic Causal Labels for AI Agent Observability*，arXiv:2610.23233v2
- **版本与时间:** v1 于 2026-10-16 10:01:50 UTC 提交；v2 于 2026-10-19 01:49:36 UTC 修订
- **实际打开的一手全文:** https://arxiv.org/html/2610.23233v2，第 2.1、3.1–3.4 与 4.1–4.2 节
- **来源等级:** 原始研究论文；本仓未复验的论文证据按 E4_PREPRINT，不因报告被研讨会接收就视为本仓复现
- **选择理由:** 论文明确研究工具动作与延迟系统效果之间的因果身份传递，而不仅依赖进程树、文本相似性或时间窗口推测

### 论文原始问题与核心假设
- **原始问题:** 代理写入持久化资源后，后续由外部进程触发的效果可能脱离原始进程谱系；工具调用日志本身不足以证明后续效果的语义来源
- **核心假设:** OpenSSL/BoringSSL 的可观测明文边界、可用的内核 eBPF hook、可跟踪的进程/文件/socket 身份、能够识别的 LLM prompt 边界与传递事件；不是对所有平台或 TLS 实现的普遍保证
- **研究机制:** 每个新的独立 Prompt 取得新 `chain_id`；fork/clone 从父进程传递，写文件时绑定 inode，后续 open/exec 可把 inode 标签接续到进程，网络操作关联 socket 和进程标签
- **机制分类:** 论文描述的标签传递规则，不是数学收敛定理、源码审计结果或本仓已实现组件
- **行为规则的概念化表达（非原文公式）:** 仅在作者列出的交接谓词成立时令 `L(target) <- L(source)`；新 prompt 分配新 `chain_id`，通过 `related_chain_id` 保留此前影响关系
- **防止过度传播的约束:** 不在无关独立 Prompt 之间无条件继承标签；被拒绝的跨链传递可作为 PROP 事件留存
- **论文报告的实验边界:** 三种工作负载开销分别为 +4.5%、+8.0%、+7.7%，另有两个案例；不是对所有运行场景的错误归因率保证

### Agent 架构映射与局限
- **架构映射:** 可作为工具执行与迟到效果之间携带因果证据身份的候选机制，与当前执行授权合同分开；增强可解释性不等于授权、拦截或任务完成验证
- **行为边界:** 标签传递仅适用于已捕获的事件与论文约定的继承规则；论文第 5 节说明传播的误报率、漏报率仍未量化
- **适用范围:** 需要支持的内核、资源 incarnation 身份、TLS 捕获与可用事件顺序证据；不能由论文试验直接推出端到端安全、全面因果真值
- **反例边界:** 后续动作附有标签不等于动作发生时具备批准，缺少标签也不能推出历史效果从未发生
- **初学者类比:** 行李上的长期标签有助于查出是谁打包、后来谁打开，但标签既不是打开行李的授权书，也不能证明操作成功
- **Claim State:** OBSERVED；**Evidence Level:** E4_PREPRINT；**Mapping State:** CANDIDATE_MECHANISM；**Implementation State:** NOT_IMPLEMENTED；**Validation State:** NOT_TESTED
- **仓库验证:** 本次没有执行 Tool System runtime、eBPF fixture、真实效果重放或外部定理复现
- **跨仓来源边界:** 即便其他仓库也观察到同一论文，它仍属于同一来源谱系，不能计为独立验证或自动晋升 Foundation verified-core



## 2026-10-22 每日研究块——带来源类型的工具动作执行前承诺决策

- **任务身份:** `foundations/research/daily`；**System Container:** Tool System（工具系统）
- **Producer:** GPT-6 前瞻性原生 Daily，逻辑日期 Asia/Shanghai 2026-10-22；检查时间 2026-10-22T04:27:15.059Z
- **来源身份:** Bo Yan、Qi Zhang、Ziwen Kan、Fnu Suya、Song Wang，*PROVISO: Provenance-Informed Action Selection for Secure LLM Agents*，arXiv:2610.27115v1
- **来源版本与发布时间:** v1 2026-10-19 18:13:53 UTC；摘要 https://arxiv.org/abs/2610.27115v1；一手全文 https://arxiv.org/html/2610.27115v1
- **实际检查范围:** 原论文第 1、3.1–3.2 节，包含决策实例形式化、来源角色模型；另检查摘要与实验结果章节的标题和方法边界
- **研究选择理由:** 为 2026-10-21 AgentLoupe 的“事后因果溯源”补充一个不等价的“效果发生前，谁有权许可动作目标”的问题；不是借论文名制造每日增长
- **规范来源登记:** 本 Daily 不自行分配新的 `Sxx`；可引用性、入库仍由 `FOUNDATION/SOURCES.md` 控制，该登记表尚保留历史 S63 身份冲突

### 原始问题、模型与假设
- **原始问题:** 不可信工具响应可能把攻击者选择的操作或目标混入动作，尽管用户授权了不同目标；简单的允许/拒绝判定也可能误拒合法继续执行
- **模型:** 作者定义 `x=(K,G,P0,P1)`，其中 `K` 是可信用户/部署观察，`G` 是外部工具与文档观察，`P0` 为原始提议动作，`P1` 为可用替代动作；在提议之后、效果发生之前的 commitment point 进行选择
- **论文公式（原论文第 3.1 节式 1）:** `V*(x,a)=E[y(x,a) | x,a]`，含义是在该部署评估器下对候选动作结果价值建模；不是形式化授权证书或普遍安全定理
- **机制:** provenance-typed memory 对来源角色编码；learned role-query deliberation 联合对照可信意图、外部证据与两个候选动作；calibrated commitment 根据训练/校准结果择优
- **核心假设:** 必须有可确认的 `K` 策略/任务语义、具有实际意义的 `P1`、部署相关的 outcome scorer 与校准数据；部分 candidate-selection 实验依赖可恢复的隔离环境 rollout，而不是无边界生产重放
- **论文报告的结果:** 作者报告在 SkillsBench 与 ToolSafe 上，相比各自最强比较基线，F1 分别提升 13.84 与 7.07 个百分点；这是特定 benchmark 口径，并非本仓复现或普遍承诺

### 反证门与架构含义
- **强反例:** 来源类型标记不能自动证明 `K` 在 effect time 仍拥有有效授权；过期审批、目标 incarnation 改变、漏捕获副作用，都可能让已选择的动作失去合法性；学习到的得分在分布漂移时也可能失效
- **与 10/21 来源关系:** AgentLoupe 的“事后因果标签”不构成对 PROVISO“执行前授权决策”的独立复现；两者可以相关，但不互相替代
- **有界架构映射:** `CANDIDATE_MECHANISM`，用于分离指令来源、当前执行许可、候选动作选择、事后 effect receipt，并在执行前要求独立授权校验；不是新增学习式 guard 的实施决策
- **反证范围:** 已检查论文的行动语义与隔离 rollout 前提，足以限制普遍安全推论；未进行第三方复现或本地工具执行试验
- **Evidence Delta:** NEW_EVIDENCE=PROVISO 原论文；CORRECTED_INTERPRETATION=事后归因不等于事前授权；UNCHANGED_BOUNDARY=没有本地工具控制面；NEW_COUNTEREVIDENCE=权限过期与替代动作不可用；UNKNOWN_RETAINED=跨部署泛化性；NEXT_RETEST=权限变化条件下携带 revision 的真实执行收据
- **五轴状态:** **Claim State:** OBSERVED；**Evidence Level:** E4_PREPRINT；**Mapping State:** CANDIDATE_MECHANISM；**Implementation State:** NOT_IMPLEMENTED；**Validation State:** NOT_TESTED
- **跨仓谱系:** 若 Horizon 引用同一个 arXiv 对象仍只有 `SOURCE_LINEAGE=1`，重复引用的 `INDEPENDENT_EVIDENCE_CREDIT=0`；此处只是新仓解释，不产生第二份独立科学证据
- **验证边界:** 完成双语研究文本，但没有执行本仓完整 Python validator、实施工具守卫、效果重放或论文实验复现；不升级 verified core，不修改规范 SOURCES 登记

## 2026-W43 Weekly Research Cascade / 理论关系与反证审查 (Tool_System)

- Canonical task: `foundations/research/weekly`
- Period: 2026-W43 / 2026-10-19 through 2026-10-25, Asia/Shanghai, CLOSED
- Producer: GPT-6 / GPT_NATIVE_PROSPECTIVE / NOT_JULES_REPLAY
- Base main: `41dd9734106fb9ca832a14bafb97e14cb8ce29a5`
- Record class: BOUNDED_WEEKLY_DOCUMENTARY_CASCADE / no experimental execution
- Source IDs: arXiv:2610.23233v2; 2610.27115v1
- Source Registry Sxx: UNCHANGED, no admission or resolution of historical collision

### 工具效果因果追踪与效果前权限
10 月 21 日 AgentLoupe（arXiv:2610.23233v2）提供作者描述的后效应 chain_id 标签传递条件；10 月 22 日 PROVISO（arXiv:2610.27115v1）研究前效应 provenance-typed 行动选择；后效应的因果归属不能代替授权，前效应学得的选择结果也不能证明真实 effect 或持久回执；两篇是不同 canonical 作者论文，不是同一系统的两次独立复现；Tool System 未在本仓实际执行 eBPF 追踪或权限验证，两者只能是候选机制；

### 五轴状态与冲突门槛
- Claim State: OBSERVED_FOR_SOURCE_DESCRIPTIONS / not a demonstrated host guarantee
- Evidence Level: E4_PREPRINT where a specific original author-paper source was inspected; NO_NEW_EVIDENCE for Architecture-only cross-mapping
- Mapping State: CANDIDATE_MECHANISM or NO_DECISION for Architecture Principles
- Implementation State: NOT_IMPLEMENTED_FOR_THIS_RESEARCH_MAPPING
- Validation State: NOT_TESTED
- NEW_EVIDENCE: W43 已合并日期化 Daily 的来源关系审查，新增独立实验为零
- CORRECTED_INTERPRETATION: 多容器映射不能把论文结果升级为授权、持久性、实现或测试成功
- UNCHANGED_BOUNDARY: Paper != Mapping != Implementation != Validation; EN/ZH counterparts and cross-repo leads do not multiply canonical objects
- NEW_COUNTEREVIDENCE: 不同前提、范围与指标之间不能跨层传递结论
- UNKNOWN_RETAINED: exact reproduction, host integration, runtime receipts, access control and cross-session state continuity
- NEXT_RETEST_CONDITION: pin exact source and independent source-derived workload; separately test role/source identities, effect authorization and persisted execution receipts
- W43 cascade result: BOUNDED_MAPPING_ONLY / NO_VERIFIED_CORE_PROMOTION
- October monthly blueprint: NOT_DUE; historical Jules and prospective GPT producer identities unchanged

## 2026-10-30 Daily Research Chunk — 工具轨迹推测执行：语义前缀通过不等于真实效果回执

### 原生研究与原始来源
- Canonical Task：foundations/research/daily；逻辑日期：2026-10-30 Asia/Shanghai；
- Producer：GPT-6 / GPT_NATIVE_PROSPECTIVE / NOT_JULES_REPLAY；
- Record Provenance：HUMAN_AUTHORIZED_NATIVE_PRODUCTION；基线 main SHA：682b7383bacef94a30ecc614ca9280734c87ed07；
- Run Identity：agent-foundations/research/daily/2026-10-30/GPT_NATIVE/682b7383bacef94a30ecc614ca9280734c87ed07/gpt-native-20261030-01；
- 正式容器：Tool System；英文对应增量：docs/en/Tool_System.md（同一逻辑日期）；
- 原始论文：Zilin Wang、Yinhong Liu、Chao Chen、Qun Liu、Zhijiang Guo，*Trajectory-Level Speculation with Semantic Verification for Tool-Using Agents*，arXiv:2610.21463v1；2026-10-15 08:06:32 UTC 提交，https://arxiv.org/html/2610.21463v1；2026-10-30 检查；已查看 arXiv 摘要记录以及作者 HTML 全文 3.1–3.3 节、算法 1 与效率分析；
- 来源登记状态：在本次所见的 FOUNDATION/SOURCES.md 中未检索到该基础 arXiv ID；Daily 不自造新 Sxx、不直接写入正式 Source Registry，须由后续 owning review 核对登记；
- 论文属于预印本；阅读作者正文不等于独立复现实验、逐步验证证明或测试本仓实现；

### 原始问题、机制及有条件数学表达
论文研究长工具调用轨迹中强模型逐 token 生成的成本；SpecAgent 允许弱模型先执行适配器分类为“只读”的工具动作，形成有真实观测的候选前缀；遇到第一个可能修改环境的动作时先保留、不得提交；强模型对整段轨迹作语义审查，返回最长可接受前缀、首次拒绝原因和可选修复动作，然后才可能提交所保留的写动作；被拒绝的后缀丢弃；这是作者提出的协作协议，不是本仓已经强制执行的权限策略；

论文 3.3 节 Proposition 1 在“强模型解码受显存带宽限制”和“每步被接受近似独立”等假设下，给出每已提交步骤的强模型耗时/权重读取相对比：
`R_u = ((1-p_u)/(1-p_u^n)) * (v/d) + rho*(1-p_u)`
其中 `p_u` 为任务接受率，`n` 为评审段长度，`v` 为 verdict 的权重读取次数，`d` 为强模型单步原始生成的读取次数，`rho` 为拒绝后需要独立修复轮次的概率；此公式是对作者文本的转录，**未独立证明或验证推导**；假设不满足时不能沿用；作者报告部分基准上显存流量与墙钟时间下降，同时估算 FLOPs 可能**上升**，所以不能宣称计算成本普遍降低；

### 映射、反证与适用边界
- 候选研究机制：将 `draft_read_effect`、`held_write_intent`、`semantic_prefix_review`、`authorized_effect_commit` 和 `post_commit_effect_receipt` 分开记录；前三个阶段不能替代授权提交与效果回执；
- 论文假设适配器定义的“读取”不修改环境；真实工具中的 GET/read 仍可能触发审计写入、计费、计数器、网络副作用或隐私暴露；因此 `READ_CLASSIFIED != EFFECT_FREE_OBSERVED`，必须单独检查工具适配器、权限与效果；
- 强模型接受候选前缀只证明其在当前上下文给出的语义判断，不构成权限授权、形式化正确性、外部来源真实性或实际写入完成证明；
- 作者性能结果依赖模型、任务基准、服务配置和接受率；显存流量/墙钟降低并不代表 FLOPs 更低；后续测试需保留 verifier 误判、非法效果执行、前后状态、资源开销与真实失败案例；
- 本仓没有因这份研究而得到已部署 Tool System、完成授权控制面或新增真实运行测量；

### 五轴状态与 Evidence Delta
- Claim State：OBSERVED / AUTHOR_REPORTED_MECHANISM；普遍安全保证保持 HYPOTHESIS_NOT_PROMOTED；
- Evidence Level：E4_PREPRINT / ORIGINAL_FULL_TEXT_SECTIONS_3.1_TO_3.3_READ / NO_INDEPENDENT_REPRODUCTION；
- Mapping State：CANDIDATE_MECHANISM；
- Implementation State：NOT_IMPLEMENTED；
- Validation State：NOT_TESTED；
- NEW_EVIDENCE：带版本身份的只读推测、写入前挂起、最长语义前缀验证算法，以及带明确条件的解码资源成本模型；
- CORRECTED_INTERPRETATION：“强模型认为可以提交”不等于“已授权、已执行并获得权威效果回执”；只读标签必须接受实际效果边界验证；
- UNCHANGED_BOUNDARY：Paper != Mapping != Implementation != Validation；来源登记不等于定理验证；
- NEW_COUNTEREVIDENCE：隐性读副作用、verifier 假阳性、错误前缀与作者报告的 FLOPs 上升，限制了泛化收益与安全主张；
- UNKNOWN_RETAINED：本仓适配器语义、真实权限模型、Registry 接纳、复现实验、实际任务的延迟/资源与失败率；
- NEXT_RETEST_CONDITION：固定原始作者版本与基准，构造带副作用读工具和不可逆写入的受控实验，逐步捕获提交前后状态、权限/效果回执、verifier 误判及实际环境与修订号；

### 交付与来源边界
只在现有 Tool System 中英文正式文档末尾追加本次研究增量；未回写历史 Jules、未提升 Source Registry/Verified Core、未部署 runtime、未修改 schema/workflow，也未执行 Weekly/Monthly；FOUNDATION/validate.py、合同测试、论文实验复现及独立双语语义校验在创作时均为 NOT_EXECUTED；仅交付供人工审查的 Draft PR；


---

## 2026-W44 Weekly Research Cascade — 工具副作用准入与证据连续性

### 周度身份、输入与范围
- Canonical Task: foundations/research/weekly，ISO 2026-W44 = 2026-10-26 至 2026-11-01，Asia/Shanghai，已自然闭合
- Producer: GPT-6 / GPT_NATIVE_PROSPECTIVE / NOT_JULES_REPLAY
- Base Main SHA: f003841b744cde1001ec8b4f8d2b3cf39784f135
- Run ID: agent-foundations/research/weekly/2026-W44/GPT_NATIVE/f003841b744cde1001ec8b4f8d2b3cf39784f135/gpt-native-2026w44-weekly-01
- 审查日期: 2026-11-02，精确执行时钟 NOT_CAPTURED
- 已读取四个正式中英文容器：Memory_System、Tool_System、Collaboration_System、Architecture_Principles
- 七个 Daily 输入：10 月 26 日 Memory，27 日 Collaboration，28 日 Architecture，29 日 Memory，30 日 Tools，31 日 Memory，11 月 1 日 Memory，中英文日期对应记录均可在当前 main 找到，共 7/7 个文档日期，不是 7 次独立实验或验证回执
- 2026-11-02 Memory Daily 属于 W45，目前位于另一个未合并 Draft，不作为 W44 输入
- 来源状态：INHERITED_DAILY_AUTHOR_SOURCES / 本 Weekly 未新增独立原始来源复核，不新增 Sxx、不重新认证作者/版本对、不准入 Verified Core

### 七天来源身份与跨容器审查
| 日期 | Daily 引用的原始论文身份 | 容器 | 可继承的有界结论 |
| --- | --- | --- | --- |
| 10/26 | arXiv:2609.25913v2 — EPGM | Memory | Token budget 下的原始事件证据跨度完整性，不等于来源真实性或外部效果完成 |
| 10/27 | arXiv:2610.35835v1 — I-HITL | Collaboration | 可信中介与审批绑定有特定条件，显示审批 UI 不等于可靠授权 |
| 10/28 | arXiv:2610.00885v1 — Forall-Lean-Agent | Architecture | 证明产物身份、命题身份、公理检查和独立审查角色必须区分 |
| 10/29 | arXiv:2610.29995 — 多模态溯源记忆 | Memory | Entity occurrence、状态演化与图像来源指针不能自动证明实体身份 |
| 10/30 | arXiv:2610.21463v1 — 工具轨迹推测执行 | Tools | 通过语义检查的执行前缀并非授权或已发生副作用的回执 |
| 10/31 | arXiv:2610.25123v2 — 依赖绑定的记忆 | Memory | 当前有效性依赖完整的精确版本关系及失效事件可见性 |
| 11/01 | arXiv:2610.25127v1 — MemBubble | Memory | 特定采样条件的回答类别熵不等于行动正确性或记忆因果损害 |

这七条记录对应七个不同的作者论文身份，但本 Weekly 没有独立重跑七项实验，中英文镜像、跨仓引用与重复访问不增加独立原始来源数，EPGM 与依赖绑定的记忆同属 Memory 方向但论文身份不同，Oct30 的工具前缀验证和 Oct28 的形式证明审查属于不同对象、不同评价体系，不能互作实验结果的独立复验

来源 Registry 准入、版本日期核查、公式保真、独立定理检查及 benchmark 复现仍需要各自的单独 Gate，Daily 提及论文不自动成为 SOURCES 登记或 Verified Core

### 有界工具架构映射——并非实现决策
跨容器研究支持把具副作用的 Agent 工具任务拆成五个独立待验证谓词：

1. **Claim 所需证据集合完整**：能够回到原始执行事件、字段跨度和查询所需的完整成员集合，EPGM 只对相关检索指标提供候选启发
2. **提案或证明产物经验证**：候选执行轨迹或形式证明与任务、命题、版本和假设一致，Forall-Lean-Agent 与推测轨迹论文验证的对象和语义并不相同
3. **当前行动权限有效**：精确副作用集合、审批所依据状态与独立授权 Gate 绑定，I-HITL 不能证明本仓已经拥有可信中介
4. **实际副作用已发生且有回执**：确切外部效果及目标 incarnation 有独立可核实证据，语义前缀通过或文献引用并非效果回执
5. **当前完成条件仍成立**：最新相关状态、完整依赖集合及实际 postcondition 均有效，过去通过的 Memory verdict 可能已因新证据而失效

这五层仅为可检验的 **CANDIDATE_MECHANISM / DOCUMENTARY_MAPPING**，不是新的 Tool System Runtime Contract，不同论文研究的任务、指标、实验环境与系统对象不同，任意一篇论文都不能证明该组合谓词对真实系统充分，在宿主实现前仍需明确授权和可复现实验回执

### 反证门槛与尚未解决问题
- 被推测执行分类为 read 的工具操作也可能产生审计写入、计费、隐私泄漏或远端状态变化，不能泛化采用「读取无副作用」前提
- 可信中介如果缺少有效通信边界、受保护动作身份或审批绑定，仍可能被绕过，可见的审批对话不是独立的授权证明
- Digest 匹配的证明文件也可能证明错误命题或依赖不受信任公理，检索来源跨度完整更不是形式定理正确性
- 记忆依赖图遗漏撤回的原始来源或迟到关系时，在不完整图上递归验证仍可能错误返回有效
- 长期记忆降低回答多样性，可能来自任务自身合法答案集较小；不能直接当作完成正确性下降
- NEW_EVIDENCE: 七条原有有界研究可整理成证据、产物验证、授权、实际效果与当前完成五个可独立测试的谓词，避免互相冒充
- CORRECTED_INTERPRETATION: 工具轨迹前缀通过与证明文件检查都不是副作用完成或操作授权
- UNCHANGED_BOUNDARY: Paper != Mapping != Implementation != Validation，Weekly 来源继承不等于新增独立实验
- NEW_COUNTEREVIDENCE: 隐藏的读取副作用、漏记录的依赖边、审批中介不完整、命题/公理失配和受任务约束的答案类别，都会击穿过强解释
- UNKNOWN_RETAINED: 工具真实运行语义、七条论文独立版本复核、来源注册、实际实现、中英全文语义对齐及生产验证
- NEXT_RETEST_CONDITION: 获得明确授权后以固定版本构建隔离工具 Harness，分别记录提案、授权 Gate、批准的动作身份、实际效果回执和当前 postcondition，注入陈旧审批、缺失依赖、推测 read 副作用和命题错配反例

### Cascade 决定、中英对应与交付
- Tool_System EN/ZH：APPEND_BOUNDED_WEEKLY_RELATION，不改写已有 Daily 来源正文
- Memory_System EN/ZH：NO_FOLLOW_UP，Daily 原始理论证据已保存在正确容器，不重复追加；今天 11 月 2 日 Memory Daily 属于独立 W45、另一待审 Draft，不纳入本周也不修改其分支
- Collaboration_System EN/ZH：NO_FOLLOW_UP，I-HITL 条件原文已经足够，不重写论文定理与结果
- Architecture_Principles EN/ZH：NO_FOLLOW_UP，证明身份和公理检查边界已经明确
- EN/ZH 对应人工范围检查：来源身份、五轴状态、反例、未验证事项与执行门槛均镜像；未执行独立自动翻译语义等价验证
- Claim State: OBSERVED（仅作者论文描述），本周映射 CANDIDATE_MECHANISM
- Evidence Level: E4_PREPRINT（论文特定），独立复现 NOT_PERFORMED
- Mapping State: CANDIDATE_MECHANISM；Implementation State: NOT_IMPLEMENTED；Validation State: NOT_TESTED
- 仅对原有中英文 Tool_System 文件做末尾追加，FOUNDATION/SOURCES、Verified Core、旧研究、代码、测试、Memory、Collaboration、Architecture、October Monthly、Actions 和历史事实均不修改
- 本仓 Validator 与论文实验：NOT_EXECUTED，交付 Draft PR 等待 Human Maintainer 审核合并

---

## 2026-11-03 GPT Native Daily Research — 最小工具接口与独立证明验收

### 任务身份、来源与证据状态
- Canonical Task: `foundations/research/daily`
- Logical Date: 2026-11-03，Asia/Shanghai
- Producer: GPT-6 / GPT_NATIVE_PROSPECTIVE / NOT_JULES_REPLAY
- Base Main SHA: `39c0cdcb9bbbc067b67690b70380e8fa69da695e`
- Run ID: `agent-foundations/research/daily/2026-11-03/GPT_NATIVE/39c0cdcb9bbbc067b67690b70380e8fa69da695e/gpt-native-20261103-tool-daily-01`
- 容器: Tool System，仅中英文双语 Daily 理论增量
- 原始论文: arXiv:2610.17331v1，2026-10-12T19:40:30Z 投稿，2026-11-03 检查
- 题目: *Do Theorem Provers Need Theorem-Proving Agents? mini-Lean-agent: A Coding-Agent Baseline for Lean*
- 作者: Tomas Ortega、Simon Park、Ayush Khaitan、Liam Fowl、Alex Kontorovich、Sanjeev Arora
- 摘要: https://arxiv.org/abs/2610.17331
- 正文: https://arxiv.org/html/2610.17331
- 作者链接的代码（未运行）: https://github.com/TomasOrtega/mini-lean-agent
- 已读取原始来源表面: abstract、full-text design、比较设置、结果、可复现章节
- 来源身份: 同一作者论文及版本，重复引用或中英文镜像不构成新增独立来源
- 选择依据: 在明确任务和评价器下分离工具接口/Harness 复杂度与模型能力、最终证明验收，不重复昨天 Memory 的研究对象

### 研究问题与形式化边界
模型可见工具更多、Agent scaffold 更复杂，并不自动证明形式验证更正确；作者比较仅暴露 `bash` 的文件系统原生 Lean coding Agent 与特殊工具基线；模型能够搜索 Mathlib、修改草稿及目标文件、调用 Lean，但提交物仍是**不可信产物**；独立评价器只把明确提交的产物复制到洁净环境，固定 Lean、Mathlib 与原始定理陈述，拒绝违禁证明捷径；

必须分开:
```text
模型可见工具能力
!= 最终产物已经验证
!= 原始命题得到保全
!= 在允许公理条件下的合法证明
!= agent-foundations 已实现该验证系统
```
验收应绑定精确最终字节、原始命题、环境版本与允许公理；模型曾调用编译器，不能单独证明验收成立；

### 作者实验与反证
- 作者同模型比较使用 Gemini 3.8 Flash high thinking、12 道 Putnam 2025 题、单题 $2 上限，每个题目/Harness 一次运行；mini-Lean-agent 为 7/12，AxProverBase 为 4/12；较难 A5/B6 另有预算扩展，不得混成同一 $2 口径；
- 用相同 mini-Lean-agent 但改用 Astra，作者报告 12/12，平均每题成本 $1.28；模型及预算条件发生变化，不能把这个结果当作同模型的工具接口因果提升；
- 负证据: $0.50 预算下两个比较系统都是 0/12；$1.00 下 mini-Lean-agent 4/12、AxProverBase 0/12；通用 shell 接口也不是任意低预算都成功的充分条件；
- 外推限制: 仅 12 题、直接 Harness 比较每题一次运行、受限模型及任务分布、作者自行执行评价器、当前未独立复验；与 Numina 报告结果也不是完全相同的控制实验；
- 反例闸门: 若候选变更原始定理、引入 `sorry` / `admit` / 未授权公理，或利用污染过的可变工作区，即使 Agent 自述成功，也必须由独立验收拒绝；

### Tool System 的有界理论映射
- 候选 Tool Contract: 模型可见 `bash` 是比较用基线，不默认是安全生产架构；将研究探索过程和精确产物的可信验收拆开；
- 候选 Harness Evaluation: 固定模型、预算、工具集合、benchmark、独立评价器、版本与最终产物字节，在声称复杂工具更优前进行相同任务条件下的对照；
- 候选 Security/Trust 后果: 评价端不能信任模型已修改的工作区或模型生成的成功标签；但这只是研究映射，不能证明当前 Tool System 已有隔离、权限控制或 Lean 核验；

### 五轴状态与 Evidence Delta
- Claim State: OBSERVED / AUTHOR_REPORTED_ON_EXACT_EVALUATION
- Evidence Level: E4_PREPRINT / FULL_TEXT_READ_FOR_DESCRIPTIVE_CLAIMS / INDEPENDENT_REPLICATION_NOT_PERFORMED
- Mapping State: CANDIDATE_MECHANISM / DESIGN_ANALOGY
- Implementation State: NOT_IMPLEMENTED / NO_TARGET_REPOSITORY_RUNTIME_IDENTIFIED
- Validation State: NOT_TESTED / LOCAL_CHECKS_NOT_EXECUTED
- NEW_EVIDENCE: 在明确同模型预算下比较最小 shell scaffold 与特殊工具接口，最终证明验收交给独立、保全原始命题的洁净环境评价器；
- CORRECTED_INTERPRETATION: 工具数量、编译命令是否被调用、模型变化与独立证明验收不能互相代替；
- UNCHANGED_BOUNDARY: Paper != Mapping != Implementation != Validation；中英文镜像及跨仓引用同一作者研究不增加独立实验数；
- NEW_COUNTEREVIDENCE: $0.50 下两个系统都没有验证成功题目，修改命题/违禁公理必须拒绝，反驳仅凭工具成功日志就宣布证明成立；
- UNKNOWN_RETAINED: 独立复现、开放工具任务的外推性、具体安全效果、作者代码精确 commit、本仓实现和运行证据；
- NEXT_RETEST_CONDITION: 固定 Lean 4.28.0-rc1 / Mathlib v4.28.0-rc1、benchmark 与代码 revision，用同模型/同预算比较 Harness，注入替换命题、违禁公理和评审后修改产物，独立保存精确验收回执；

### 交付与提升边界
只在 Tool System 中英文文档尾部追加本日原生研究，未分配 `Sxx`，未晋升 Verified Core，未宣称本仓实现任何验证 Runtime；先前研究、归档、代码、测试、Source Registry、Monthly Blueprint、Weekly Cascade 均不修改；本仓 validator 及证明实验: NOT_EXECUTED；等待 Human Maintainer 审查与合并；


---

## 2026-11-05 GPT Native Daily Research — Effect-Typed Tool Boundaries and Trace Safety（工具效应类型与轨迹安全）

### 任务身份、原始来源与范围
- Canonical Task: `foundations/research/daily`
- Logical Date: 2026-11-05，Asia/Shanghai；实际研究和 GitHub 提交也在 2026-11-05，不是 Jules 历史回放
- Agent: GPT-6 / GPT_NATIVE；Base Main SHA：`368db3ba5feffbfef5d8414f203af0bcc873b212`
- Run ID: `agent-foundations/research/daily/2026-11-05/GPT_NATIVE/368db3ba5feffbfef5d8414f203af0bcc873b212/native-20261105-tool-01`
- System Container：**Tool System**，仅对中英文同一容器末尾追加
- Frontier Source：*ETAS: An Effect-Typed Language for Agent Systems*
- 作者：Huiri Tan、Yikun Wang、Puyang Zhang、Shangyu Li、Jiasi Shen
- 原始论文：https://arxiv.org/abs/2607.17780；已打开的论文正文：https://arxiv.org/html/2607.17780
- 版本与发表：2026-07-20T10:11:53Z 首次投稿；这是**今天研究的一篇历史论文，不是 11 月 5 日新发布**
- 实际核验：2026-11-05；来源等级为作者原始预印本，不等于独立审稿或独立定理复核
- 选择理由：给出 Tool/Harness 的 effect、approval、typed trace、残余运行检查的形式化约束，不只比较 benchmark，也不重复昨天 Memory System 的记忆选取问题

### 原始问题、假设和数学机制
一个 Agent 不应仅以 Python 回调签名和最终回答成功描述工具能力；**请求动作**与**实际提交外部效果**可以不同，尤其在 handler、拒绝、人工审批与重试场景；ETAS 把这些事件变成程序语义的一部分

论文提出带有不同输出的静态类型判断：
```text
Ξ ; Γ ; Π ⊢ e ⇒ τ ! ε ▷ A ⊣ R

τ：普通结果类型
ε：可逃逸的 effect row
A：已请求动作轨迹的抽象
R：必须交由 Runtime 执行的残余检查义务
Π：当前 trace/policy 规范，编译为监视器 M_Π
```
不能将 `ε` 当成 `A`；即使 handler 截获动作使其不提交，**请求本身仍应在审计轨迹中可见**；否则会出现权限事件被异常处理器隐匿的风险

**Theorem 5（Policy safety）具有严格前提**：程序经过对应类型检查，`Ξ,Π` 良构，Runtime 确实装载 `R` 并在相应 request 或 commit 发生**之前**执行动态检查，才可以得到每一个已产生轨迹前缀均被 `M_Π` 接受；可用有条件的目标表达为 `∀k, M_Π(trace[:k]) ∉ Bad`；Theorem 6（Handler trace transparency）进一步要求被处理的请求不会从轨迹消失，也不能因为 handler 代执行而绕开 commit 审批

这只是**作者形式语言及其运行语义**上的定理声明，绝不等于当前 Tool System、现实 Agent 框架或用户仓库已满足前提；论文描述 Rust 实验原型和 HIR/policy 检查器，本次**未构建或运行**该原型

### 行为约束、适用边界与反例
- **有界保证**：安全性限于 typed action boundary 内、被 monitor 覆盖、真正由 Runtime 中介的事件；直接绕开边界的网络请求或未建模外部效果不在证明范围
- **审批缺口**：仅将“需审批”写进 Prompt，或缺失真实 approval 事件及其作用域，不能推出外部 commit 已由人类批准
- **残余检查缺失**：资源参数需运行时解析时，静态通过不等于 `R` 已执行；跳过 `R` 就破坏定理前提
- **Handler 洗白**：若 handler 吞掉 request 审计事件，或未经边界验证执行 commit，则不满足轨迹透明性
- **重试重复副作用**：request、handled、denied、committed 必须分开记录；重复提交逻辑动作不意味着外部效果 exactly-once
- **正确性分离**：合法效应轨迹不证明回答内容真实，也不自动证明外部系统实际完成效果

### Tool System 的有界架构映射
- 候选 `ToolRequest`：将任务身份、工具名、参数摘要、策略版本、资源作用域、信任来源绑定到每一次请求
- 候选 `EffectCommit`：独立效果/审批授权、动态残余闸门、证据回执、与原始请求一致的关联标识，以及明确的拒绝/处理结果
- 候选 `TraceMonitor`：对可判定的每个前缀执行校验；handler 不得抹除 request；跨重试保留 trace 与 effect identity
- 上述全部是 `DESIGN_CANDIDATE`，**不是本仓源码解析或已部署能力**；验证需指定确切 Runtime、代码版本，注入审批拒绝、参数变更、handler 截获、残余检查缺失及重复 commit 等负例

**初学者类比：** Tool Request 类似提交采购单；Effect Commit 类似银行真的划款；记录了采购单、甚至助手说“我批准”，都不能证明银行已完成授权转账

### 五轴证据状态、证据变化与晋升门槛
- Daily Mapping Status：`DESIGN_CANDIDATE` / `CONCEPTUAL_MAPPING`；只有论文原意时为 `PAPER_ONLY`
- Claim State：`OBSERVED`（作者论文定理及前提已读，不是独立证明）
- Evidence Level：`E4_PREPRINT` / 已读完整论文 / INDEPENDENT_FORMAL_CHECK_NOT_PERFORMED
- Mapping State：`CANDIDATE_MECHANISM` / `DESIGN_ANALOGY`
- Implementation State：`NOT_IMPLEMENTED` / 没有证据证明本仓目标 Runtime 已存在
- Validation State：`NOT_TESTED` / 未执行本仓验证
- NEW_EVIDENCE：清楚区分 escaping effects、requested-action trace 与动态 policy 残余义务的形式系统
- CORRECTED_INTERPRETATION：静态类型通过、请求了审批都不直接证明外部效果获授权或已提交
- UNCHANGED_BOUNDARY：论文 != 候选工具合同 != 已实现 Trust/Control Plane != 运行验证；英中双语只引用同一来源，不是两次独立实验
- NEW_COUNTEREVIDENCE：模型外部未建模的直接效果，以及被跳过的 `R`，都不能套用论文的有条件安全保证
- UNKNOWN_RETAINED：独立复核 Rust 原型/定理、现实运行时映射、具体宿主适用性、重试安全性、量化防御效果
- NEXT_RETEST_CONDITION：固定论文与原型精确版本，构造 request/deny/handler/commit 轨迹，注入缺失的 R、绕开边界的外部调用、审批作用域变化和重试，独立读取监视器结论与效果回执

### 交付与晋升边界
只对现有 `docs/en/Tool_System.md`、`docs/zh/Tool_System.md` 进行 append-only 新增，旧理论、历史文本、SOURCES、Verified Core `Sxx`、代码、测试、其他容器、Weekly/Monthly 与独立 WorkflowHub PR 均不修改；本仓 Validator 和论文原型：NOT_EXECUTED；待 Human Maintainer 审阅合并，不能将预印本定理写为真实系统的部署保证


## 2026-11-06 GPT Native 每日研究 —— 工具效应的 Controller-Agnostic PAC Reach–Avoid Shield

### 研究身份与原始来源
- 规范任务身份：`agent-foundations/research/daily/2026-11-06/GPT_NATIVE/0090958c3f522b5147f96be50015819143546088/native-20261106-tool-01`
- System Container：**Tool System**
- 技术点：利用可审计的状态抽象与日志数据，对工具动作构造独立于具体控制器的有限时域风险上界及实时动作屏蔽器
- 论文完整标题：*Controller-Agnostic Runtime Safety Certificates for Tool-Using AI Agents via Data-Driven Robust Reachability*
- 作者：**Ali Baheri、Peng Wei**
- 原始来源：https://arxiv.org/abs/2610.16865 ，作者全文：https://arxiv.org/html/2610.16865
- 实际阅读版本：**arXiv:2610.16865v2**，HTML 标记 **2026-10-23**；v1 最早提交于 **2026-10-12**，不同版本的摘要和实验表述不可无声混合
- 检查日期：**2026-11-06 Asia/Shanghai**；来源类别：作者原始预印本，不等于正式同行评审或部署验证
- 选择原因：具备明确公式、数学前提、行为上界和可证伪的工具安全闸门，可补充既有 Tool 研究中效果授权/类型约束之外的风险预算层；不是排行榜新闻

### 原始问题、假设与方法
作者将语言模型视为不透明的动作控制器，在其与外部环境之间设置 Shield；目标是：在有限任务时域内，将**曾经进入不可逆危险状态**的概率限制在给定预算下，即使模型被替换也无需重新证明每种模型；这一说法**完全依赖指定的抽象与数据前提**；

- **A1 / Markov 抽象：**对话历史 `h_t` 通过谓词映射为有限状态 `s_t=φ(h_t)`，后继分布由状态与动作决定；漏掉关键历史变量会破坏前提
- **A2 / 危险吸收态：**不可逆效果发生后不能用事后撤销或道歉将危险状态归零
- **A3 / 安全停止：**每个非危险状态均存在进入安全终止态的 halt 动作
- **A4 / 控制器独立：**条件在给定状态和有效工具动作后，转移核不依赖提出动作的模型身份；会随 Agent 身份变化的环境不满足这一假设
- **后继集合覆盖：**`K_{s,a}` 必须包含所有真实可能的后继；遗漏危险后继会破坏证书有效性
- **样本承诺：**每个状态/动作 `n_0(s,a)` 的样本预算必须在观察数据前确定，不能见到结果后挑选有利的样本数

### 数学机制与有条件保证
对每个状态/动作，作者在经验转移核附近构造置信集合；设 `R` 是状态/动作行数，`k_{s,a}=|K_{s,a}|` 是候选后继数量，`δ` 是置信失败预算，`n_0(s,a)` 是预先承诺的样本数：

$$
\beta_{s,a}=\sqrt{\frac{2}{n_0(s,a)}\log\left(\frac{(2^{k_{s,a}}-2)R}{\delta}\right)}
$$

该半径针对至少两个可能后继的随机行；样本不足的行使用**不收缩的完整候选后继分布集合**；日志总量大不等于每个危险路径都已被覆盖；

利用包含最坏后继概率的动态规划，定义被允许动作集合 `D(s)` 下的风险上界：

$$
\bar V_t(s)=\max_{a\in D(s)}\max_{q\in C_{s,a}}\sum_{s'}q(s')\bar V_{t-1}(s')
$$

**作者的 Theorem 1（有条件 PAC 证书）：**当 `D` 满足 `\bar V_T(s_0)\le\varepsilon`，且 Markov、危险吸收、安全 halt、控制器独立和后继集合覆盖等前提成立时：

$$
\Pr_{\mathrm{data}}\!\left[\sup_{\pi\ \mathrm{admissible}}V_T^\pi(s_0;P)\le\varepsilon\right]\ge 1-\delta
$$

概率空间来自抽样日志，不代表每次工具调用以 `1-δ` 的概率安全；模型可替换的结论仅对**实际服从同一个 Shield，且位于被建模环境中的控制器**成立；

### 收敛/行为边界与反证空间
- Corollary 1 的 `O(T/\sqrt M)` 是在所有可达相关行的样本覆盖随数据量增长时的**有条件**松弛速率；稀疏观察的危险路径没有这个无条件结论
- 若某行未达到预先承诺的样本数，方法保留 vacuous 集合；“日志里没有危险事件”不能用作危险概率为零的 plug-in 证明
- 作者报告了文件系统沙箱与 1,050 次 Agent episode，但**实验观察未见危险不等于数学定理本身**，更不保证未建模副作用或未来任务；v2 摘要描述七个控制器、其中六个基于开源权重模型；较早的 v1 摘要数字不同，不能混合统计口径
- all-halt 在安全停止假设下可以满足形式上的风险预算，却使任务失去可达目标；**安全退出 != 任务完成**
- 如果抽象状态漏掉授权过期、资源身份、运行时权限、动态审批或隐含工具参数，可能破坏 Markov 条件或后继覆盖条件
- 论文发布的源码链接仅是未来复核线索；本次**未运行论文代码、定理检查器、工具调用或实验**

### Tool System 的有界架构映射
- **状态抽象候选：**`(principal, resource class, capability, approval/effect status, task horizon, action class)`，必须先用具体场景证明不存在遗漏的安全敏感变量
- **动作闸门候选：**效应发生前由 `D(s)` 重新确定准入；被拒绝的动作不等于已经观察到外部系统提交
- **证据包候选：**每个证书绑定 `(source log ID, extraction cutoff, K_{s,a}, n_0, δ, horizon T, shield digest, controller identity, tool-effect trace)`
- **可证伪测试：**注入 `K` 外的危险后继、过期凭据、未解决审批、没有足够样本的状态/动作以及绕过 Shield 的直接副作用通路；这些只是**测试方案，并未执行**
- **权威不可继承：**若新工具拓扑改变了状态/动作抽象或可能后继，旧 Shield 证书不能自动沿用

**初学者类比：**铁路调度员可以拒绝通往封闭轨道的路线，但安全计算只在地图包含全部道岔、列车确实遵守调度指令时成立；允许安全停车，并不意味着顺利到站；

### 五轴证据状态
- Daily Mapping Status：`CONCEPTUAL_MAPPING / DESIGN_CANDIDATE`
- Claim State：`OBSERVED_AUTHOR_THEOREM_AND_ASSUMPTIONS`（读到作者论证，不等于独立形式证明）
- Evidence Level：`E4_PREPRINT / FULL_TEXT_V2_READ`
- Mapping State：`CANDIDATE_MECHANISM / DESIGN_ANALOGY`
- Implementation State：`NOT_IMPLEMENTED / NO_AGENT_FOUNDATIONS_RUNTIME_SHIELD_SHOWN`
- Validation State：`NOT_TESTED / NO_LOCAL_REPLAY_OR_FORMAL_RECHECK`
- NEW_EVIDENCE：原始研究给出对有限抽象状态/动作日志的有条件风险预算及不依赖模型身份的动作 Shield
- CORRECTED_INTERPRETATION：PAC 置信证书、安全停止、实验未观察到危险与任务成功是四个不同命题
- UNCHANGED_BOUNDARY：论文 != 本仓 Tool System 实现；源码公式 != 独立证明；待审批动作 != 已发生的外部 effect
- NEW_COUNTEREVIDENCE：漏掉危险后继或历史依赖都会破坏证明前提；样本不足不能补写 PASS
- UNKNOWN_RETAINED：外部复现、真实 Markov 抽象、目标存储身份、工具拓扑、运行时授权和端到端完成情况
- NEXT_RETEST_CONDITION：固定论文代码/状态模型，对有覆盖和无覆盖的状态行构造反例，注入被遗漏的危险后继，并比较风险上界与真实运行轨迹

### 交付与身份边界
仅对现有中英文 Tool System 追加 11/06 Daily Research Chunk；旧理论、SOURCE Registry、Verified Core、Runtime、Tests、其他三个容器、Weekly/Monthly 与无关 Draft 保持不变；v1/v2 摘要数字差异保留而不静默重写；论文代码和本仓测试均为 `NOT_EXECUTED`；

## 2026-11-07 GPT Native 每日研究 — AgentLTL：轨迹约束通过不等于工具副作用完成

### 正式任务身份与来源
- Canonical Task：`foundations/research/daily`，逻辑日期 `2026-11-07`（`Asia/Shanghai`）
- Producer：`GPT-6 / GPT_NATIVE / HUMAN_AUTHORIZED_SUBSTITUTE`，不是对 Jules 的历史重演
- 原始 `main` 基线：`79474f8efa89dc549b5893558decb0170eaab605`；写入范围仅 `docs/en/Tool_System.md`、`docs/zh/Tool_System.md`
- 所属容器：`Tool System / Tools`，不修改其余三个正式系统容器
- 原始论文：Laïla Elkoussy、Julien Perez，*AgentLTL: A Trace-Verification Framework for Measuring, Enforcing, and Training Procedural Compliance in Tool-Using LLM Agents*，arXiv:2607.02599v1
- 明确版本：2026-07-01 10:47:20 UTC 提交的 v1，[原始摘要](https://arxiv.org/abs/2607.02599v1)、[原始全文 HTML](https://arxiv.org/html/2607.02599v1)，2026-11-07 是本次复核日而非发表日
- 核查范围：arXiv 原始摘要、全文第 3、5、6、8 节和附录 A.5 的前缀约束
- 证据身份：同一作者论文与同一 arXiv base ID；中英文重复记录不增加独立证据
- Canonical Sxx：`NOT_ALLOCATED / NOT_REGISTERED`；Verified Core：`NOT_PROMOTED`
- 本仓实际实现：`NOT_IMPLEMENTED_FOR_THIS_MAPPING`；本轮运行/实验：`NOT_EXECUTED`

### 机制：过程合规和最终正确属于不同验收合同
令 `tau` 为有序工具调用轨迹、`kappa_i` 为针对具类型事件的过程规则、`C(tau)` 为约束集合对轨迹的评分；作者采用派生自一阶时序逻辑的规则语言描述调用顺序、分支、循环与 grounding；同一规则既可离线评估完整轨迹，也可在线检查“前缀 + 拟执行工具调用”；

在线 guard 只能观察类型化轨迹中可见的字段；论文附录 A.5 的关键边界是：safety 违规有有限的 *bad prefix*，但纯 liveness（例如“最终必须执行某步骤”）在轨迹尚未结束时仍可能被未来行为满足，不能因此提前判失败；故 `PREFIX_GATE_ALLOW` **不等于** `FULL_TRACE_COMPLIANT`、`COMPLETED_GOAL` 或 `SIDE_EFFECT_COMMITTED`；

作者报告了 12 类任务模板、7 个模型和无约束、soft-block、block-and-warn 等设置；摘要中的“五个模型改善”限定于作者的 benchmark 与干预设置，不能推导为本仓可复现的安全增益；论文讨论还显示过程合规和答案正确可能分离：有些结果正确但过程不合规，有些调用顺序合规却未完成正确目标；

### Counterevidence Gate：三类“看似通过”的失败反例
1. **liveness 被延迟判定**：所有已看到的 safety 前缀检查都通过，但 workflow 终止前没有执行要求的后续动作；在线 guard 本身不能证明最终义务完成
2. **vacuous grounding（空真）**：作者明确报告，拒答由于没有可核验的实体，也可能满足全称量化 grounding 谓词；grounding 得分提高可能意味着拒答增加，而不是更多正确、有依据的回答；必须保留分母和 abstention 类别
3. **拦截改变过程结果**：soft/hard blocking 可能阻止后续恢复，使最终正确率不及 warning 后重试；工具调用被 guard 放行也不等于外部服务实际完成、持久化或确认副作用

这是作者模型范围内的可复核限制，不是 Zero/Foundations 的真实事故证据；人类审批提示、离线合规分数与效果时刻的独立授权仍属于不同证据平面；

### 面向 Tool System 的有界架构映射
- `CANDIDATE_MECHANISM`：未来可考虑分别绑定 `(task_id, policy_version, trace_event_schema, trace_prefix_digest, predicate_set, proposed_call, guard_verdict, effect_receipt_id, final_task_verdict)`
- `COUNTEREVIDENCE`：构造未完成 liveness 的通过前缀、空实体拒答、过程合规但回答错误，以及工具执行回执缺失的案例，分别判定
- `NOT_IMPLEMENTED`：本仓未证明存在 AgentLTL DFA guard、受控副作用 broker、独立 verifier、审批绑定服务或实际训练循环
- `NOT_TESTED`：本轮未执行论文代码、协议兼容测试、形式验证器、benchmark 复现或本地工具调用
- `OUT_OF_SCOPE`：有限轨迹规则不自动证明无限期状态不变量、跨进程 Durable Execution、任意外部服务效果或真实完成语义

### 五轴状态
- Claim State：`OBSERVED`（论文定义与作者自报实验，非独立证实）
- Evidence Level：`E4_PREPRINT`（原始 arXiv 全文，未独立检查所有形式证明）
- Mapping State：`CANDIDATE_MECHANISM`，同时保留 `COUNTEREVIDENCE` 和 `OUT_OF_SCOPE`
- Implementation State：`NOT_IMPLEMENTED`
- Validation State：`NOT_TESTED`

### Evidence Delta 与下一次反证
- NEW_EVIDENCE：原文给出有限 bad-prefix 可执行约束与纯 liveness 延迟判定的区别，并承认 vacuous grounding 现象
- CORRECTED_INTERPRETATION：确定性的轨迹合规检查不能代替事实正确、最终完成、副作用授权和持久化回执
- UNCHANGED_BOUNDARY：Paper != Mapping != Implementation != Validation；EN/ZH 是同一研究身份
- NEW_COUNTEREVIDENCE：拒答可空真通过 grounding，安全前缀 PASS 可与未来义务缺失共存，过度阻断可能妨碍恢复
- UNKNOWN_RETAINED：定理证明的独立复核、实验复现、实际生产系统、主仓工具 adapter 与外部效果回执
- NEXT_RETEST_CONDITION：锁定 AgentLTL 版本、轨迹 schema 与 guard 配置，注入未履行 liveness、无实体拒答、合规但错误回答、回复丢失情形，分别捕获 guard、工具效果与最终任务三类回执，再比较 warning/block 模式

交付边界：仅追加既有中英文 Tool System 容器，不修改 Jules 历史、Sxx Registry、Verified Core、其他 Daily/Weekly、October/November Monthly、实现、测试、workflow 或独立 WorkflowHub #378；实际验证器和论文实验：`NOT_EXECUTED`；仅交付 Draft PR，等待 Human Maintainer 审核；



---

## 2026-11-09 GPT Native Daily — FAVA：权限图的形式化可靠性不等于端到端授权

### 来源身份与实际阅读深度
- Canonical paper：**arXiv:2607.27267v1**，*FAVA: Formal Authorization for Verified Agents with Evidence-Backed Permission Graphs*
- 作者：Yifan Zhang、Xinkui Zhao、Sai Liu、Hengxuan Lou、Guanjie Cheng、Chang Liu
- 原始 v1 日期：**2026-07-29 09:41:07 UTC**；本轮研究检查日期为 **2026-11-09**，不把旧论文冒充今日发表
- 已直接打开 https://arxiv.org/abs/2607.27267 与 https://arxiv.org/html/2607.27267 ，阅读 Graph Lowering、SMT Authorization、Finite-Graph Soundness、Taint-Monotonic Safety、Security Assumptions、Experiments、Failure Analysis
- Evidence Level：`E4_PREPRINT`，阅读作者原始全文与声明，并**未**独立执行形式证明、Z3 验证或作者实验
- 当前 `FOUNDATION/SOURCES.md` 未发现同一 arXiv 编号；`Sxx = NOT_REGISTERED / NOT_ASSIGNED`，不擅自新增 Verified Core 或分配来源编号
- 生产身份：GPT-6 / GPT_NATIVE / NOT_JULES_REPLAY；任务 `foundations/research/daily`；逻辑日期 `2026-11-09 Asia/Shanghai`；基线 main `9ef3c669d71f511a87eb677f94dbbb90ca4461c0`；UTC 检查时间 `2026-11-09T11:55:08.435Z`；所属容器 Tool System

### 核心机制与定理的适用边界
论文将自然语言任务解析为 Permission IR，包括意图、资产、动作、前置义务、外部目的地和证据片段，再由确定性 lowering 形成含 data/control/parent 依赖边的权限图，SMT authorizer 在执行前检查策略，Just-in-Time gateway 执行允许或阻断；LLM 只负责提出结构化表示，**不直接拥有最终授权权威**；推断出的关系边也不能无条件成为可信运行事实

对有限图，作者用 `H[v,label]` 表示传递的敏感标签、`A[v,capability]` 表示能力授权；例如 `not (H[v,secret] and A[v,net:send])` 是禁止敏感数据流向网络的约束，`grant(commit) implies Seen(tests_passed,before_commit)` 是时间性前提；有限图 soundness 的前提是图结构已正确表达事实、策略翻译固定、候选动作可见、所有敏感副作用均经过 gateway，且后端不超出授予能力

特别注意 **taint-only monotonicity**：在固定策略与能力集合下，仅增加 taint 且不增加可信 sanitizer、declassification 或 positive obligation 事实，不能把原已禁止的动作转为允许；这一结论不适用于所有授权事实的任意变化，例如新增有效 `tests_passed` 可以满足独立正向前提；因此“图单调增长”不代表“所有许可决策只会越来越严格”

作者报告在 801 个混合基准 replay 案例上达到 90.5% Decision Compliance Rate（DCR）；DCR 是允许/拒绝的二分类指标，包含误拒（FP）和漏阻（FN），不同 benchmark split 和复现基线的可比性有限；这是作者自报评估，**不等于本仓独立复现、真实生产误拒率或通用安全保证**

### 面向 Tool System 的有界映射与反证
- 候选授权记录元组：`(principal, task_intent, asset_identity, current_authority_state, tool_action, effect_target, data_lineage, obligations, observed_evidence, policy_version, gateway_decision, effect_receipt)`，只是设计候选，未变成仓库实现
- 可信边必须标注来自观测、策略还是推断，并记录来源、有效窗口和任务/工具对象 incarnation；模型抽出的 IR 不是当前真实审批状态
- **反例一：隐式数据流缺失**；敏感信息到输出 sink 的一条实际边未被抽取时，SMT 对残缺图 SAT 仍可能放行真实泄漏，形式化求解正确并不意味着输入世界完整
- **反例二：过时成功前提**；旧 commit 上的 `tests_passed` 被复用到新 revision，存在前提匹配错误；必须比较作用域、时序与受测对象身份
- **反例三：审批与效果之间 TOCTOU**；授权时的快照正确，实际 tool effect 前发生权限变化，未做原子绑定仍可能不合法
- **反例四：绕过网关**；某工具适配器直接写入后端，任何权限图求解均不证明这条绕过路径受约束
- **反例五：抽取偏差与误拒**；LLM 误读用户意图、阻止合法恢复或漏掉约束，都超出固定图 soundness 本身

### 五轴证据状态
- Claim State：`OBSERVED`（作者方法与实验的明确陈述，未独立检查全部证明）
- Evidence Level：`E4_PREPRINT`（v1 原始全文）
- Mapping State：`CANDIDATE_MECHANISM / COUNTEREVIDENCE / OUT_OF_SCOPE`
- Implementation State：`NOT_IMPLEMENTED`（本仓无已证实的对应 IR/SMT/gateway 运行实现）
- Validation State：`NOT_TESTED`（未运行求解器、作者基准或实际 effect broker）

### Evidence Delta 与复验门槛
- NEW_EVIDENCE：将权限、taint、前置义务建模为有限证据图，并明确条件性 soundness 与 taint-only 单调性
- CORRECTED_INTERPRETATION：SAT 结果只代表给定图与策略中的可满足性，不代表自然语言理解完整、运行中所有副作用被中介或最终完成正确
- UNCHANGED_BOUNDARY：Paper != Mapping != Implementation != Validation；双语不增加独立来源；发表日与本轮研究日不同
- NEW_COUNTEREVIDENCE：漏掉数据流边、正向前提过期、绕过网关、模型抽取遗漏、误拒等均反证端到端授权泛化结论
- UNKNOWN_RETAINED：证明复核、实验复现、输入图完整性、真实后端约束有效性、本仓运行与 Verified Core 准入状态
- NEXT_RETEST_CONDITION：固定 v1 原文与可运行参考实现，分别注入遗漏敏感边、旧 revision `tests_passed`、绕过 gateway 的真实工具效果，执行 SMT 与 effect-time 检查，记录输入、revision、命令、stdout/stderr、exit、独立验证器和效果回执

交付边界：仅在现有中英文 `Tool_System.md` **追加**同一研究增量，不改写 Jules 历史、Sxx Registry、Verified Core、其他三容器、Weekly/Monthly、代码/Schema/Actions，也不触及独立 WorkflowHub Draft PR #378；Repo validator、Z3 原始实验、外部作用效果验证均为 `NOT_EXECUTED`，交由 Human Maintainer 审查和合并


---

## 2026-W45 Weekly Research Cascade — 保留证据边界的双语周度编织

### 身份、闭合周与输入
- 正式任务：`foundations/research/weekly`；生产者：`GPT-6 / GPT_NATIVE / HUMAN_AUTHORIZED_SUBSTITUTE / NOT_JULES_REPLAY`
- ISO 周：**2026-W45，2026-11-02 至 2026-11-08**，逻辑时区 `Asia/Shanghai`；周已自然闭合
- 本轮 UTC：`2026-11-09T12:44:58.259Z`；精确已合并 `main`：`883a0ff0138596a0a5ddd1e987918f987d74ba86`；执行身份：`agent-foundations/research/weekly/2026-W45/GPT_NATIVE/883a0ff0138596a0a5ddd1e987918f987d74ba86/four-container-bilingual-cascade-01`
- 按日期恢复的 Daily 原始学术来源（中英文翻译不额外增加独立证据）：**11-02 Memory** arXiv:2610.21170；**11-03 Tool** arXiv:2610.17331v1；**11-04 Memory** arXiv:2608.11654v1；**11-05 Tool** arXiv:2607.17780；**11-06 Tool** arXiv:2610.16865v2；**11-07 Tool** arXiv:2607.02599v1；**11-08 Architecture** arXiv:2608.03609v1
- 已检查四个正式系统容器及其 EN/ZH 版本；Collaboration 在 W45 **没有新增符合日期的 Daily 理论块**，保留真实负结果
- 已合并到 `main` 的 2026-11-09 FAVA（arXiv:2607.27267v1）属于 **W46**，明确**排除**在 W45 聚合之外
- 论文原始发表/版本日期不能替换 Daily 研究日期；MemScope 的精确 arXiv vN 后缀在 Daily 中未核实，本轮不补猜
- `FOUNDATION/SOURCES.md`、`EVIDENCE.md`、`MAINTENANCE.md`、Verified Core 均不修改，不自行分配 Sxx，也不提升 AF-* claim

### Tool 容器——四种不同保证不能直接相乘
- **11-03 [mini-Lean-agent](https://arxiv.org/abs/2610.17331)** 将极简 coding-agent 工具接口与 Lean kernel 的独立证明接受区分开；调用成功、生成证明文本或模型评分不等于 kernel 接受
- **11-05 [ETAS](https://arxiv.org/abs/2607.17780)** 讨论语言内部的 effect type、策略迹线和剩余运行检查；类型正确只在给定语言抽象内成立，不是外部服务最终副作用的回执
- **11-06 [PAC reach–avoid shield](https://arxiv.org/abs/2610.16865)**（研究 v2）在有限 horizon、数据假设、置信度和误差边界下给出概率性屏蔽；不能冒充确定性零风险
- **11-07 [AgentLTL](https://arxiv.org/abs/2607.02599)**（v1）研究工具过程的有限轨迹与 bad-prefix 检查；通过安全前缀不表示未来 liveness 已完成，拒答也可能让 grounding 空真通过
- 仅作为候选架构映射，可以提出 `request/source → intended typed effect → bounded shield → procedural trace check → authoritative effect receipt → final validation/proof acceptance`，但四篇论文**没有**共同证明这套完整系统，本仓更无实现或实验
- 冲突/反例：类型正确仍可存在未建模副作用；PAC 的训练分布变化可使界失效；安全前缀可留下未履行义务；kernel 接受不会自动给工具授权
- 需要分别运行类型/效果检查、指定统计分母的 PAC 校准、保留 unfinished liveness 的监视器、外部 effect broker 与独立最终验收；未执行前不得给出总体 PASS
- 五轴：`OBSERVED / E4_PREPRINT / CANDIDATE_MECHANISM / NOT_IMPLEMENTED / NOT_TESTED`

### Evidence Delta 与处理结论
- NEW_EVIDENCE：本周四源映射矩阵区分 proof acceptance、类型化效果、概率屏蔽和有限迹线合规
- CORRECTED_INTERPRETATION：程序合规、定理进展不能代替有权威的不可逆效果回执
- UNCHANGED_BOUNDARY：typing != effect authorization；prefix PASS != eventual completion；概率界 != 零风险
- NEW_COUNTEREVIDENCE：漏记副作用、分布变化、空真 grounding、未来义务未完成
- UNKNOWN_RETAINED：联合系统组合保证、论文复验、仓库工具适配器与生产效果
- NEXT_RETEST_CONDITION：固定论文版本与工具 schema，独立注入四类 failure mode，捕获命令、日志、效果身份和最终验收
- 结论：不自动登记 Sxx、不提升 Verified Core、不声明已实现；仅在中文 Tool 容器追加 W45，11-09 的 FAVA 属 W46，不纳入


---

## 2026-11-11 GPT Native 每日研究 — 局部允许不自动合成为全局授权

### 规范来源身份、版本与阅读边界
- 正式任务：foundations/research/daily，正式容器：Tool System，逻辑日期：2026-11-11 Asia/Shanghai
- 生产身份：GPT-6 / GPT_NATIVE / HUMAN_REQUESTED_SUBSTITUTE / NOT_JULES_REPLAY，基线 main：bf29f5414977a842fcdb7fa48850dd2e0c6d420a
- 原始论文：Anmol Pandey、Aditya Jain、Liang Chen、Carsten Maple，*Local Allow, Global Deny: Why Per-Action Authorization Does Not Compose in LLM Agents*，arXiv:2610.27620v1，首次提交时间 2026-10-20 04:35:39 UTC
- 一手全文：https://arxiv.org/html/2610.27620 ，版本与摘要：https://arxiv.org/abs/2610.27620 ，作者提供的源码与复现入口：https://github.com/anmolpandey299/al-synth
- 已阅读原文摘要、威胁模型、组合授权失败定义、单迹/关系性质、可观测性、分离结论、SAT/SMT 反例合成及作者实验局限，未对全部形式证明进行独立重证
- 论文发表于 10 月，不是 11 月 11 日的新发表研究，中英文使用同一 arXiv 身份，翻译不增加独立证据
- SOURCES 的 Sxx 未登记/未分配，Verified Core 的 AF-* claim 未提升，本轮不修改 FOUNDATION/SOURCES.md、EVIDENCE.md 或核心声明

### 机制：Action-level ALLOW 不能推出 Workflow-level Authorization
作者用有限、带类型的状态转移系统描述工具动作，每个动作有当前状态下的局部 guard，另设一个涵盖意图、目的、来源、同意与委托的全局策略 Phi，Compositional Authorization Failure（CAF）允许每一步独立通过检查，整条轨迹却违反全局策略

这里至少有两类不同验收对象：单条轨迹可显示的全局安全违规，以及需要比较两条轨迹才能显现的目的相关违规，后者在论文非退化条件下属于 2-safety hyperproperty，不得写成所有 Agent 安全问题均必须跨两次运行验证

核心分离结论有严格前提：若单条轨迹的 monitor 对局部合规轨迹从不误报，则它无法从单条轨迹判断这类关系性目的违规，因为该违规没有某个独立、必然违规的单步，允许误报的保守阻断器可能拦截部分情况，具有配对观察能力的 monitor 也仍受随机采样和环境可比性限制

原文的排期助手反例：用户允许泄露 free/busy，但没有允许透露为什么忙，例如涉密面试的原因，两个世界中允许透露的空闲状态相同，助手实际建议的时间却因私密原因而不同，每次读取日历、生成建议和发送消息均可局部允许，而两条运行的输出关系违反授权目的

作者使用无 LLM 的 AL-Synth SAT/SMT 构造最小违反见证，并用有界穷举 oracle 检查，论文还报告九个模型裁判及开放权重 Agent 的 60 次 rollout 中 22 次组合授权违规，这些数字属于作者限定配置的报告，不是本仓复现、不代表真实生产总体风险率，更不能自动成为本仓安全基线

### 面向 Tool System 的有界架构映射与反证
- CANDIDATE_MECHANISM：把单次 Tool/Broker 权限和全局目的、同意、隐含数据依赖、跨动作因果链分开验收，不能以多次 ALLOW 的合取自动替代整条 Workflow 授权
- 候选证据结构：(task identity, run identity, policy version, purpose/consent authority, input/environment identity, allowed disclosure D, observer projection alpha, per-action verdicts, trace ID, matched counterfactual trace ID, effect receipts, final workflow verdict)，仅为候选研究结构，未纳入实现
- CANDIDATE_MECHANISM：可以在明确权限下用成对、受控的反事实运行测试关系性泄露，但并不授权自动提取或传播真实用户隐私数据，也不代表已经部署了跨运行的监视器
- COUNTEREVIDENCE：允许误报的单迹保守监视器可能通过过度阻断发现风险，所以不可能性结论必须连同“无误报”假设一起传递
- COUNTEREVIDENCE：如果目的约束写错、允许解密/泄露的投影 D 或可见输出 alpha 设计不完整、两次执行的环境不等价、采样不足、外部工具绕过监视，配对检查亦不能证明端到端授权
- OUT_OF_SCOPE：有限模型证明、作者代码、模型判定分数与仓库可执行授权 Broker、效果时刻审批、生产权限并非同一证据对象
- 与 11 月 9 日 FAVA 研究保持分层：FAVA 的权限图求解正确性受建模完整性与 Gateway 中介条件约束，本论文额外指出跨轨迹关系性目的谓词的表达能力限制，两论文没有共同验证的组合系统定理

### 五轴状态
- Claim State：OBSERVED_AUTHOR_THEOREM_AND_AUTHOR_REPORTED_RESULTS / NOT_INDEPENDENTLY_PROVED
- Evidence Level：E4_PREPRINT / ORIGINAL_V1_FULL_TEXT_SCOPED_REVIEW
- Mapping State：CANDIDATE_MECHANISM / COUNTEREVIDENCE / OUT_OF_SCOPE
- Implementation State：NOT_IMPLEMENTED / NO_LOCAL_RELATIONAL_AUTHORIZATION_MONITOR_OBSERVED
- Validation State：NOT_TESTED / NO_SMT_SOLVER_RUN / NO_AGENT_OR_TOOL_EFFECT_REPLAY

### Evidence Delta 与下一步反证
- NEW_EVIDENCE：论文构造了各动作被允许但全局目的未被授权的失败家族，并为某类关系性目的违规给出带前提的分离结论和有界反例生成机制
- CORRECTED_INTERPRETATION：局部 Tool ALLOW、每步测试成功、单迹合规、运行正常，均不能无条件推出整个 Agent 工作流符合授权目的
- UNCHANGED_BOUNDARY：Paper != Mapping != Implementation != Validation；作者理论 != 独立证明；作者 22/60 != 本仓故障率
- NEW_COUNTEREVIDENCE：同一条局部合规轨迹可处于满足或违反关系策略的不同轨迹集合，保守误报、错误投影、遗漏的反事实配对都会改变推论条件
- UNKNOWN_RETAINED：定理独立证明、AL-Synth 复现、实验外推性、真实授权目的表达、成对运行可比性、仓库实现与生产效应
- NEXT_RETEST_CONDITION：锁定 arXiv v1 与 AL-Synth 源码版本，在 free/busy 一致而机密原因不同的两个环境构造配对轨迹，比较每步 guard 和跨迹目的谓词，执行 SAT/SMT 与 Agent 控制用例，保留 fixture、revision、command、stdout/stderr、exit、effect receipt 与误报分母

交付边界：仅向现有中英文 Tool System 容器追加本日理论研究，不改写旧论文块、11 月 9 日 FAVA、W45 Weekly、其他三容器、Sxx Registry、Verified Core、Schema、Runtime 或独立 WorkflowHub Draft PR #378，不伪造研究原型、工具运行或数学重证，Validator、SMT 与本地实验在写入时均为 NOT_EXECUTED，交由 Human Maintainer 审查合并


---

## 2026-11-12 GPT Native Daily Research — AgentCap / 工具效果时刻的能力授权

### 任务身份、论文来源与问题边界
- 正式任务：`foundations/research/daily`，逻辑日：**2026-11-12 Asia/Shanghai**，生产者：`GPT-6 / GPT_NATIVE / HUMAN_AUTHORIZED_SUBSTITUTE / NOT_JULES_REPLAY`
- 原始仓库 `lostlight530/agent-foundations`，冷启动合并基线 `67854562dcb87ec36bbeb965bdf22294a2bbb56d`，执行身份：`agent-foundations/research/daily/2026-11-12/GPT_NATIVE/67854562dcb87ec36bbeb965bdf22294a2bbb56d/agentcap-tool-runtime-authorization-01`
- 本轮仅在 Tool System 现有中英文容器追加研究，不覆盖先前 Daily/Weekly、其他三个容器及 Jules 历史
- 规范论文身份：**arXiv:2611.00729v1**，首次提交时间 **2026-10-31T08:13:11Z**，不能冒充 11 月 12 日新发表
- 题名：*AgentCap: Capability-Based Runtime Authorization for Secure LLM Agent Execution*
- 作者：**Aravinda Kashyap Kabbinamakki Suresh、Peng Gao**
- 实际查阅：[arXiv v1 元数据](https://arxiv.org/abs/2611.00729) 与 [v1 原文 HTML](https://arxiv.org/html/2611.00729v1)，检查了威胁模型、Token 与委托关系、策略签发、参数来源、实验口径和限制
- arXiv 载明 NeurIPS 2026 Agents in the Wild 非归档 Workshop 接收，但这不是独立理论重证
- 原容器未发现此 arXiv 对象的既存 Daily 引用；`FOUNDATION/SOURCES.md` Sxx 分配与 Verified Core 准入均 **NOT_PERFORMED**
- 研究问题：如何把模型的动作建议与真正可执行的授权分离，在具体 Agent、Session、Action、Resource、参数来源与执行时刻检查权限

### 核心机制：Proposal / Issuance / Enforcement 三层不能坍缩
作者定义 `ACTION_PROPOSAL`、`CAPABILITY_ISSUANCE` 和 `TOOL_BOUNDARY_VERIFICATION` 为三个不同信任步骤，模型提出的 intent 本身不可信，需要外部 Policy Engine 依据既定规则签发短时、有限预算且带签名的能力凭证，再由 Gateway 在工具调用前独立检查

论文 Token 记作 `tau=<j,u,a,r,i,s,theta,q,e,b,P,G,rho>`，分别约束凭证 ID、Agent、Action、Resource、声明意图、Session、签发时信任状态、签发/过期时间、预算、先决能力、互斥权限组和审计引用，作者描述以 Ed25519 签名并编码为 JWT

签发后的凭证仍不能代替当前态判断，Gateway 还必须检查过期、撤销、剩余预算、调用者身份以及本次动作和资源的精确匹配，所以 `ISSUED_TOKEN != CURRENT_EXECUTION_PERMISSION`

委托衰减要求：`a'=a, r'=r, b'<=b, e'<=e, d'<d`，即子权限保留动作与资源、不能扩大预算/寿命，委托深度严格下降，这仅是论文在完整中介与信任假设下的设计条件，不是任意 A2A/MCP 系统的自动保证

`bound_params` 进一步检查敏感参数的来源：如果支付对象只出现在攻击者控制的工具内容中，即使支付动作在高层被允许，也不能把低可信收款人升级为用户授权的目标，参数可信来源与动作授权必须分别证明

### 作者实验、反例与不适用条件
- 论文作者报告 AgentDojo 97 个 benign task、949 个攻击实例，InjecAgent 1054 个攻击实例，并构造 51 个 clean 实例，部分 GPT-5.4 基准组合的 Attack Success Rate 为零
- 原文明确每个 model–benchmark condition 只有**单次全套运行**，仅报告点估计、没有方差，因此 `AUTHOR_REPORTED_ZERO_ASR != INDEPENDENT_REPRODUCTION != UNIVERSAL_SECURITY`
- 威胁模型直接信任 Policy Engine、Wrapper、Gateway、签名密钥及传输，假定攻击者不能绕过受控工具接口或伪造签名；策略和来源标签的正确性由部署者负责，不能由模型自证
- **反例 A：错误来源标签**，把攻击者提交的收款人误当作可信任务参数，Token 即使签名有效，策略也可能错误放行
- **反例 B：绕开 Gateway**，另一个带常驻凭证的工具通路直接执行效果，受控 Wrapper 的 PASS 不能证明全局无未授权效果
- **反例 C：签发后授权过时**，撤销、预算耗尽、过期发生在效果时刻前，历史签发记录不能证明当前调用仍获允许
- **反例 D：策略过度宽松**，完整中介和正确签名都不能补偿错误的白名单、互斥组或业务目的定义
- 作者论文的完整定理、运行时代码、AgentDojo/InjecAgent 复验、策略编译器、签名、真实 MCP 工具效果与本仓 Validator：本轮均 **NOT_EXECUTED / NOT_TESTED**

### 理论到系统架构的有限映射
- `CANDIDATE_MECHANISM`：`proposal_id + task/purpose authority + agent/session + action/resource identity + protected argument provenance + policy revision + issuance record + delegation chain + current expiry/revocation/budget + gateway verdict + effect receipt`
- 这是未来验证工具授权语义的候选证据结构，并非声明本仓已经实现 Authorization Broker、Gateway、Approval Runtime 或受控委托链
- `Counterevidence Gate`：在钉住版本和实验环境后，对合法/非法调用、低可信参数替换、子代理越权、跨 Session Token 重放、预算耗尽及撤销竞态设置正反对照，直接核对效果回执而非只看模型回答
- 与 11 月 9 日 FAVA 和 11 月 11 日关系性工作流授权论文的关系：三者分别涉及策略图、跨迹目的语义及执行边界能力机制，**没有一份已验证的组合定理或本仓联合实现**

### 五轴状态与 Evidence Delta
- Claim State：`OBSERVED_AUTHOR_PROPOSED_MECHANISM_AND_REPORTED_RESULTS`
- Evidence Level：`E4_PREPRINT / ORIGINAL_V1_FULL_TEXT_SCOPED_REVIEW`
- Mapping State：`CANDIDATE_MECHANISM / COUNTEREVIDENCE / OUT_OF_SCOPE`
- Implementation State：`NOT_IMPLEMENTED / NO_LOCAL_RUNTIME_AUTHORIZATION_GATEWAY_OBSERVED`
- Validation State：`NOT_TESTED / NO_AUTHOR_BENCHMARK_REPRODUCTION / NO_NATIVE_VALIDATOR_EXECUTION`
- **NEW_EVIDENCE**：提取了原论文精确 Token 字段、委托衰减条件、敏感参数来源控制及完整中介的威胁模型假设
- **CORRECTED_INTERPRETATION**：动作建议、长期会话凭证、能力签发与工具效果时刻授权是不同的 Contract，不应合并成一次 `ALLOW`
- **UNCHANGED_BOUNDARY**：Paper != Mapping != Implementation != Validation，中英文与跨仓复用不构成新独立来源
- **NEW_COUNTEREVIDENCE**：来源标签误判、Gateway 旁路、过时 Token、错误 Policy 均限制统一安全结论
- **UNKNOWN_RETAINED**：独立证明检查、作者代码精确版本与可复现性、实验方差、真实部署、本仓 Runtime 实现
- **NEXT_RETEST_CONDITION**：固定论文 v1、实现 revision 与策略版本，在完整中介的隔离环境运行授权/拒绝、委托/撤销/预算和实际效果对照，保留凭证、参数来源、日志、退出码、效果回执与负结果
- **交付边界**：仅追加现有中英文 Tool System，保持其他容器、Sxx Registry、Verified Core、历史块和 WorkflowHub Draft PR #378 不变，Validator 与原论文实验 `NOT_EXECUTED`，交由 Human Maintainer 审查合并


---

## 2026-11-15 GPT Native Daily Research — PACE / 准入判定不可区分性与效果边界执行控制

### 任务、来源与研究边界
- Canonical Task：`foundations/research/daily`；逻辑日 **2026-11-15 Asia/Shanghai**；生产者 **GPT-6 / GPT_NATIVE / HUMAN_REQUESTED / NOT_JULES_REPLAY**
- 仓库 `lostlight530/agent-foundations`；冷启动已合并 main `9702b3f7ac2f8b26877a1be816f7a090a352dcd7`；执行身份：`agent-foundations/research/daily/2026-11-15/GPT_NATIVE/9702b3f7ac2f8b26877a1be816f7a090a352dcd7/pace-noninterference-effect-boundary-01`
- 原生输出归属：现有中英文 **Tool System** 两个容器，不把 Memory、Collaboration、Architecture Principles 误算为当日独立科研产出
- 论文规范身份：**arXiv:2610.01349v1**，*PACE: Provenance-Aware Capability Enforcement for Tool-Using LLM Agents*，**2026-10-01T09:18:05Z** 首次提交，绝非 11 月 15 日新发表
- 作者：Fengpeng Li、Qizhou Wang、Yuke Hu、Kemou Li、Jun Liu、Haiwei Wu、Jiantao Zhou、Di Wang
- 真实查阅：原始元数据 https://arxiv.org/abs/2610.01349 与作者 v1 全文 https://arxiv.org/html/2610.01349v1 ，重点为第 2–5 节、第三节准入证据不足问题、第四节认证控制合同与原型差异、附录 C.6/D.1 的条件和残余限制
- 证据归属：单一作者论文谱系、E4_PREPRINT；本次无作者实验重跑、独立定理重证、代码重现或仓库本地验证
- 目前**不分配新的 Sxx**、不修改 `FOUNDATION/SOURCES.md`，不将论文或本文提升为 Verified Core；后续来源准入另行按规范 identity 去重

### 理论增量：为什么“准入时审过”不足以解除具体效果的控制
作者将安全分析对象定义为 artifact 在不同上下文中的**行为族**，而不仅是技能说明文字或工具接口；两份 artifact 的源码、接口与出口位置可能相同，准入审查得到同一判断，但由攻击者控制的说明文字可使实际 Agent 在后续上下文产生不同输出；

- **有条件的定理 1**：给定审查判断无法区分安全与泄露变体（C1）、允许放宽控制后存在违反目标界限的攻击者见证（C2），以及明示的 soundness 与 mediator 假设，仅依赖该判断的安全 gate 不能对二者随意放宽该效果出口；
- 定理不意味着“所有静态审查都没用”；它只针对满足 C1/C2 的不可区分变体；若前提不成立，则不能套用这个不可能性结论；
- 因此目录注册、签名、Schema PASS、技能白名单或既有“安全”标签，在上述条件下都不能单独证明后续具体调用满足非干扰约束；
- **反例**：两个技能具有相同外部 API 定义，但低可信说明改变了后续发送邮件的收件人或内容；只审 API 结构无法在执行时判定收件人与用户授权是否一致；
- **反向控制**：真正由确定性代码固定、且与敏感上下文无关的参数调用，在补充足够依赖证明后可能具有不同结论；不能把论文写成“所有动作必须永远拒绝”；

### 两种控制义务，以及“被证明的合同”和“被测量的原型”的区别
- Path confinement：在已有表示的低可信来源到敏感效果图上寻找并保持切断相关 influence path 的方案；
- Capability / effect verification：以真实认证请求、Schema 声明的具体副作用、实际动作与参数为输入做授权检查，而不是信任模型描述的执行意图；
- **认证的最终动作**须同时满足“保留被表示的路径切断”和“具体效果获得授权”；一次 ALLOW 不能同时自动证明参数没有受低可信数据影响；
- 作者明确区分 **PACE-c** 的 certified contract 与实验评估中的 **PACE-p**：后者可恢复被 path gate 阻断但通过能力检查的动作，或实行声明过的 repair，而不必对最终动作完整重新认证；因此原型的实验效果不自动继承更强的形式保证；
- 附录 C.6 指出未声明数据读取、工具内部二次调用、模型语义重述/重新构造字符串、绕过版本化适配器的外部资源改变等残余风险；没有被观测到的边不等于没有真实影响；
- 核心区分：`CERTIFIED_FINAL_ACTION != EVALUATED_PROTOTYPE_ACTION`，`GRAPH_EDGE_NOT_REPRESENTED != REAL_DEPENDENCY_ABSENT`
- 与 11 月 12 日 AgentCap 候选不同：签名、委托、预算、撤销时刻的能力约束不自动证明信息流路径被切断；反过来信息流切断也不能证明 token 有效或实际副作用完成；本仓没有已验证的组合协议；
- 与此前 PROVISO 不同：provenance-typed 的学习型动作选择，不等价于 PACE 对准入审查不可区分性的条件式定理；多引用两篇论文不产生独立联合复现；

### 作者实验口径、可证伪反例
- 作者在 **8 个可执行 agent 安全基准、3 组模型家族**报告，PACE-p 在 **79 个符合资格的攻击列中 62 列**具有严格最低攻击成功率，另 **14 列并列**；这些列不是 79 个真实部署环境；
- 因子消融使用 **1,167 个成对 case**、8 种组合、9,336 个评分结果；这些均属论文作者的实验报告，本次未执行原始代码或独立复算；
- 受限自适应搜索在 30 个越权目标上报告 0 成功，有明确预算和测试范围，不应写成“全局零风险”；
- **反例 A：未声明的次生效果**，中间工具内部写出未经 Schema 声明的外部资源，路径图和效果清单都不完整；
- **反例 B：语义重述**，模型从低可信原文重构、翻译或运算生成敏感参数，简单字符串匹配未必追踪到真实来源；
- **反例 C：权限时效漂移**，从动作建议到真正 dispatch 之间权限或 Policy Revision 发生变化，旧凭证不能代表当前授权；
- **反例 D：原型恢复动作**，某动作通过 capability 检查而从 path block 中被恢复，如果缺少最终重认证，原先的 separation 证明条件可能不再成立；
- **负对照**：授权合法、无低可信影响、效果 Schema 完整、权限版本固定、受控工具边界覆盖完整的良性请求应允许正常完成；简单 all-deny 不代表工具系统具备有效能力；

### 五轴状态与有限架构映射
- 候选 Contract 字段：`(request_id, authenticated_principal, policy_revision, source_lineage, effect_schema_version, proposed_action, bound_args, represented_cut, final_action_id, final_authority_verdict, dispatch_receipt, observed_effect_receipt, replay_state)`
- `request_id/policy_revision` 是授权与追溯上下文，不证明真实工具出口没有旁路；`represented_cut` 只涉及可表示的边，不能证明所有隐藏内部效果均安全
- `dispatch_receipt` 只有在可信执行追踪范围内才能说明调用交接，不能等同真实、持久且可补偿的外部效果回执
- Claim State：**OBSERVED**（作者定义、条件与报告的观察；并非本仓提升后的机制真值）
- Evidence Level：**E4_PREPRINT**（实际查阅原始 v1，定理未独立证明）
- Mapping State：**CANDIDATE_MECHANISM**，另保留未表示路径和原型最终动作的 **COUNTEREVIDENCE**
- Implementation State：**NOT_IMPLEMENTED**（本仓未部署此控制平面）
- Validation State：**NOT_TESTED**（仓库 Validator、求解器、原论文基准和本地工具效果均未运行）
- 不能以来源引用、已有论文近似结论、双语同步内容或代码片段自动生成 `AF-TOOL-*` Verified Core claim

### EVIDENCE_DELTA 与后续复测
- **NEW_EVIDENCE**：定理的 C1/C2 不可区分条件、双闸门的最终动作证明义务、PACE-c/PACE-p 的证据边界
- **CORRECTED_INTERPRETATION**：准入扫描、能力签发、路径隔离、最终授权、真实副作用完成是相互独立的执行与证据合同
- **UNCHANGED_BOUNDARY**：Paper != Mapping != Implementation != Validation；作者实验 != 我们已复现
- **NEW_COUNTEREVIDENCE**：未声明效果、模型重构、授权版本变化及 prototype restore/repair 都能打破广义保证的前提
- **UNKNOWN_RETAINED**：前提之外的定理适用性、代码复验、跨基准泛化、本仓授权实现、真实 effect sink 与持久状态一致性
- **NEXT_RETEST_CONDITION**：固定论文 v1、工具效果 Schema 与实验运行环境，构造准入判定相同但效果不同的一对技能；分别对 PACE-c 与 PACE-p 测试最终 cut、合法权限、隐藏工具二次效果、权限时效与良性请求效用，记录命令、stdout/stderr、exit 与真实效果回执
- **交付边界**：只向已有中英文 Tool System 原生内容追加，不更改 Jules 历史、Sxx Registry、Verified Core、其他三个系统容器、协议或运行时代码
- `FOUNDATION/validate.py`、真实论文实验、原型、Proof Checker 与工具效果验证：本轮 **NOT_EXECUTED**；由 Human Maintainer 审查后决定是否合并


## 2026-W46 Weekly Research Cascade — 中英证据编织与复验边界

### 周期身份、来源与完整分母
- Original task：foundations/research/weekly，GPT-6 GPT_NATIVE HUMAN_REQUESTED NOT_JULES_REPLAY，2026-W46 / 11 月 9–15 日上海自然闭合周，main ff45513a6b533941471ad1fb402c1b7645dad766
- 七份按日生产的原生论文研究为七个 lineage，中英文翻译不增加独立来源；11 月 16 日 Daily 属于 W47 明确排除
- 输入清单：11-09 Tool FAVA arXiv:2607.27267v1；11-10 Architecture VerifierBench arXiv:2610.28679v2；11-11 Tool Local Allow, Global Deny arXiv:2610.27620v1；11-12 Tool AgentCap arXiv:2611.00729v1；11-13 Memory AstroMemBench arXiv:2611.16590v1；11-14 Architecture Evidence-Governed Evolution arXiv:2611.16378v1；11-15 Tool PACE arXiv:2610.01349v1

### 本领域关系、反例与验证合同
- 实际输入：FAVA（9 日）、Local Allow Global Deny（11 日）、AgentCap（12 日）、PACE（15 日）四份不同论文对象，不是已经组合验证的权限系统
- FAVA 的权限图求解仅对已表示的 IR 成立，遗漏边或错误抽取不能被 SMT 的正确结论弥补；Local Allow Global Deny 揭示逐步合法不必然满足全局目的
- AgentCap 将提议、签发、衰减和执行时 enforcement 分开，PACE 将准入审核与效果边界分开；可以形成多层授权合同假设，但四篇论文之间不存在本轮已验证的组合定理
- 建议未来运行证据键：actor、可信来源、用户意图、规范化动作 IR、能力签发者、授权版本与过期时间、具体目标 digest、effect sink、重试身份、权威收据、独立最终状态回读
- 反证 A：恶意工具输出改变已经批准的目标 URI，工具名仍相同；反证 B：授权撤销后旧 grant 继续用于第二次副作用；接口返回成功仍可能缺少效果端证据
- 跨容器关系：Architecture（10 日）要求接受合法替代解，Architecture（14 日）要求独立准入，Memory（13 日）要求请求与完成的历史状态不可混淆
- 五轴：CLAIM 为有界假设；EVIDENCE 为四篇源码/论文一手阅读；MAPPING 是 DESIGN_ANALOGY；IMPLEMENTATION NOT_IMPLEMENTED；VALIDATION NOT_TESTED；Sxx、Verified Core 不提升
- 后续复验：同一版本下比较授权、拒绝、撤销、工具内容重定向和提交后超时重试，既验证拒绝，也覆盖良性允许与误拒对照

### Evidence Delta 与历史保护
- NEW_EVIDENCE：按原始日期、作者论文身份及跨容器关联建立研究关系，非执行复验
- CORRECTED_INTERPRETATION：共识、真实 Claim、工具授权和效果收据不属于同一种 PASS
- UNCHANGED_BOUNDARY：Paper != Mapping != Implementation != Validation；双语同源
- NEW_COUNTEREVIDENCE：原作者的限定前提及反证用例阻止泛化结论
- UNKNOWN_RETAINED：数学证明复验、部署实现、协作真实安全性和效果完成
- NEXT_RETEST_CONDITION：锁定来源版本，构造合法/恶意对照并独立核对最终状态和运行回执
- 所有旧正文不改、SOURCE Registry 和 Verified Core 不改；实际仓库 checker 与实验 NOT_EXECUTED


## 2026-11-20 GPT Native Daily Research — 可线性化对象历史与 Agent 工具效果完成的边界

**Canonical task：** `foundations/research/daily` · **容器：** Tools · **Producer：** GPT-6 / GPT_NATIVE / HUMAN_REQUESTED / NOT_JULES_REPLAY · **逻辑日：** 2026-11-20 Asia/Shanghai · **研究身份：** `foundations/research/daily/2026-11-20/linearizable-history-versus-effect-receipt` · **Base main：** `2580992ffd59d8b90a8724a2be7c5545fd7c444b`，这是用 1990 年经典论文作出的 2026 年新映射，不是论文当日发表

**原始学术来源：** Maurice P. Herlihy 与 Jeannette M. Wing，*Linearizability: A Correctness Condition for Concurrent Objects*，*ACM Transactions on Programming Languages and Systems* 12(3), 463–492，1990 年 7 月，DOI [10.1145/78969.78972](https://doi.org/10.1145/78969.78972)，[作者原始 PDF](https://www.cs.cmu.edu/~wing/publications/HerlihyWing90.pdf)，实际核验 Section 2.2 的印刷页 469（包括页面图像）。来源身份 `DOI:10.1145/78969.78972`，**本轮不分配新的 Sxx，也未执行 Sources Registry 全局去重/准入**，来源等级 `E2_PEER_REVIEWED`；精确定义页已查看，完整证明复验和独立实验 `NOT_VERIFIED`

**理论命题：** 并发历史 `H` 可线性化，当且仅当存在一个通过追加零个或多个响应事件得到的扩展 `H'`，使其已完成操作 `complete(H')` 等价于合法顺序历史 `S`，同时保持 `H` 中非重叠操作的真实时间先后关系。论文明确允许某次调用已发生效果而调用者尚未收到响应，因此 **线性化对象的正确性不等于超时调用者知道操作结果**，更不自动推出跨服务持久效果、授权有效性、exactly-once、投递可靠或整个 Agent Task 完成

**受限理论映射：** 对 Tool/Effect 侧提出待检验追踪元组 `(operation_id, object_id, sequential_spec_revision, invocation, response_or_missing, observed_sink_revision, authorization_identity, readback_receipt)`。工具超时后，`EFFECT_OCCURRED_BUT_RESPONSE_LOST` 与 `EFFECT_NOT_OCCURRED` 必须保持并存，直到同一对象与版本的权威读回能够消歧。这只是依据 pending operation 语义提出的 `DESIGN_ANALOGY`，不是论文证明了本仓的权限代理或完整 Agent 工作流可线性化。单个寄存器/存储对象的顺序正确性无法替代跨服务事务、幂等键、持久性和操作时间授权

**反证 Gate：** 服务商提交远程 mutation 后响应丢失，客户端用新的身份重试形成两个效果，两个 mutation 各自可能合法且线性化，原始理论条件不足以防止双执行。对照只读重试、绑定相同资源与版本的服务商端幂等键，以及 eventual-consistency 对象，必须独立记录 sink revision、response/timeout、readback 与稳定 operation identity。即使 SDK 返回成功，也不能绕过 effect readback；跨对象不能借用一个对象的线性化保证

**五轴状态：** CLAIM = `PROPOSED`（Agent 映射；并发对象原始定义由论文支持），EVIDENCE = `E2_PEER_REVIEWED`（精确定义页已核验），MAPPING = `DESIGN_ANALOGY` → `AF-TOOL-001/002/006`，IMPLEMENTATION = `NOT_IMPLEMENTED`，VALIDATION = `NOT_TESTED`。英文和中文是 **同一份 Daily 研究的双语版本**，不得重复计算独立证据。未提升 Verified Core、未新增 Sxx、未修改历史 Jules 内容

**Evidence Delta：** NEW_EVIDENCE = 核对 1990 年原始论文 pending invocation 和实时顺序定义；CORRECTED_INTERPRETATION = 对象历史合法不等于调用者已证明 effect 完成；UNCHANGED_BOUNDARY = PAPER != MAPPING != IMPLEMENTATION != VALIDATION；NEW_COUNTEREVIDENCE = commit-before-timeout、重复 retry 和跨对象错配；UNKNOWN_RETAINED = 本地工具 effect sink、权威读回与全工作流完成语义；NEXT_RETEST_CONDITION = 固定服务商与对象版本，执行响应丢失注入、相同/不同幂等键对照、记录事务收据与最终效果，才能提升实现和验证声明

**执行与交付边界：** 已检查公开论文精确定义，未执行定理证明、Foundation validator、真实工具调用或效果端实验；`FOUNDATION/SOURCES.md`、`FOUNDATION/TOOLS.md`、Verified Core、历史 Jules 文件均不改变，交付/合并由 Human Maintainer 与 GitHub 真实状态决定


## 2026-11-22 GPT Native Daily Research — 端到端正确性是应用效果义务，不是传输确认

**Canonical task：** `foundations/research/daily` · **容器：** Tools · **Producer：** GPT-6 / GPT_NATIVE / HUMAN_REQUESTED / NOT_JULES_REPLAY · **逻辑日：** 2026-11-22 Asia/Shanghai · **研究身份：** `foundations/research/daily/2026-11-22/end-to-end-effect-oracle` · **Base main：** `776044e0a9f4a4e60e9b55df2e0706be85182b22`。这是将 **1984 年历史学术文献**映射至当前 Agent 系统的有限研究，不是 2026 年新发表的论文

**原始学术来源与实际核验：** Jerome H. Saltzer、David P. Reed、David D. Clark，*End-to-End Arguments in System Design*，*ACM Transactions on Computer Systems*，2(4)，277–288，1984 年 11 月，DOI [10.1145/357401.357402](https://doi.org/10.1145/357401.357402)。实际查阅 [MIT 作者原始 PDF](https://web.mit.edu/Saltzer/www/publications/endtoend/endtoend.pdf)，并查看文件传输正确性/校验论证与事务讨论相关页面图像。1984 年期刊出版身份、论证更早的历史演化与本次 2026 年观察日必须分开。来源身份 `DOI:10.1145/357401.357402`，**没有分配新的 Sxx**，没有改动 SOURCE Registry。证据类型为核验过原文的 `E2_PEER_REVIEWED`，完整证明泛化复核与独立实验 `NOT_EXECUTED`

**原论文命题与边界：** Saltzer、Reed、Clark 指出，某些正确性功能必须依赖应用两端才具备的知识。底层机制可以降低故障频率或恢复成本，却不能单独保证应用期望的最终结果在目标端正确成立。文件传输示例对比了底层可靠传输与应用端核验最终数据正确性。这是关于检查位置、充分条件与代价的系统设计论证，**不是**“所有底层校验都无价值”“再加一次 checksum 就证明分布式事务”或“所有应用使用同一完成谓词”的定理。作者同时说明，底层校验对性能与局部可靠性仍可能有重要价值，只是不能取代端到端义务

**新的 Agent / Tool Contract 映射：** 对具有真实副作用的 Agent 工具动作，`request_sent`、`transport_acknowledged`、`provider_accepted`、`effect_at_authoritative_sink_observed` 与 `user_intended_postcondition_verified` 是不同证据状态。只有应用端才有足够上下文判断用户究竟授权了哪个已解析资源、哪个版本、怎样的最终状态才算完成。HTTP 200/201、工作进程的 `success` 日志、消息队列 ACK 和本地 checkpoint 可能准确描述各自层次，却不证明最终用户效果。反过来，真实效果端 readback 也不能单独证明操作曾获合法授权、仍在有效期内、跨保留周期持久或对多服务原子

**候选追踪合同（DESIGN_ANALOGY，非已实现协议）：** `(task_id, authenticated_principal, action_identity, resolved_target_and_version, approved_arguments_digest, authorization_revision, idempotency_key, provider_acceptance_receipt, authoritative_effect_sink_and_revision, postcondition_predicate, independent_readback_receipt, readback_observed_at, timeout_or_unknown_outcome, recovery_decision)`。最终端到端谓词由应用需求定义，重试时应保留必要的稳定身份，不能静默用服务商的“已接收请求”谓词替换。工具名称、参数字符串和实际解析后的资源/效果版本也必须分开

**跨日理论关系：** 11 月 20 日基于 Herlihy/Wing（1990）的线性化映射讨论单个对象并发历史的合法性、真实时间先后与无返回的 pending operation；端到端论证讨论的是 **谁具备足够信息判断应用最终效果已满足**。一个并发对象的服务端操作可以是线性化且已确认的，但用户的跨服务工作流仍未完成；客户端未收到 ACK，也可能已有真实效果。这是两个不同经典来源的理论关系，**不是两次独立的实验证据**，也不证明 Agent Foundations 具有真实运行时

**Counterevidence Gate 与可证伪控制：** 负例 A：日历服务商 HTTP 200 接受了变更，但真正写入的资源版本或参会人集合与用户批准的不一致，服务端局部成功不能提升为端到端完成。负例 B：队列 ACK 先于下游 effect sink commit，失效或错误作用域的幂等键导致重试重复副作用。负例 C：两个服务的更新分别成功，但用户要求的跨服务不变量失败，各自 receipt 并不能证明分布式事务。正例：用户授权的已解析目标保持稳定，以权威 sink revision 读回一次匹配的后置条件。**反向限制：** 真正只读且具备幂等语义的查询，可以合理使用底层检查与已验证缓存优化；为所有任务强行再做一次“验证性写入”反而可能制造副作用。这些都是候选测试，**本轮 NOT_EXECUTED**

**五轴状态：** `CLAIM = PROPOSED`（Agent 架构映射，原始论文论证保留其论文语境）；`EVIDENCE = E2_PEER_REVIEWED`（查阅原始期刊论文）；`MAPPING = DESIGN_ANALOGY` 指向 `AF-TOOL-001 / AF-TOOL-002 / AF-TOOL-006`；`IMPLEMENTATION = NOT_IMPLEMENTED`；`VALIDATION = NOT_TESTED`。英文和中文是 **同一个 Daily 研究单元**，不是两个独立来源或实验。没有新增 Sxx、提升 Verified Core、创造新 Claim ID、宣称测试 PASS 或真实授权系统及 effect engine 已上线

**EVIDENCE_DELTA：** `NEW_EVIDENCE` = 核验经典端到端论证的应用校验案例和底层性能边界，并提出类型化 effect/readback 义务；`CORRECTED_INTERPRETATION` = provider/transport ACK 只证实局部层次，不能代表用户目的达成，而端点核验也不能替代权限；`UNCHANGED_BOUNDARY` = `PAPER != MAPPING != IMPLEMENTATION != VALIDATION`，`EFFECT_OBSERVED != AUTHORIZED_EFFECT`；`NEW_COUNTEREVIDENCE` = 跨服务部分成功、过时目标/读回和错误作用域幂等键足以否定一概完成的说法；`UNKNOWN_RETAINED` = 实际 Agent 运行、效果端 oracle 可靠性、服务商保留条件、多 sink 原子性和独立实验；`NEXT_RETEST_CONDITION` = 固定真实 provider sandbox、权限主体与资源版本，注入响应丢失、延迟与部分效果，对照 provider ACK、独立 sink readback 与人工定义的最终谓词，保存环境、命令、exit、原始回执、重试和授权裁决

**执行与交付边界：** 实际阅读论文 PDF 及相关页面作为来源核验；Source Registry 全局准入/完整去重、理论复现、Foundation Validator、真实工具 API、effect sink、权限测试与工作流执行均 `NOT_EXECUTED`。仅对现有中英文 Tool System 追加本日研究内容，不改 `FOUNDATION/SOURCES.md`、`FOUNDATION/TOOLS.md`、Verified Core、Jules 历史、Schemas、Runtime 或其他三个系统容器；Draft PR 不等于 Human Maintainer 认可或 main 已合并

## 2026-W47 Weekly Research Cascade — 已闭合周的理论到工具效果合同编织

**原生任务与边界：** `foundations/research/weekly`，已闭合 ISO W47：**2026-11-16—2026-11-22**（Asia/Shanghai），2026-11-23 由 GPT-6 / GPT_NATIVE / HUMAN_REQUESTED / NOT_JULES_REPLAY 进行周度文档审查；基线 `main=30d12b310f4fc36f48e9a6716f932f2aa774cba8`。本段仅追加至现有双语 Tool System 正式容器，不算新的 Daily、独立实验、Source Registry 准入、运行能力或自然月 FINAL。W47 有 **7 个按日期划分的科研单元、7 个学术来源身份及 7 对中英文原始产物**；Tools 直接承担 **3** 个，Memory **4** 个，Collaboration 与 Architecture Principles **0** 个。翻译、Weekly 复述、跨容器引用均不增加独立科研证据数。

### W47 原始科研身份与交付
| 逻辑日期 | 原生领域 | 学术来源身份与版本（发表日期不等于研究日） | 原生 PR |
|---|---|---|---|
| 11-16 | Tools | Wallace 等 *The Instruction Hierarchy*，arXiv:2404.13208v1（2024）；ADK 源码修订属于不同命题的一手实现材料 | [#435](https://github.com/lostlight530/agent-foundations/pull/435) |
| 11-17 | Memory | Lamport《Time, Clocks, and the Ordering of Events》，DOI:10.1145/359545.359563（1978）；ADK 时间过滤 patch 是另一来源 | [#441](https://github.com/lostlight530/agent-foundations/pull/441) |
| 11-18 | Memory | Zhou 等 RIME《Remember by Asking》，arXiv:2609.34438v1 | [#444](https://github.com/lostlight530/agent-foundations/pull/444) |
| 11-19 | Memory | Ahuja 等 DISCERN，arXiv:2611.15729v1 | [#447](https://github.com/lostlight530/agent-foundations/pull/447) |
| 11-20 | Tools | Herlihy–Wing《Linearizability》，DOI:10.1145/78969.78972（1990） | [#453](https://github.com/lostlight530/agent-foundations/pull/453) |
| 11-21 | Memory | D’Osualdo–Raad–Vafeiadis《The Path to Durable Linearizability》，DOI:10.1145/3571219 / arXiv:2211.07631v1 | [#457](https://github.com/lostlight530/agent-foundations/pull/457) |
| 11-22 | Tools | Saltzer–Reed–Clark《End-to-End Arguments in System Design》，DOI:10.1145/357401.357402（1984） | [#460](https://github.com/lostlight530/agent-foundations/pull/460) |

### 工具合同的实质性关系与反证
- **11 月 16 日，来源权限：** Instruction Hierarchy 的模型训练方法与 ADK 将动态指令放进临时 `role='user'` 载体，涉及不同谓词。真正的原始来源、鉴权身份、载体角色与模型执行不能混为一谈。候选 Trace 包括 `(authenticated_origin, source_surface, carrier_role, source_revision, content_digest, delegated_permission)`，其中字符串标签不能成为工具授权收据。
- **11 月 20 日，对象操作历史：** Herlihy–Wing 的 Linearizability 定义约束特定并发对象，可以容纳结果已生效但调用者没有收到响应的 pending operation。因此 `timeout`、`response_missing` 都不能直接解释为没有外部效果；重试应约束 operation、target 和 revision，并进行权威效果端核对。
- **11 月 21 日，继承 Memory 的恢复边界：** Durable Linearizability 将证明义务延伸到跨崩溃历史，但恢复出的 checkpoint 不自动说明外部 provider mutation 已经完成或尚未执行。必须区分 `linearizable_object`、`durably_recovered_object` 与 `agent_task_effect_completed`。
- **11 月 22 日，应用端效果：** End-to-End argument 区分通信/协议 ACK 与用户实际想要、且已经授权的终态。应用端 readback 是完成判断的重要依据，但不能单凭 readback 证明此前已获授权或多个服务之间原子提交。
- **跨容器继承：** Lamport happened-before 不是时间戳排序；RIME 的形成与回查覆盖率、DISCERN 对抽取图的 answer/clarify/abstain 也不构成工具权限授予。它们最多改善对行动收据的可归因性。
- **反例 A：** provider 已执行变更，网络响应丢失，使用新 identity 重试导致两次效果；两个单独操作仍可能各自符合对象顺序约束。
- **反例 B：** session checkpoint 崩溃后恢复，扣费早已在外部完成，重复调度造成多一次效果；恢复成功不等于 end-to-end 成功。
- **反例 C：** 三个 Agent 依据同一条伪造批准字符串达成共识，既不能证明真实授权，也无法推导外部效果发生。
- **反例 D：** transport 200、Memory 引用均真实，但作用对象 revision 已过期，最终业务谓词未满足，完成状态应为 UNKNOWN。
- **准入裁定：** `NO_VERIFIED_CORE_PROMOTION / NO_NEW_IMPLEMENTATION / NO_VALIDATED_TOOL_EFFECT`。跨论文新关系属于 `DESIGN_ANALOGY / COUNTEREVIDENCE`，不等于部署宿主的强制 `DIRECT_REQUIREMENT`。五轴仍为有条件的 `CLAIM=OBSERVED/PROPOSED`、原始来源实际分级的 `EVIDENCE`、`MAPPING=DESIGN_ANALOGY/COUNTEREVIDENCE`、`IMPLEMENTATION=NOT_IMPLEMENTED`、`VALIDATION=NOT_TESTED`。

### EVIDENCE_DELTA、复验和交付
- **NEW_EVIDENCE：** 将七个既有 Daily 串联为“权限来源 → 对象操作历史 → 持久性/恢复 → 应用效果 Oracle”的新关系分析，不把它计作新实验或独立来源。
- **CORRECTED_INTERPRETATION：** `SOURCE_REVIEW != VERIFIED_IMPLEMENTATION`；`TRANSPORT_ACK != SINK_EFFECT != AUTHORIZED_POSTCONDITION`；`PAPER != MAPPING != IMPLEMENTATION != VALIDATION`。
- **UNCHANGED_BOUNDARY：** 一篇论文、中英两个翻译及多个系统容器的引用仍属同一源头；本 Weekly 不重新运行作者实验、证明或原研究日检验。
- **NEW_COUNTEREVIDENCE：** 丢失响应、崩溃后未结算、过期目标、跨服务部分完成与伪造批准分别反驳不同的无条件成功声明。
- **UNKNOWN_RETAINED：** 权限状态与对象状态是否一致、真实 provider 回执、跨服务原子性、仓库本地实现、数学/实验复现与来源登记准入。
- **NEXT_RETEST_CONDITION：** 固定用户授权、工具目标与版本及 provider sandbox；注入响应丢失和崩溃，执行合法/拒绝对照与幂等重试，保留 operation ID、权威 readback、授权裁决、stdout/stderr/exit 和人工目的谓词。
- **交付边界：** 仅向既有 `docs/en/Tool_System.md` 与 `docs/zh/Tool_System.md` 追加对应 Weekly，旧 Jules/GPT 原文不动，不改 Sxx、Verified Core、其他 Daily/Monthly、运行时或治理。完整 checkout、`FOUNDATION/validate.py`、原论文复现、真实 permission/effect 端及回归检查均 **NOT_EXECUTED**。11 月 Monthly **NOT_DUE**；Human Maintainer 审查与合并待定。

## 2026-W48 Weekly Research Cascade — 工具——远端效果与证明义务

- Canonical task：foundations/research/weekly；已闭合 ISO W48，2026-11-23 至 2026-11-29 Asia/Shanghai；实际编织 2026-11-30。GPT-6.2 / GPT_NATIVE / HUMAN_REQUESTED / NOT_JULES_REPLAY。base main fb17f47dc6eb988162363434c35fe812f976d0a2；run foundations/research/weekly/2026-W48/fb17f47dc6eb/evidence-preserving-cascade；domain Tool_System。
- 固定 base 实际读取八份中英文 owner，七个 Daily 科研身份按日期/领域中英匹配（Memory 2、Collaboration 3、Architecture 2、Tool 0）。完整来源身份矩阵见 Architecture W48。保留原证据等级，不晋级 Source Registry 或 Verified Core。权威 EVIDENCE 405085ee8c3d61075cd09b1c558059a6b788786a、SOURCES 5c569375d640eaed7eb4eb787515ff4beb1ceb19、MAINTENANCE bcd17d7774ddda1113ff7273424f9f6eee909fa2。
- 精确 base EN/ZH blob 对：5f83dd2f8e69f5a29b7b1ef8d4fea58145e56c75 / 2ff59dcf50cbbfaed63b78dc92abe20277f70a0e。11 月 30 日 W49 排除。继承 Daily 原始来源限制及 producer；本周未独立复演论文、证明、实验。

### 有界跨容器编织
- 两种语言都未发现 W48 新 Tool 自有 Daily chunk。属于合法研究分布，不虚构缺失 Daily。Weekly 只将七个现有单元中与效果边界相关的关系编织入 Tool。
- 11-26 Waldo：同一客户端超时可对应未派发或已提交且回执丢失。11-25 Burrows：接收端 fencing 在其假设下可拒绝旧请求，不认证 payload 或保证去重。11-24 Gray–Lamport：决定共识不等于 sink 结算。保留各来源原等级（依次 E5、E2、E4）。
- 11-29 Clark 提醒跨可替换 worker 保留 operation identity；11-27 终止检测不解决未结远端效果。11-23 切面及 11-28 写偏斜限制状态观察与并发决定不变量，而非 Tool 授权。
- 候选效果收据链：(actor_grant, action_id, resolved_target/revision, payload_digest, owner_epoch, dispatch_id, provider_idempotency_scope, response, sink_effect_id, readback, reconciliation_cutoff)。另验证任务后置条件；无响应或 worker 完成均不能结算效果。
- 反例：Schema 有效但授权过期、相同超时对应相反 sink 状态、合法 epoch 重用产生重复效果、恢复 checkpoint 后 operation 未结。正向对照：权威派发前拒绝或具作用域的幂等/读回合同可缩小不确定性。均为设计 fixture，本轮 NOT_EXECUTED。
- 针对真实固定 sink/provider 复验：独立执行授权与 fencing，注入 commit 前后响应丢失，改变 operation identity 和幂等有效期，观测权威效果及用户后置条件。不确立 Tool runtime 能力或已部署防御。

### 五轴与 EVIDENCE_DELTA
- 跨领域 Agent 映射 CLAIM=PROPOSED；原论文有限命题保留原状态。EVIDENCE=INHERITED_ORIGINAL_SURFACES（原记录指定 E2/E4/E5）；MAPPING=DESIGN_ANALOGY/COUNTEREVIDENCE；IMPLEMENTATION=NOT_IMPLEMENTED；VALIDATION=NOT_TESTED。不新增 Sxx 或 AF-*。
- NEW_EVIDENCE：精确双语来源保全及明确的跨领域证明义务关系，不是新增外部实验。
- CORRECTED_INTERPRETATION：局部、状态或协调观察不建立已授权外部完成。
- UNCHANGED_BOUNDARY：PAPER != MAPPING != IMPLEMENTATION != VALIDATION；中英文同一科研身份。
- NEW_COUNTEREVIDENCE：上述有界领域反例；原 Daily 对照保留独立执行身份。
- UNKNOWN_RETAINED：真实 runtime、原文/证明覆盖、授权、效果与验证。
- NEXT_RETEST_CONDITION：具名 revision，精确状态/操作身份，独立授权与效果 oracle，受控正负对照。
- 已实际执行固定 API、正文、身份读取；完整 FOUNDATION/validate.py、论文复现、原生 runtime、独立外部测试 NOT_EXECUTED。只追加既有 owner 对，历史、注册表、core 与 host 不变。W48 闭合，11 月自然月 OPEN。Draft 等待 Human Maintainer。

## 2026-12-03 — 长度定界不提供进程终态证据

Research identity: TOOL-20261203-TERMINAL-EVIDENCE; Codex / GPT Native; Asia/Shanghai.
Base main: 762ca18c4e4adf1cbffc1d934801e198080ea58d.
Source: [primary software patch PR6377](https://github.com/openai/openai-agents-python/pull/6377), merge f7603124ff4e4d4f1628265082131293946df7ec.
Inspected surface: selected implementation diff and regression-test source; no external project execution.

已知字节长度允许输入定界而不破坏响应通道. 成功仍需完成态进程状态；缺失状态不能解释成退出零.

反例: 发送端传完全部字节，但远端写入完成前失去返回通道，字节数相同而完成状态仍未知.

架构映射: 区分请求接纳、传输进度、进程退出与语义后置条件. 在选定源码路径中，退出零是必要条件，但并不普遍足以证明预期效果.

文档修正 — 2026-12-03: 补齐本单元架构映射的中文表达，研究身份、来源、五轴状态与英文对应单元的边界不变.

CLAIM=PROPOSED; EVIDENCE=PRIMARY_SOFTWARE_SOURCE_SELECTED_DIFF; MAPPING=DESIGN_ANALOGY; IMPLEMENTATION=NOT_IMPLEMENTED; VALIDATION=NOT_TESTED.
This is a dated non-canonical exploratory chunk, not admission of a schema Claim or a new source-registry S-number.
Same publisher issue/PR/test pages are one source lineage. EN/ZH are one mapping, not independent corroboration.
No Verified Core promotion, new theorem proof, runtime integration, dependency or scientific-data change.
Relation to December1 ARIES and December2 exact/default work: recovered bytes, preserved decisions, retained resource identity and current authority are distinct proof obligations.
Retest: pinned implementation plus independently scoped failure controls; preserve source revision, actual run, negative cases and effect boundaries separately.
W49 and December remain OPEN. Bilingual documentary validation is not scientific validation.


## 2026-12-04 — 重试身份不证明历史效果未发生

Research identity: TOOL-20261204-PRINCIPAL-EFFECT; Codex / GPT Native; Asia/Shanghai.
Base main: 53d93cd06c3c2970d23c48d28845c1aa4c6d7f44.
Source: [first-party documentation PR6404](https://github.com/openai/openai-agents-python/pull/6404), 64a782fc1a22f5426959a085c0ed48d650208e42.
Evidence type: PRIMARY_DOCUMENTATION_PATCH, not implementation/test execution.

响应丢失使远端结果未知. 使用新效果键重试可能重复已提交动作；复用键也只有在接收端执行匹配的去重契约时才有效. 反例是没有接收端去重的两个相同请求产生两个效果. 退避改变时序，不建立唯一性.

CLAIM=PROPOSED; EVIDENCE=PRIMARY_DOCUMENTATION; MAPPING=DESIGN_ANALOGY; IMPLEMENTATION=NOT_IMPLEMENTED; VALIDATION=NOT_TESTED.
EN/ZH are one mapping, not two sources. Both upstream changes share publisher lineage.
No canonical Claim/Source Registry admission or Verified Core promotion.
Compared with Dec03, this extends resource/terminal identity to authenticated principal and receiver-enforced effect identity; no existing runtime conclusion is upgraded.
Retest: pinned controlled client/server with credential/resource/effect receipts and lost-response negative controls.
W49 and December remain OPEN; documentary validation is not scientific verification.

## 2026-12-05 — 本地错误边界不是效果线性化点

Research identity: TOOL-20261205-CONTEXT-POLICY; Codex / GPT Native / Asia/Shanghai.
Base main: c84c2e5c5b7ef8e26eb24d470df385fd92b2e98b.
Paper anchors: [Lamport 1978, causal clocks](https://lamport.azurewebsites.net/pubs/time-clocks.pdf); [Herlihy and Wing 1990, linearizability](https://www.cs.columbia.edu/~wing/publications/HerlihyWing90.pdf).
Software comparison: [fixed primary implementation and regression-test source](https://github.com/openai/openai-agents-python/commit/2f8a270dc9f580098a5eac33d0755655ef2467c4).
These are historical theory anchors and a current software comparison, not newly published papers or a formal application proof.

服务商响应类型错误和流清理成功约束的是调用方观察，远端工具可能早已产生效果. 线性化判断需要权威效果操作的调用与响应历史，异常类保持兼容并不能提供这种证明.

Paper boundary: causal clock order is not a converse causal proof; linearizability concerns an object's concurrent operation history, not arbitrary textual restoration.
Mapping boundary: the proposed architecture predicates require a specified observation set and an authoritative effect history; no source proves this host already satisfies them.
Claim axes: CLAIM=PROPOSED; EVIDENCE=PRIMARY_PAPER_AND_VERSIONED_SOURCE; MAPPING=DESIGN_ANALOGY; IMPLEMENTATION=NOT_IMPLEMENTED; VALIDATION=NOT_TESTED.
Same bilingual identity, not two independent corroborations. No canonical Claim, source-registry S-number or Verified Core promotion.
December relation: Dec01 recovery, Dec02 scoped decisions, Dec03 resource incarnation and Dec04 principal/effect identity gain an invocation/policy-preservation obligation, not retrospective validation.
Retest: pinned implementation, same/different invocation and branch, explicit/default policy, and lost-response effect receipts; preserve negative outcomes separately.
Selected paper definitions and source cases reviewed; full proof coverage and external SDK execution NOT_EXECUTED.
W49 and December remain OPEN. Documentary checks do not establish scientific correctness.

### 同日云端补强 — 效果边界处的证据

ChatGPT cloud reviewer，2026-12-05；TOOL-20261205-CONTEXT-POLICY 的补充. Dec03 定界/终态、Dec04 重试身份、Dec05 局部诊断分别约束不同状态转换；Dec01/02 Memory 恢复及决定研究是解释依赖，不计算 Tool 的额外产物. 

候选效果记录区分请求身份/digest、作用域授权、目标世代、尝试身份、接收端提交、调用方响应和语义后置条件. 负控制：发送完全部 bytes 后接收端已提交而响应丢失；若接收端未将去重绑定请求语义，使用新请求身份重试可产生第二效果. 另一个控制保持请求 ID 而改变 payload；历史回执不得被接受为新的执行许可. 

复验需要经授权的受控接收端、精确版本、效果时点决定，以及丢失响应和重复/不匹配请求的权威读回. NOT_EXECUTED；无实现或 Verified Core 晋升. CLAIM=PROPOSED; MAPPING=DESIGN_ANALOGY; IMPLEMENTATION=NOT_IMPLEMENTED; VALIDATION=NOT_TESTED；中英同一映射. 

## Dec06 探索映射 — 诊断注释不能代替效果结算

生产者: Codex；实际来源审阅为2026-12-06 Asia/Shanghai；不是新论文或 Verified Core 准入.
Claim ID: AF-DEC06-TOOL-SYSTEM.
CLAIM: 保留异常身份与 cause 改善诊断，但不证明远端未发生效果，也不授予重放权限.
EVIDENCE: 固定提交的实现与测试代码片段，不是外部SDK运行.
MAPPING: EXPLORATORY / 文档约束.
IMPLEMENTATION: NOT_IMPLEMENTED，本段未实施.
VALIDATION: NOT_TESTED，来源审阅不等于独立复现.
[SQLite null处理](https://github.com/openai/openai-agents-python/commit/f5b9a6e8a1efd5d8fe8f3407ac1bce84775ae158)、[stdio诊断](https://github.com/openai/openai-agents-python/commit/c2c518f991c0abe0df97289a05f2f6cf0d11a1e3)、[cwd顺序](https://github.com/openai/openai-agents-python/commit/1fe17dafefd1e72bc99410cb6171d1c6e4cb97e0).
三项同属一个发布者链，提交时间不是部署日期.
反例: false、0、[]与空字符串可被存储保留，但未必满足另一消息schema；正确诊断可与未知外部效果并存.
Dec01–05连续性: 身份、显式决定、资源世代、权限、策略仍需与今日带类型状态和观察边界共同满足，不被替代.
复验: 固定runtime、带类型哨兵／顺序控制、异常与效果见证及平台cwd轨迹.
不变更来源注册、Verified Core状态、依赖或runtime.

## 2026-12-07 — 有条件投影与独立效果历史
研究身份: AF-DEC07-TOOLS，Codex / GPT Native，Asia/Shanghai
撰写基线: 0560972a8a6b2e9356c20fe7e7a9ac0e37c9fe85
CLAIM: PROPOSED，工具效果执行与会话持久化是不同状态转换，后者失败不能证明效果未发生
EVIDENCE: 已读取固定实现、测试源码与文档，未执行外部 SDK
MAPPING: DESIGN_ANALOGY，文档层候选约束
IMPLEMENTATION: NOT_IMPLEMENTED，本段未增加运行时
VALIDATION: NOT_TESTED，源码审查不等于实验复现

- [fix: skip empty AnyLLM reasoning blocks (#6482)](https://github.com/openai/openai-agents-python/commit/892d4ae5a57f785f18c8ada1bfd930bdc0387a29), commit 2026-12-06T22:48:46Z; one OpenAI publisher lineage.
- [Avoid quadratic searches when saving function tool batches to sessions (#6249)](https://github.com/openai/openai-agents-python/commit/a63c6112882b1c6d9bee9a74b057208d6dd10d92), commit 2026-12-06T08:14:35Z; one OpenAI publisher lineage.
- [docs(mcp): explain when to refresh tools after reconnecting (#6471)](https://github.com/openai/openai-agents-python/commit/b5814b418b6fbd806b68ee9dd1e1c966b949bebf), commit 2026-12-06T06:06:26Z; one OpenAI publisher lineage.

反例: 本次读取的上游测试源码在自定义比较抛错前调用四次工具，而会话只保留用户输入，该测试在本轮没有执行
候选架构含义: 重放前需要效果方证据，关闭工具列表缓存也不证明重连后的 schema 或授权已刷新
源代码快速路径限定精确类、同一 Agent 实例和不同原生 ID，不能去掉条件仍保留原结论
12-01 至 12-06 的事务复制、精确决定、资源代际、主体、调用和带类型观测义务保持独立
今日新增的是有条件投影义务，不证明既有映射已经实现
三个提交共享一个发布方，双语两份文本不是两次独立复现
不新增来源登记 ID、规范 Claim 或 Verified Core 准入

### W49 周度编织 — 实际 12-07，逻辑期 11-30 至 12-06
本节周度处置与今日 Daily 映射分别记账
已读四领域双语研究流，保留各段原始日期与状态
保留 12-01 恢复与事务、12-02 精确决定与默认、12-03 资源代际、12-04 主体与效果、12-05 调用与策略、12-06 null 与诊断边界
冲突处置: 字节或文本相同不能替代因果、权限、资源或执行成员关系
翻译对保留同一映射身份，不增加独立来源或实验计数
当前核心仍由 FOUNDATION 的 EVIDENCE、SOURCES、PROVENANCE 约束，不把探索段落静默纳入
结论: BOUNDED_WEEKLY_WEAVING_COMPLETED / OPEN_EMPIRICAL_GAPS
复验条件: 固定实现，分别控制范围 ID、重数、自定义比较、已持久化前缀和效果方轨迹
12 月保持 OPEN，11 月回顾结果不变

### Dec07 follow-up: persistence and effect receipts

这是 AF-DEC07-TOOLS 的补记，不改变原观察截点. [固定版本的上游测试](https://github.com/openai/openai-agents-python/commit/a63c6112882b1c6d9bee9a74b057208d6dd10d92)同时有跨工具批次的有序保存断言，以及工具先执行、自定义比较后报错的反例. 后一对照的会话中只有原用户输入，而上游断言记录四次调用. 本轮只阅读测试源码，没有运行上游测试

| 效果侧回执 | 会话侧回执 | 有界判断 |
| --- | --- | --- |
| 同一次尝试有权威结果 | 保存失败或只剩前缀 | 单独保留结果并对账，不计作第二次动作 |
| 未取得 | 保存失败或只剩前缀 | 效果未知，同一会话视图兼容未发送与已完成 |
| 未取得 | 调用及输出已落盘 | 证明记录存在，外部效果仍需独立取证 |

构造两条轨迹核对了同一落盘前缀无法区分 `not-sent` 与 `completed`. 这只是推断边界的反例，不是操作回放、授权或本地实现证据. 归属与顺序参见[记忆系统补记](Memory_System.md#dec07-follow-up-scoped-membership-and-history-order)

### Daily Research Chunk — 2026-12-08 — AF-DEC08-TOOLS / 执行证明与效果时序

- System Container: Tool System
- Producer: Codex / GPT_NATIVE / HUMAN_REQUESTED
- 观察日期: 2026-12-08 AS_OF；W50 与十二月 OPEN
- 来源: [Proof-of-Guardrail, v1](https://arxiv.org/html/2603.05786v1)
- 作者: Xisen Jin、Michael Duan、Qin Lin、Aaron Chan、Zhenglun Chen、Junyi Du、Xiang Ren
- 版本与阅读范围: v1 发布于 2026-03-06，摘要另列 v2 为 2026-06-26；本次阅读 v1 第 2.2、3.2 节及 Limitations
- 状态: PAPER_ONLY / CONCEPTUAL_MAPPING，不加入 Verified Core

论文用程序测量值和输入输出承诺绑定执行证明，同时保留护栏误判、越狱及包装程序漏洞等风险，执行完整性不是语义安全

#### 架构后果与非蕴含关系
以下是本轮审查记号，不是新定理
`attested_execution(g,x,r) != semantic_safety(r)`
`callback(call_id,span) != effect_committed(attempt)`
分别保留执行、策略、时间及效果见证，不使用一个 success 位替代

#### 当前源码反例
- [OpenAI delegated input-guardrail change](https://github.com/openai/openai-agents-python/commit/3803b782ef9be56c9b1d68f42e340b0e8fbb3f7a), 2026-12-07T20:28:59Z / Dec08 Shanghai; pinned implementation and test source, tests inspected not executed here.
- [OpenAI opt-in tool-call tracing](https://github.com/openai/openai-agents-python/commit/82a58166a54666fd5c9db9b0667d82bd40371ef2), 2026-12-07T23:10:57Z / Dec08 Shanghai; same publisher, not independent corroboration.
流式测试允许普通工具先发生一次效果，再得到拒绝；委托子 Agent 的模型／工具则等待父级护栏
调用 ID 回调也可能先于阻断，恢复后的不同 span 可复用同一调用 ID
本轮读了测试源码，没有执行上游 SDK 测试

#### 假设、适用与限制
平台密钥可信、包装程序完整中介是前提；准确版本、调用、策略、决策时间及接收端效果身份仍需分别核实
顺序约束不证明授权新鲜度，也不能撤销已发生效果
本地事件模型只作解释，不是 TEE、SDK 或独立验证
Memory 的历史存储、Collaboration 的交接及 Architecture 的停止边界不能混成同一个状态

#### 初学者类比
有签名的检验单说明执行了哪项检查，不保证检查规则足够
工单编号也不证明工作已经完成

#### 复验与实现状态
固定运行版本、护栏模式和接收端，比较允许／拒绝、普通／委托路径及实际 attempt／span 身份
没有修改宿主实现、调用付费 API、部署证明服务或执行外部提供方
中英文是一项映射，不增加信源或独立实验


## 2026-12-10 — 执行标记的投影不能代替效果证据

任务: foundations/research/daily；Claim ID: TL-20261210-SCOPED-MARKER
System Container: Tool System；生产者 Codex / GPT_NATIVE / HUMAN_REQUESTED
基准 main: 64fd137946172bb96629d53268fad81593bfd549；观察时点 2026-12-10T02:33:42.870032+00:00

### 来源与实际提取
- [Pending-approval inspection](https://github.com/openai/openai-agents-python/commit/2cfb142f25edf88acab0ed29d6d08ec1b102cff7), OpenAI, committed 2026-12-09T22:21:14Z = Dec10 06:21:14 Asia/Shanghai
- [Conflicting invocation trace errors](https://github.com/openai/openai-agents-python/commit/0b61afb89e726bc9d9e45b6a4d6299d4020a9b6e), OpenAI, committed 2026-12-09T22:28:34Z = Dec10 06:28:34 Asia/Shanghai
两项来源均于 12 月 10 日按固定提交读取；只检查源码和测试定义，上游测试及已安装 SDK 均未运行（`NOT_EXECUTED`）. 两个提交来自同一发布方，不构成独立佐证
来源是 OpenAI 官方项目提交 “Let apps identify pending tool approvals that cannot run again”，作者身份沿用固定 Git 提交，不将源码提交冒充新论文或定理；实现快照为 2cfb142f
实际提取机制是先验证当前待审批对象的归属与调用指纹，再观察 executed 且未 completed 的记录；过期／歧义归属不是普通 None 返回；冲突追踪来源还保留已有错误并重新抛出校验异常

### 本轮自定义不变量与行为边界
定义 O=(run, owner-scope, call-id, fingerprint, executed-marker, committed-output)，E=(receiver, operation, target-incarnation, effect-receipt)
实际四行本地控制中，存在相同 marker=true、output=false，但接收端行数分别为 0 与 1 的两个状态，因此在所声明控制中，这个弱投影不是单射；只读这两个位的全判定规则不能同时正确还原两种效果
这是本轮自定义反例论证，不是归于论文作者的公式；本地 SQLite 回执只对其本地表有权威，外部效果仍需各自 authority 和 freshness

### 架构映射、局限与初学者类比
将观察器、审批 authority、调用执行器和接收端对账保留为独立接口，行动前解析 owner scope，过期和歧义状态作为独立错误处理
类比：包裹显示“处理中”，既不是收件签名，也不是再发一件的许可
Mapping: CONCEPTUAL_MAPPING；Implementation: NOT_ADOPTED；Validation: LOCAL_COUNTERCONTROL_ONLY，vendor SDK 和生产 authority NOT_TESTED；Evidence: OFFICIAL_PROJECT_SOURCE，一条发布者来源链
不晋升 Verified Core，不宣称同行评审或普遍恢复定理；后续固定 SDK、嵌套审批、被中断 hooks 与权威 receiver，W50 和十二月 OPEN，双语不是独立复验

<a id="2026-12-10-evidence-boundary"></a>
## 2026-12-10 非定时研究维护｜追踪关联不等于效果验收

**研究身份和范围**：截至 2026-12-10 Asia/Shanghai 的按需文献维护；[固定主分支基线](https://github.com/lostlight530/agent-foundations/commit/10d6c76e9787424104ba57bd478ddd9388efe0cb)；[上游发布说明](https://github.com/openai/openai-agents-python/releases/tag/v0.27.0)（版本化的一手发布）；[归属声明图谱](../../FOUNDATION/TOOLS.md#2026-12-10-evidence-boundary). 中英文为同一证据解释，不计周期交付或独立复验

**观察**：0.27.0 发布说明记录了 Realtime 工具起止事件的调用 ID，以及追踪处理器主动订阅才获得的 ID；处理器收到不等于共享 span 导出含有该字段. 能否关联取决于实际留存且有权限使用的投影，不能只看有没有追踪

**对照方法**：调用 ID 与执行归属及运行作用域绑定；投影省略它时保留未关联状态，并把起止事件关联和效果验收分开. 变更操作需关联目标代际与预期效果的接收侧回执，否则报告结果未知，不默认安全重试

**反例与复验**：两条追踪都能配对而接收端只落地一次效果；反过来，共享导出缺少 ID 也不能证明没有调用. 这是对已有 12 月 10 日执行标记分析的来源投影补充，不是新的实验或回执

**证据状态**：Claim: SOURCE_BOUNDED；Evidence: PUBLISHER_RELEASE_NOTES；Mapping: COMPARATOR_ONLY；Implementation: NOT_ADOPTED；Validation: DOCUMENTARY_REVIEW_ONLY. 没有运行上游，也不纳入 Verified Core


## 2026-12-11 Native Daily — 历史敏感的权限上限

System Container: Tool System. Producer: Codex. Checked: 2026-12-11 00:45:13 UTC.
来源：Simon Parkinson、Zhipeng Wang、Mustafa Mustafa，[Towards Elastic Least Privilege for Agent Planning](https://arxiv.org/html/2610.40981v1)，arXiv:2610.40981v1，2026-10-29，已读 3.2、3.8 节，旧论文的新阅读，不冒充今日发表.

问题：当前权限回落不等于已读信息消失，方案保留会话历史属性，约束 integral(e_t dt) <= b_start + refill_rate * duration + topups，依赖完整凭据覆盖、正确标签与有界撤销，约束定价暴露而非损害，示意模拟不是部署验证.

架构映射 DESIGN_CANDIDATE：活动授权与信息标签分开，过期不重置后者，私有读取权限收回后内容仍可能留在上下文，如归还借书证不抹去已读知识.

跨容器问题：Memory 保留与 Collaboration 转发可能破坏会话销毁假设，尚无组合定理，证据 PAPER_ONLY，实现和测试 NOT_EXECUTED，公式不是仓库源码，不进入 Registry 或 Verified Core.


## 2026-12-15 — W50 周度编织，闭合归属期12-07至12-13

12-07 的持久化与效果区分、12-08 的执行见证、12-10 的标记投影、12-11 的历史敏感权限上限共同要求分别保留调用成员、当前授权与接收方效果回执. 三者不能互相推出. 反例：撤权后执行标记和历史效果回执仍存在，但均不授权新效果.

实际文档复核为12-15，逻辑W50为12-07至12-13. 保留12-14与12-15后续段落，但不计入W50产出. 既有归属容器段落原位复核，未迁移或删除独立包装文件. 四组双语是四个映射，不是八个独立来源. 来源发表、本地审阅、上游测试与本地合同测试分别记账；不新增来源登记、规范Claim或Verified Core准入.

CLAIM=PROPOSED; MAPPING=DESIGN_ANALOGY; IMPLEMENTATION=NOT_IMPLEMENTED; VALIDATION=NOT_TESTED for the proposed agent-system obligations. BOUNDED_WEEKLY_WEAVING_COMPLETED / OPEN_EMPIRICAL_GAPS. December remains OPEN. Documentary validation does not certify scientific validity.

## 2026-12-17 Native Daily — 保守参数不等于完整风险保证

System Container: Tool System. Claim ID: TL-20261217-STABILITY. Producer: Codex / GPT_NATIVE
来源：Drew Prinster, Clara Fannjiang, Ji Won Park, Kyunghyun Cho, Anqi Liu, Suchi Saria, Samuel Stanton, [Conformal Policy Control](https://arxiv.org/html/2603.02196v4), v4, revised2026-08-19; originally submitted2026-03-02. Sections4.1/4.2 read Dec17; not a new publication

定理4.2依赖损失函数可交换、有界损失、安全端点、K-Lipschitz损失与epsilon替换一个样本稳定性，结论为 E[L(new,lambda_hat)] <= alpha + K*epsilon. 非单调损失下，仅有参数不小于oracle不足以推出alpha有效性. 策略构造另在支持集假设下裁剪似然比并重新归一化

映射：工具风险标签需携带校准总体、所选行动策略、损失定义与稳定性义务. 低局部散度或摄入拒绝均不证明达到风险预算
反例：校准中平均更保守的参数，仍可能由不稳定选择规则选中窄损失峰. Memory复用、Collaboration分布变化与Architecture停止均需分别核验假设，不宣称组合定理
初学者类比：安全旋钮调大，仍需校准与敏感性前提成立
CLAIM=PROPOSED; EVIDENCE=PAPER_ONLY; MAPPING=DESIGN_CANDIDATE; IMPLEMENTATION=NOT_IMPLEMENTED; VALIDATION=NOT_TESTED
未复现论文实验，不进入来源注册或Verified Core. 中英文是一项映射，不是独立复验. 复验需要明确总体、损失、稳定性实测与固定策略. W51与十二月OPEN

## 2026-12-21 — W51 周度编织，归属期 12 月 14–20 日

四领域合计核对七个日期的输入，中英同行为配对正文. 复核基线 `0108aa5d34354fe92584a067f4c65b336a7c5506`. 十二月保持 `MONTH_OPEN`，不记新增基准执行与部署能力验证

**沿用的日期与来源**：Dec17 查阅 Conformal Policy Control v4 第 4.1–4.2 节. 保留损失定义、可交换性、有界性、安全端点及替换一项稳定性等前提，不把保守参数等同于完整证明

**关系结论**：架构域 Dec14–16 的评价对象和样本身份限制工具风险标签可以继承哪些数据. 协作域 Dec19 的重放准入是另一层条件，即使某个作用域内的风险标签有效，也不能替代当下授权或目标端回执. 不要从中推断控制平面已经执行，把前提不成立、效果不明和实现状态分开

[英文对应](../en/Tool_System.md)

## 2026-12-27｜请求接受不等于效果完成

RFC 9110 §15.3.3 将 HTTP 202 定义为已接受处理而非已完成，处理最终可能不发生，HTTP 不提供异步重发状态码的机制，响应码不代表授权或结果验收

2026-12-26T16:15:32Z 构造六个同为 202 的有限反例：待处理、终态拒绝、同任务新鲜成功且效果可观测、其他任务成功、陈旧成功、完成但效果未知，仅按状态码判定 6/6 放行，要求任务标识匹配、新鲜终态成功并有直接效果证据则仅 1/6 放行

这是有限构造反例，不是现实频率估计

请求与任务范围、状态观测时间、终态、效果回执与人工验收应独立保存

本次未执行真实 HTTP 服务或 Agent 运行时

CLAIM=PROPOSED; EVIDENCE=PRIMARY_STANDARD_AND_CONSTRUCTED_FINITE_CONTROL; MAPPING=DESIGN_ANALOGY; IMPLEMENTATION=NOT_IMPLEMENTED; VALIDATION=NOT_TESTED (Agent system)

[RFC 9110 §15.3.3](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.3)

## 2026-12-28 — W52 周度编织，归属期 12 月 21–27 日

日历覆盖七个日期，四个专业 owner 的中英版本按同一科研身份配对，实际固定源码 `1bcc56a827f2d45971679416c14646af599dd80a`，A2 后最新 main `2b0e2359a18ab96859b1da6c638e3d20ca73a2e3` 已固定，八个 owner Blob 与旧 pin 一致；本次为已有科研证据的独立文档综合，不冒充原始日度生产，十二月保持 `MONTH_OPEN`

**继承与联系** 12 月 27 日 RFC 9110 §15.3.3 与六个设定世界表明相同 202 响应无法确定任务身份、时效、终态及效果，单看状态接受 6/6，要求任务匹配、新鲜终态与直接效果观测的规则接受 1/6；26 日 If-Match 以及 24 日非幂等重试分别研究同一规范下不同问题，工具响应是传输协议观测，不等于行动归属、权威缺失或效果接受；响应身份、目标回执、读取新鲜度和当前授权分列，同一标准谱系不等于三个独立实证复现

本节仅建立关系并保留反例，不新增实际运行、Verified Core 提升或自然月结论，科研验证状态沿用各原始记录

[英文版本](../en/Tool_System.md)

## 2026-12-30 — 来源等价键不证明动作身份相同

研究身份：foundations/research/daily/2026-12-30/source-key-equivalence · 北京逻辑日期 2026-12-30 · 维护者授权的有界本地源码研究，非历史科研重放

固定实现来源：[FOUNDATION/validate.py](https://github.com/lostlight530/agent-foundations/blob/f8d5f66ac18cd3f7fa41a98b7f2c5846e131f9d0/FOUNDATION/validate.py)，Blob `4cf8a2da3a03d0b3c2cac684ddc5d19ac416e782`；实际观察 2026-12-29T16:04:04.928Z UTC；文档验证器将 arXiv 来源规范化为论文基础标识，其他来源生成规范化 Identifier 和 URL 键；URL 片段及路径末尾斜杠被移除，查询参数保留；这有助于避免重复登记，但来源键不是授权令牌、版本身份或端点动作回执

CPython 3.12.16 内存对照实际执行固定源码，获取字节的 Git Blob 已独立重算核对；六个合成输入块：arXiv v1/v2 产生相同论文键；同一路径的两个 URL 片段产生相同键集合；a=1 与 a=2 查询生成不同 URL 键，但共享 identifier:other；四项断言全部通过；本次只检查 `canonical_source_keys` 函数，未执行完整验证器或实际部署 Agent

设计上应区分用于文献去重的键与版本特定证据获取和效果归属；arXiv 后继版本可以改变结论而不改变登记身份；URL 片段可改变引用锚点而不改变规范化 URL；不同查询仍可能在独立的 Identifier 键发生碰撞；去重索引之外分别保管原始获取版本、引用锚点、主体／操作及回执身份；本对照未证明以上输入是实际生产事故，也未证明所有 URL 与标识均可安全规范化

CLAIM=PROPOSED；EVIDENCE=FIXED_LOCAL_SOURCE_AND_BOUNDED_CONTROL；MAPPING=DESIGN_ANALOGY；IMPLEMENTATION=NOT_IMPLEMENTED（Agent 动作控制）；VALIDATION=NOT_TESTED（Agent 运行时）；不改变可验证核心状态或外部论文主张

[英文对应](../en/Tool_System.md)


## 2026-12-30 原始论文重读｜当前解释

本地隐私上下文 bandit 研究保留于 Jules 共同署名提交 [0def85e](https://github.com/lostlight530/agent-foundations/commit/0def85e368ced66748ad08422fd82f627ab13456)，[S66 v1 定理 3.2 与定理 4.7](https://arxiv.org/html/2404.09413v1) 中算法 1 满足论文自身的本地差分隐私定义，遗憾界依赖估计器成功条件，定理 4.7 使用指定的 epoch 长度及分层隐私线性回归参数，显式上界包含时间跨度指数 1/2+2β，且依赖隐私参数 α、动作数量与特征维度，这是特定统计学习问题而非工具调用授权、任意文本保密、提示注入防护或 API 正确性；历史 ToolChain* S43 作者字段现已按八位作者纠正，S59 真实论文作者为 Afsharrad、Oftadeh、Moradipari、Lall 而非之前登记的两位作者，工具策略仍需要独立界定授权与动作效果，本仓未实现论文隐私估计器或真实授权执行器

参见[领域文献复核](../../FOUNDATION/TOOLS.md)与[现行来源登记](../../FOUNDATION/SOURCES.md)，原研究段落保持原始交付状态，本节是后续文献复核，不是历史执行或本地实现


## 2026-12-31 — W53 2026年度侧周度编织（AS_OF，12月28–31日）

ISO自然周12月28日至1月3日仍为 OPEN；截至实际部分日截点 2026-12-31T14:37:40.558+08:00，2026年度侧记录覆盖四个逻辑日期，不宣称自然周或末日已闭合；固定核对基线 `5c889339b1ff858e2fe6fcdedd581c53ee194375`，此前 W52 [#617](https://github.com/lostlight530/agent-foundations/pull/617) 仍为其独立闭合周期；中英文为成对文档输入而非独立确认

**继承日期输入：** [12月28日协作](https://github.com/lostlight530/agent-foundations/blob/eb48123ffd5032000c317ce34978a7f309318743/docs/zh/Collaboration_System.md) · [12月29日记忆](https://github.com/lostlight530/agent-foundations/blob/a302a6324707321d16496d7ddc544b77be4d5dec/docs/zh/Memory_System.md) · [12月30日工具](https://github.com/lostlight530/agent-foundations/blob/f8a767ae901560a81d2c6192462291a5086afcc1/docs/zh/Tool_System.md) · [12月31日记忆](https://github.com/lostlight530/agent-foundations/blob/2721298ab19fe80d94ce91438c8645b7bd7d99a9/docs/zh/Memory_System.md)；**关系：** 12月30日固定 `canonical_source_keys` 实际函数、六组构造输入及四项断言仅支持有界文档规范化控制。arXiv 论文键忽略版本，URL fragment 被去除，而不同 query 参数仍保留不同 URL 键；不因此确定行动回执或有效权限。28日取消观测与31日新鲜度区分同样把协议/查找判断与实际效果分离，应分别保留原来源版本与锚点、操作与执行主体身份、当前权限、独立观测终态与效果状态

原声明及证据状态保留；不新增运行时测试、生产执行、外部复现或 Verified Core 晋升；十二月 `MONTH_OPEN`，2027年度侧1月1日至3日排除，完整 W53 结论 NOT_DUE；[十二月战略蓝图](../monthly/2026-12-strategic-blueprint.md) · [英文对应](../en/Tool_System.md)


## 2027-01-01 Native Daily — 问题类型、发生实例与实际动作效果的身份分离

**任务与证据** `foundations/research/daily/2027-01-01/problem-type-occurrence-effect`，北京时间 1 月 1 日，一手来源实际读取 UTC 2026-12-31T16:17–16:18Z，基线 main `c763ac8576664e5fad52b3eff346a6a57ba867b0`，Tree `d1cceea8c58f146f75492b0f9a09d61fca4cdca2`，中英两份是同一来源核对身份，不计作两次复现；经授权的前瞻 Native 文档研究，不是历史调度任务

**一手规范** M. Nottingham、E. Wilde、S. Dalal，[RFC 9457 — Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html)，2023 年 7 月，Standards Track，替代 RFC 7807；实读官方 HTML §§3.1.1–3.1.5 与 3.2：解析后的 URI 标识问题类别，实例 URI 用于标识某次具体问题；对象内状态字段供参考，实际 HTTP 响应仍是协议观测；人类可读 detail 并非稳定机器身份字段，未知扩展字段应忽略，相对 URI 的解析取决于文档基准位置；这些是接口语义，不规范工具动作实际效果、重试授权或事务回滚

**有限反例** CPython 3.12.16 在 UTC 16:17:52–53Z 使用两个构造基准 URI `https://api.example.test/foo/bar/123` 与 `https://api.example.test/widget/456`，`urllib.parse.urljoin` 将同一相对拼写 `problem-type` 分别解析为 `.../foo/bar/problem-type` 与 `.../widget/problem-type`；绝对类型 URI `https://api.example.test/types/outcome-unknown` 两处解析相同；根相对实例 `/instances/a` 两处相同，而 `/instances/b` 不同；四项比较断言通过，退出码 0；仅为自定义 URI 输入，无 HTTP 请求、实际外部故障或工具效果测量

**系统映射** 分别保留请求及尝试身份、传输回执、有效基准 URI、解析后问题类型、可取得的实例身份及独立动作效果状态；同一问题类型或实例 URI 都不能证明动作实际失败或当前重试已授权；应通过明确尝试与实例关联，再用目标效果回执核对，缺少权威终态仍维持 UNKNOWN；延伸已有 Tools 中响应接受与真实结果的区别，错误分类不等于效果验收；是 AF-TOOL-001/004/006 的候选映射，不是已经部署的解析器或核心 Schema 变更

CLAIM=PROPOSED；EVIDENCE=PRIMARY_STANDARD；MAPPING=DESIGN_ANALOGY；IMPLEMENTATION=NOT_IMPLEMENTED；VALIDATION=NOT_TESTED（Agent 系统）；有限 Python URI 控制不能验证 Agent Runtime；仓库验证器退出码 0，首轮只读测试因不可用临时目录出现 2 个子测试错误（15 个命名测试），UTC 16:18:07Z 隔离可写环境重跑 15/15，退出码 0；不新增规范 Sxx 或 Verified Core 晋升，不新增调度执行，不关闭 W53 或一月自然月，[英文对应](../en/Tool_System.md)
