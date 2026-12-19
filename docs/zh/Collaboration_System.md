Warning: truncated output (original token count: 73643)
Total output lines: 3272

# 智能体协作系统：基于完全去中心化图谱优化 (DecDPO) 的分布式收敛

## English technical counterpart and source boundary / 英文专业对应

**English:** Decentralized coordination, message agreement, graph convergence and factual correctness are distinct properties with different oracles, the historical DecDPO proposal and spectral graph analogies do not establish a deployed consensus runtime, guaranteed convergence or independent scientific verification

**中文：** 去中心化拓扑、消息一致、持久状态收敛与事实正确必须用不同指标验证，不能从 DecDPO 理论类比、单一谱指标或重复研究叙述推出全局正确答案

**Canonical claim owner / 规范性 Claim 归属:** [`FOUNDATION/COLLABORATION.md`](../../FOUNDATION/COLLABORATION.md) specifies the claim IDs, source identity, implementation and validation states independently from the historical prose / 历史理论与运行现状不能合并

**Full English research companion / 英文专业研究原文:** [Collaboration_System](../en/Collaboration_System.md), preserves the long-form parallel study and its dated caveats / 英文长篇独立保留原始研究范围与来源，不因翻译视作跨 Agent 实验执行


> **2026-11-15 当前专业研究纠偏**：下文关于必须全面废弃中心架构、DecDPO 必然使所有 Agent 一致、达成共识即得到正确答案的表述，属于历史候选理论或超出证据范围的推广，当前 [FOUNDATION/COLLABORATION.md](../../FOUNDATION/COLLABORATION.md) 以 AF-COLLAB-001 保留拓扑取舍的反证，以 AF-COLLAB-006 明确 **agreement != factual correctness**；本仓未实现多 Agent 消息传输、共识运行时或分布式正确性验证

## 当前研究深化：消息共识、状态收敛与事实正确性

描述协作系统时应保留参与者/模型身份、Harness 版本、通信拓扑、消息时序、失败/网络分区假设、来源血缘及独立事实评价，数学状态迭代的收敛、群体消息的表面一致性、真实命题的正确性是三个不同对象；高一致性可与高度一致的错误共存，中心化和去中心化各有可用性、延迟、可观测性与信任成本，不能无条件推导一个方案优于所有方案

**反例：**多个 Agent 共享同一错误来源并相互复述，群体一致性可能上升而真实性下降，要检验普遍化论断，至少控制任务和评分，分别改变拓扑与来源污染，保留论文定理的假设、对象与实际实验数据，本仓的 Claim/Source 映射是研究文档，不是已运行的分布式协议

---

> **当前五轴校准 — 2026-08-28；** 历史生成标签继续可见；`CONCEPTUAL_MAPPING` 当前解释为 `DESIGN_ANALOGY`，实现字段的 `EVIDENCE_INSUFFICIENT` 解释为 `REFERENCE_ONLY`，测试字段解释为 `NOT_TESTED`；Evidence Level 与 Source Surface 独立判定；参见[长期维护契约](../../FOUNDATION/MAINTENANCE.md)；

> **2026-08-31 来源身份校准：** 08-29 的 epsilon-MATS 研究块统一解析到已有 canonical source S25（arXiv:2312.15549v1，AAAI 2024）；这是文档继承，不是新来源，也不是独立佐证；

## 当前仓库实现与证据边界（源码校准，2026-11-15）

**文档类别：** 去中心化拓扑、群体学习与协作收敛的长期理论研究，不是已部署的多 Agent 通信或共识运行时，当前权威以 [FOUNDATION/COLLABORATION.md](../../FOUNDATION/COLLABORATION.md) 的 `AF-COLLAB-001..006` 为准，尤其是拓扑权衡（001）、共识对象必须明确（005）、共识不能推出事实正确性（006），本仓没有消息传输、共识协议、分布式任务仲裁或实测群体行为的本地实现

**关键校准：** 去中心化可以消除某种集中依赖，却不能天然消除错误来源在邻居之间传播、授权漂移、拜占庭行为和共同错误判断，旧文档采用“彻底废弃中心化”的表达，应当作为当时的设计偏好，而不是当前验证核心对所有架构作出的普适裁决；`AF-COLLAB-001` 已保存中心/分层与去中心化拓扑各有权衡的反例

**研究问题：** 必须明确比较的共识对象究竟是参数、复制状态、任务拥有权、证据充足性，还是事实正确性，特定图模型与表格策略下的收敛定理不自动扩展到 LLM 团队，即使多 Agent 输出高度一致，也可能共同基于错误前提，本段未执行群体运行实验，不提升原文中任何伪代码的实现和验证状态


## 0. 导读与核心速览 (For Beginners)

**这是什么？**
当一个任务太复杂，一个智能体搞不定的时候（比如开一家公司，需要 CEO、CTO、CFO），我们就需要多个智能体协作；
但是，现在的多智能体系统通常会有一个“中心服务器（Central Server）”来汇总大家的意见；如果这个中心服务器死机了，或者做出了错误的判断，整个团队就瘫痪了，这叫做单点故障（SPOF）；
为了彻底消灭这个致命弱点，我们全面废弃了中心化架构（如联邦学习），采用了一种叫做“纯去中心化图谱优化（DecDPO）”的技术；

想象天上飞过的一群大雁，它们并没有一个“雁王”在用喇叭发号施令，但是每只大雁只要看看离自己最近的几只伙伴的距离，整个雁群就能奇迹般地保持完美的阵型，飞跃千山万水而不散；我们就是用图论和矩阵数学，赋予了智能体这种神奇的“雁群本能”；

---

## 1. 理论基础与背景：中心化的终结与 DecDPO 的崛起

在传统的多智能体协作（如早期联邦学习框架）中，通常存在一个处于绝对权威地位的中心参数服务器（Parameter Server）；所有的局部智能体都必须将自己的梯度或思考结果上传给这个中心，由中心计算平均值后，再向下广播新的指令；
* **致命缺陷**：这种架构带来了绝对的单点故障（SPOF）；在关键任务环境（航天、去中心化金融）中，把身家性命系于一个中心节点是极其脆弱的；

我们的架构强制规定：**彻底废弃一切中心化架构（如联邦学习），全面拥抱去中心化分布式优化（Decentralized Distributed Optimization, DecDPO）**；

在 DecDPO 中，智能体被排列在一个对等网络拓扑中（一张无向图或有向图）；一个智能体**只允许和它拓扑结构上相邻的邻居**通信；没有中心，没有全局广播，没有任何一个节点能掌握全系统的状态；

---

## 2. 核心机制

### 来源详情
- **Title:** TAPE: Leveraging Agent Topology for Cooperative Multi-Agent Policy Gradient
- **Authors:** Xingzhou Lou, Junge Zhang, Timothy J. Norman, Kaiqi Huang, Yali Du
- **URL:** https://arxiv.org/abs/2312.15667
- **Version:** v3
- **Date:** 2023-12-25
- **Selection Reason:** 引入了拓扑感知的策略梯度，解决了去中心化智能体如何通过局部通信图而不是中央控制进行协调的问题；

### 原始问题
在协作多智能体系统中，标准的策略梯度要么同等对待所有智能体，要么依赖于中心化的评论家（critic），忽略了智能体之间自然存在或受限的通信拓扑；智能体如何利用底层的通信图（拓扑结构）来高效学习最优的协作策略，而不需要完整的状态可见性或无结构的全局通信？

### 核心假设
- **Erdős–Rényi 拓扑:** 理论上的收敛保证明确假设通信图遵循 Erdős–Rényi 随机图结构；
- **表格表示 (Tabular Expressions):** 收敛界是在假设策略和价值函数采用表格表示的情况下建立的；
- **局部可观察性:** 智能体只能观察其局部状态，并与拓扑图中的直接邻居进行通信；



### 边界与收敛
- **收敛保证:** 在表格表示和特定的拓扑条件（Erdős–Rényi）下，去中心化的策略梯度收敛于真实目标的驻点；
- **拓扑瓶颈:** 收敛速度受到通信图的谱特性（代数连通度）的限制；

### Scope and limits / 范围与局限:
- **拓扑限制:** 理论保证在很大程度上依赖于特定的随机图模型和表格设置，这可能无法直接转化为任意的或高度动态的深度神经网络架构；
- **消息开销:** 虽然它避免了中心化的评论家，但通信复杂度仍然随着邻域大小和消息维度而增加；

### 架构映射
- **系统容器:** Collaboration System
- **映射状态:** `CONCEPTUAL_MAPPING`
- **架构意义:** 去中心化的多智能体架构应该将通信拓扑明确地纳入其学习和决策过程中；智能体应根据邻居的结构重要性来权衡其更新，而不是平等地对待所有对等方；

### 0基础业务通俗类比 (For Beginners)
想象一家大公司试图推出一款新产品；如果每个员工都试图与其他所有人交谈（全局通信），那将是一场混乱；如果他们只听从 CEO 的（中心化），就会失去局部背景；
TAPE 提出了一种结构，员工只与他们的直接团队成员和相邻部门（他们的“拓扑”）进行沟通；通过学会重视这些特定邻居的意见，每个部门都可以在局部调整其策略；数学证明了如果组织架构连接得足够好，这些局部调整最终将引导整个公司实现协调一致、最优的产品发布，而不需要一个中央老板来微观管理每一个细节；


## Weekly Document Cascade & Conflict Audit

- 本周文档级联编织 (Weekly document cascade weaving)
  - 编织了“马尔可夫势博弈的独立自然策略梯度”、“基于拓扑的多智能体策略梯度 (TAPE)”、“组合高斯过程赌博机的贝叶斯分析”以及“包含贝叶斯智能体的防复制老虎机机制设计”的理论、类比与源码分析；
- 动态演进映射 (Dynamic evolution mapping)
  - 将 TAPE 映射到局部邻域协同的协作策略；
  - 将组合变动高斯过程赌博机映射到协作系统中的任务分配模块；
  - 将防复制老虎机机制设计映射到确保协作完整性和防止智能体动作垃圾邮件；
- 跨方向范式冲突审计 (Cross-direction paradigm conflict audit)
  - 马尔可夫势博弈的独立自然策略梯度：COMPATIBLE（兼容）；去中心化的独立优化完全符合协作系统避免单点瓶颈的目标，且不与记忆或工具执行冲突；
  - TAPE：COMPATIBLE（兼容）；基于拓扑的联盟学习机制支持有界邻域合作，不违反架构原则；
  - 组合变动高斯过程赌博机：COMPATIBLE（兼容）；在概念上支持任务分配边界对抗最优分配，且没有全局通信冲突；
  - 防复制老虎机机制设计：COMPATIBLE（兼容）；防止智能体动作垃圾邮件增强了协作系统的鲁棒性，且不与其他容器冲突；
- 来源迁移记录 (Source migration record)
  - 成功迁移了 2310.09727v2 (独立 NPG)、2312.15667v3 (TAPE)、2312.12676v3 (组合变动高斯过程赌博机) 和 2312.16896v2 (防复制老虎机机制)；注意：由于 "稀疏超图上的多智能体 Thompson 采样" (arXiv:2312.15549v1) 的 Daily Chunk 与本文件中现有的来源记录重复，其包装器被移除，未进行冗余编织，以保持来源的唯一性（MISSING_SOURCE 作为重复项解决）；
- 双语对齐状态 (Bilingual alignment status)
  - SEMANTICALLY_ALIGNED_ON_CHECKED_FIELDS

### 间歇性故障与恶意传输下的多智能体弹性共识（扩展版）

- **System Container:** Collaboration System
- **Frontier Source:** arXiv:2403.17907v1, "Multi-Agent Resilient Consensus under Intermittent Faulty and Malicious Transmissions (Extended Version)"
- **Authors:** Sarper Aydın, Orhan Eren Akgün, Stephanie Gil, Angelia Nedić
- **Publication Date:** 2024-03-26
- **URL:** https://arxiv.org/abs/2403.17907
- **Original Problem:** 论文解决了在间歇性故障和恶意攻击（对手可能战略性地拒绝传输以保持未被检测）存在的情况下，多智能体共识的弹性问题；
- **Core Assumptions:**
  1. 假设1 (`as_trust`)：合法智能体 $i \in \mathcal{L}$ 接收到的恶意和合法传输的期望值是恒定的，满足 $c_j = \mathbb{E}(\alpha_{ij}(t)), j \in \mathcal{N}_i^m$ 且 $d = \mathbb{E}(\alpha_{ij}(t)), j \in \mathcal{N}_i^\ell$，其中对于所有 $j \in \mathcal{N}_i^m$，有 $d-c_j > 0$；
  2. 合法智能体诱导的子图是连通的；
- **Mathematical Mechanism:** 合法智能体在观察窗口 $T_0$ 内维护聚合信任变量，基于 $\xi>0$ 和 $\gamma \in (0.5, 1)$ 随时间在合法和恶意源之间建立不断增长的分离度；
- **Convergence Bound (Theorem 1 - `thm_dev`):** 明确限制了与名义共识的最大偏差；给定置信度水平 $\delta > 0$ 和 $T_0 > (\frac{\xi}{\lambda})^{1/(1-\gamma)}$，最大偏差严格受到 $\Delta_{\max} (T_0,\delta)$ 限制的概率至少为 $1-\delta$，其中 $\Delta_{\max} (T_0,\delta)= 2(\frac{2\eta} {\delta} g_{\mathcal{L}}  (T_0)+ \frac{\eta} {\kappa \delta} g_{\mathcal{M}}(T_0))$；
- **Applicable Scope:** 需要对尝试注入数据的对抗节点具有弹性，同时保持良性节点间连通性的多智能体共识环境；
- **Limitations:** 误差界限假设对恶意智能体有固定的最小期望信任优势，如果恶意节点在短窗口内完美模仿合法分布，该优势可能会减弱；
- **Agent Architecture Mapping:** CONCEPTUAL_MAPPING；在概念上可以通过自适应信任窗口支持多个智能体实例之间稳健的状态同步；
- **Repository Implementation Status:** EVIDENCE_INSUFFICIENT
- **Repository Test Status:** EVIDENCE_INSUFFICIENT
- **Paper Evidence Status:** VERIFIED_FROM_LATEX_SOURCE
- **Architecture Mapping Status:** CONCEPTUAL_MAPPING
- **Beginner Analogy:** 想象一群人试图就一个方向达成一致；有些人暗中试图误导这群人，但他们无法在不被抓到的情况下不断撒谎；如果诚实的人等待足够长的时间（$T_0$），在完全承诺之前观察每个人的记录，他们可以在数学上保证达成近乎完美的协议，从而限制说谎者可能造成的最大干扰；

### 动态有向图上的离散分布式优化

- **System Container:** Collaboration System
- **Frontier Source:** arXiv:2311.07939v2, "Discretized Distributed Optimization over Dynamic Digraphs"
- **Authors:** Mohammadreza Doostmohammadian, Wei Jiang, Muwahida Liaquat, Alireza Aghasi, Houman Zarrabi
- **Publication Date:** 2023-11-14
- **URL:** https://arxiv.org/abs/2311.07939
- **Original Problem:** 经典的分布式多智能体优化假设连接是静态的且权重固定（通常需要复杂的双随机矩阵）；当智能体移动或链路故障时，维持随机权重计算成本高且容易出错，导致系统失去同步或无法优化；
- **Core Assumptions:**
  - 基础的动态网络拓扑是权重对称且平衡的（WB 条件）；
  - 在切换拓扑下是强连通的动态网络；
  - 代价函数是连续可微且强凸的；
- **Mathematical Mechanism (核心更新公式):**
  在离散时间步 $k$，步长为 $\eta$，跟踪参数为 $\alpha$ 时，智能体 $i$ 的连续时间分布式优化的离散化版本为：
  $\mb{x}_i(k+1) = \mb{x}_i(k) - \eta \sum_{j=1}^{n} w^q_{ij}(\mb{x}_i(k)-\mb{x}_j(k))-\alpha \mb{y}_i(k)$
  $\mb{y}_i(k+1) = \mb{y}_i(k) - \eta \sum_{j=1}^{n} a^q_{ij}(\mb{y}_i(k)-\mb{y}_j(k)) + \boldsymbol{\nabla} f_i(\mb{x}_i(k+1))-\boldsymbol{\nabla} f_i(\mb{x}_i(k))$
- **Convergence or Behavioral Bound:**
  只要 $\alpha$ 满足基于未扰动矩阵的谱范数和最小特征值的明确上界，且离散时间步长 $\eta$ 满足 $\eta < \min_{2\leq i \leq 2n,1\leq j\leq m} \frac{2 |Re\{\lambda_{i,j}(\alpha)\}|}{|\lambda_{i,j}(\alpha)|^2}$（确保离散系统除必需的为 1 的特征值外，所有特征值严格位于单位圆内），该分布式算法将动态收敛至全局最优解；
- **Application Scope:**
  移动多智能体系统，经历链路移除（丢包）的易变通信网络，分布式分类以及分布式支持向量机（D-SVM）；
- **Limitations:**
  理论保证严格要求对称权重平衡条件即使在链路移除后依然成立；它需要适当选择步长 $\eta$ 和 $\alpha$，因为较大的值会将特征值移出单位圆外导致不稳定；
- **Architecture Mapping:** DESIGN_CANDIDATE；该算法在理论上可以支持 Collaboration System 中易变多智能体网络上的分布式学习，因为它消除了实时重新设计随机权重的需求；
- **Repository Implementation Status:** EVIDENCE_INSUFFICIENT
- **Repository Test Status:** EVIDENCE_INSUFFICIENT
- **For Beginners: Practical Analogy:**
  想象一队侦察兵在测绘一片大森林；他们需要就一张全局地图达成一致，但只能与附近的侦察兵交谈；有时他们的对讲机出现故障，或走出了通讯范围（动态网络）；旧方法要求他们每次对讲机故障时都要停下来，仔细重新计算每个人声音的信任度（双随机权重）；这种新方法让他们只需同等倾听能听到的人（权重对称），确保他们最终仍能画出完全相同的最佳地图，只要他们更新地图的速度不要太快（有界的步长 $\eta$）；
- **Evidence Status:**
  - Paper Evidence Status: VERIFIED_FROM_LATEX_SOURCE
  - Architecture Mapping Status: DESIGN_CANDIDATE
  - Repository Implementation Status: EVIDENCE_INSUFFICIENT
  - Repository Test Status: EVIDENCE_INSUFFICIENT

：在谱间隙 (Spectral Gap) 上的收敛

### 基于核化多臂老虎机的分布式优化

> **当前五轴解释（2026-08-28）：** Claim State `SUPPORTED`；Evidence Level `E4_PREPRINT`；Source Surface `ABSTRACT_SUPPORTED`；Mapping State `DESIGN_ANALOGY`；Implementation State `REFERENCE_ONLY`；Validation State `NOT_TESTED`；Canonical Source `S35`；作者为 Ayush Rai、Shaoshuai Mou，来源身份为 arXiv:2312.04719v1；本批注未重新认证下方历史公式/定理转录；RKHS 范数、连通网络、遗憾与通信假设仍限于论文范围，不声明仓库实现或复现；

- **System Container:** Collaboration System
- **Frontier Source:** *Distributed Optimization via Kernelized Multi-armed Bandits* (arXiv:2312.04719v1, 2023-12-07)
- **原始论文问题:** 去中心化网络中的全局优化问题，其中局部奖励函数是非凸的、未知的且评估成本高昂，要求智能体在不共享其私有局部函数、估计值或动作的情况下，仅使用带噪声的老虎机反馈来协作最大化局部函数的平均值；
- **核心假设:** 每个智能体的局部未知目标函数在再生核希尔伯特空间（RKHS）中具有较小的有界范数，并且通信图是连通的；
- **数学机制:** 多智能体 IGP-UCB（MA-IGP-UCB）算法利用通信网络上的运行共识来估计核化函数的全局置信上限，从而通过图的 Perron 矩阵的谱特性有效地限制累积遗憾；
- **公式与代码分类:**
  - **收敛界:** 对于完全连通图，该算法以高概率实现 $\tilde{\mathcal{O}}(\sqrt{T}(B\sqrt{\gamma_T}+\gamma_T))$ 的遗憾界；对于一般连通图，累积遗憾受限于：
    $$ R(T) \leq 4\beta_T \left(N+ \frac{2(N-1)N|\lambda_2|}{1-|\lambda_2|}\right) \sqrt{4T\lambda\gamma_T} + \frac{N(N-1)B|\lambda_2|^{2}}{1-|\lambda_2|} + 4B $$
    其中 $\lambda_2$ 是图 $\mathcal{G}$ 的 Perron 矩阵的第二大特征值（绝对值）；
- **适用范围:** 需要在任意连通图上进行全局函数优化的分布式机器学习和传感器网络，其中本地智能体不能或不愿共享私有局部观测和动作；
- **局限性:** 由于通信延迟，单步算法的遗憾界与 $N^2$ 的缩放关系较差；多阶段延迟扩展（MAD-IGP-UCB）将其降低到 $N$，但代价是智能体在各个阶段固定动作，从而在延迟区间内产生恒定遗憾；
- **Agent 架构映射:** CONCEPTUAL_MAPPING；为 Collaboration System 提供了一种机制，多个智能体可以完全通过交换其局部代理模型的置信上限来优化共享的全局任务，从而避免集中式数据池化；
- **仓库实现状态:** EVIDENCE_INSUFFICIENT
- **仓库测试状态:** EVIDENCE_INSUFFICIENT
- **证据状态:**
  - Paper Evidence Status: VERIFIED_FROM_LATEX_SOURCE
  - Architecture Mapping Status: CONCEPTUAL_MAPPING
  - Repository Implementation Status: EVIDENCE_INSUFFICIENT
  - Repository Test Status: EVIDENCE_INSUFFICIENT

### 去中心化随机梯度追踪 (DSGT)
"High-Probability Convergence in Decentralized Stochastic Optimization with Gradient Tracking" (arXiv:2605.00281v1)；选择该理论是因为它为没有中心节点的去中心化网络提供了极其严谨的收敛边界证明，彻底摒弃了概率黑盒；
论文证明了去中心化随机梯度追踪（DSGT）算法能实现高概率收敛，误差项 $X_t$ 超出阈值的概率被严格约束：$\mathbb{P}\bigg(X_{t}>\frac{\log(\nicefrac{{1}}{{\delta}})}{t^{\beta}}\bigg)\leq\delta$；消除异构数据偏差的核心在于追踪变量的数学更新规则：
  - 追踪器更新 (Tracker Update)：$\mathbf{y}^{t} = \mathbf{W}(\mathbf{y}^{t-1} + \mathbf{g}^{t} - \mathbf{g}^{t-1})$
  - 模型更新 (Model Update)：$\mathbf{x}^{t+1} = \mathbf{W}(\mathbf{x}^{t} - \alpha_{t}\mathbf{y}^{t})$

### Decentralized Block-Wise Adam Convergence
DECA: Decentralizing Block-Wise Adam for Efficient LLM Full-Parameter Fine-Tuning on Non-IID Data (arXiv:2606.03209v1). 选择此理论是因为系统将 Centralized Federated Learning 完全废弃，转向 Decentralized Distributed Optimization (DecDPO) 以消除单点故障 (SPOF)；
其核心证明了全局梯度的分布式动态追踪，消除黑盒随机性；提取的核心数学机制（局部参数更新与去中心化共识）为：
  $$ x^{[t,r+\frac{1}{2}]}_{i,k}=x^{[t,r]}_{i,k}-\gamma\cdot{\widehat{m}^{[t,r]}_{i,k}}\Big/{\left(\sqrt{\widehat{v}^{[t,r]}_{i,k}}+\epsilon\right)}. $$
  $$ x^{[t,r+1]}_{i,k}=\sum_{j\in\mathcal{N}_{i}}w_{i,j}x^{[t,r+\frac{1}{2}]}_{j,k}. $$

### 去中心化随机控制与收敛边界
arXiv:2605.00160v1《Approximations and Learning for Decentralized Stochastic Control and Near Optimal Finite Window Policies》；完美契合抛弃中心化参数服务器的 DecDPO 路线；
系统通过惩罚项严格约束了去中心化策略演化：$J(\gamma)=E^{\gamma}[\sum_{t=0}^{\infty}\beta^{t}c(x_{t},\mathbf{u_{t}})]$；从数学层面杜绝了无限散度；

### 网络化非线性系统的半全局输入延迟容忍去中心化优化
arXiv:2606.19871v1《Semiglobal Input-Delay Tolerance Algorithm for Distributed Nonconvex Optimization of Networked Nonlinear Systems》；该理论在网络输入延迟下，为去中心化非凸优化提供了确定性的收敛边界证明，完美契合我们废弃单点故障的纯去中心化分布式优化（DecDPO）范式；
该算法通过解耦非线性动力学和共识追踪，实现了输入延迟容忍的半全局收敛（IDTSC）；系统在数学上将李雅普诺夫函数的导数严格限制为：$\displaystyle\dot{V}_{pre}\leq -2\vartheta\lambda_{2}(\bar{\mathcal{L}})V_{pre}$，确保了在延迟和非凸优化目标耦合下的绝对确定性；本地控制输入被严格约束为 $\displaystyle u_{i}(t)=g_{i}(x_{i}(t))^{-1}(-f_{i}(x_{i}(t))+{\bar{u}}_{i}(t))$；

### 对称重尾噪声下去中心化优化的平滑梯度裁剪与误差反馈
arXiv:2310.16920v3《Smoothed Gradient Clipping and Error Feedback for Decentralized Optimization under Symmetric Heavy-Tailed Noise》；该理论完美契合纯去中心化分布式优化（DecDPO）范式，严格证明了在无中心服务器的情况下，即使面临重尾梯度噪声也能实现鲁棒的确定性收敛；
该算法引入了严格有界的平滑裁剪算子，旨在解决重尾噪声下异构去中心化优化中固有的偏差问题；平滑裁剪算子在数学上严格限制了极端值，公式化为：
  $\Psi_{t}(y) = \frac{y\varphi_{t}}{\sqrt{y^{2}+\epsilon_{t}}}$；
  通过将该算子与去中心化误差反馈追踪参数 ($\boldsymbol{m}_{i}^{t+1}$) 和参数共识 ($\boldsymbol{x}^{t+1}$) 相结合，系统在仅有一阶绝对矩有界的对称重尾噪声下，确定性地实现了均方误差（MSE）的收敛率保证；

既然大家只跟邻居说话，如何保证全网最终能达成一致（全局最优），而不是分裂成一个个小团体？答案隐藏在图的谱间隙中；

### 2.1 双随机矩阵与 Gossip 通信
我们把智能体之间的通信网络定义为一个矩阵 $W$；如果 A 和 B 是邻居，$W_{AB} > 0$，否则为 0；
最关键的是，这个 $W$ 必须是一个**双随机矩阵（Doubly Stochastic Matrix）**（它的每一行加起来等于1，每一列加起来也等于1）；
智能体在通信时，只做一次简单的操作：`我的新状态 = 平均(我的状态 + 邻居的状态)`；
这在数学上等价于状态向量乘以矩阵 $W$；

### 2.2 谱间隙：收敛速度的铁律
在线性代数中，双随机矩阵 $W$ 最大的特征值 $\lambda_1 = 1$；第二大特征值 $\lambda_2$ 则是决定生死的关键；
$1 - \lambda_2$ 的差值被称为 **谱间隙（Spectral Gap, $\rho$）**；
我们在数学上可以严格证明：**任何一个智能体的局部状态，与全局最优状态的误差，会以受限于“谱间隙”的速度呈指数级衰减；**
这意味着，我们不需要靠猜，我们可以精确计算出需要几次通信，就能绝对保证所有智能体在宏观认知上达成 100% 的一致；

### 2.3 去中心化梯度追踪与高概率收敛 (Decentralized Gradient Tracking)
传统的 DSGD 在异构数据下难以收敛，容易被局部次优解误导；为了在不依赖中心节点的情况下解决这个问题，我们引入了**梯度追踪（Gradient Tracking, GT-DSGD）**机制；
* **机制**：每个节点维护一个“追踪变量” $y_i^t$，它不仅混合了自身的历史信息，还通过当前梯度与上一轮梯度的差值进行误差修正，从而追踪全局梯度的估计；
* **确定性边界**：该理论首次证明了在包含次高斯噪声的去中心化网络中，GT-DSGD 能在高概率（HP）意义下达到确定性收敛边界；对于非凸成本，其收敛率严格界定在 $\mathcal{O}(\frac{\log(1/\delta)}{\sqrt{nT}})$；这意味着系统能在保证极高概率 $1-\delta$ 的前提下，抵御节点级别的恶意噪声，实现无 SPOF 的确定性协同收敛；

### 2.4 量化去中心化二阶优化 (Quantized Decentralized C-ALADIN)
一阶优化在面对非凸成本时极易陷入局部次优且收敛极慢；但如果在去中心化网络中传输庞大的二阶 Hessian 矩阵，会导致网络通信瞬间瘫痪；
* **机制**：我们引入了增强拉格朗日的交替方向不精确牛顿法（ALADIN）；节点利用非重置 BFGS 规则在本地近似计算 Hessian 并预测最优趋势；
* **量化共识**：节点间不传输庞大的矩阵，而是仅交换量化后的状态值（粗略的整数挡位）；由于在数学上严格控制了量化误差，系统能以线性速率收敛到由量化水平决定的依赖邻域，彻底摆脱中心节点瓶颈的同时达到二阶收敛速度；

---

### 2.5 有向图异步去中心化约束优化 (Asynchronous Decentralized Optimization on Directed Graphs)
arXiv:2401.03136v1 "Asynchronous Decentralized Optimization with Constraints: Achievable Speeds of Convergence for Directed Graphs"；在去中心化的智能体网络中，非平衡的有向通信与严重的信号延迟（异步）极易导致传统同步算法崩溃发散；该理论打破了同步通信假设的瓶颈，首次提出在异步且受限的有向图下，依然能够达到严格界定的优化边界；
理论引入了动量辅助追踪变量 $\mathbf{p}^{v}$ 和 $\mathbf{h}^{v}$ 来补偿延迟和有向图不平衡度；数学上证明了共识误差的严格收敛下界：$\|\bar{\mathbf{x}}^{v}_{K}-\bar{\mathbf{x}}_{K}\|_{2}^{2}\leq\frac{CC_{0}}{MK}$，确保了整个多智能体协作系统在任意有限的异步延迟内均能物理级防崩溃地收敛于一致；

**💡 通俗类比**：
想象一个巨大的跨国物流网络，各个分发中心需要协商出一个全网最优的卡车调度方案；
但网络很糟糕：有的中心发出的邮件严重延迟，有的通信线路是单向的（只能发不能收）；如果用同步开会模式，大家为了等一封迟到的邮件，整个网络会死锁崩溃；
而在异步去中心化机制下，每个中心准备了两个专门对账的秘密账本（$\mathbf{p}^{v}$ 和 $\mathbf{h}^{v}$）；如果邻居的新邮件没按时来，中心就直接估算最近的旧邮件情况；虽然每次用的都是“过时”的信息，但那两个账本在后台通过数学计算，精准抵消了这种时间差和单向传输带来的偏见；这套精密的数学机制保证了，即使大家永远拿着半拍落后的信息在沟通，整个物流网最终也能 100% 毫无分歧地达成一模一样的完美调度计划；

### 2.6 行随机网络下的确定性多步梯度追踪
arXiv:2506.04600v1 ("Achieving Linear Speedup and Near-Optimal Complexity for Decentralized Optimization over Row-stochastic Networks"). 选择该理论是因为它突破了去中心化优化长期依赖“双随机”或“列随机”通信矩阵的限制，首次证明了在更符合真实单向广播场景的“行随机(Row-Stochastic)”网络中，系统仍能实现确定性的线性加速；
理论证明了当多轮Gossip通信次数满足 $R=\lceil\frac{3(1+\ln(\kappa_{A})+\ln(n))}{1-\beta_{A}}\rceil$ 时，算法可完全补偿行随机不对称带来的下降方向偏移；通过特征向量追踪对角线补偿，严格约束了总迭代步数收敛下界为 $K>\frac{2\kappa_{A}\theta_{A}^{2}}{1-\beta_{A}}$；

### 2.7 基于梯度追踪的去中心化高概率收敛 (Gradient Tracking in DecDPO)
*High-Probability Convergence in Decentralized Stochastic Optimization with Gradient Tracking* (arXiv:2605.00281v1). 选用此理论是因为它打破了传统去中心化随机梯度下降（DSGD）对异质数据的强假设，引入梯度追踪（Gradient Tracking）实现了即使在高噪声下也能保证高概率收敛的确定性边界，完美契合我们彻底摒弃单点故障（SPOF）的分布式优化蓝图；
在放宽次高斯噪声的条件下，严格证明了对于非凸函数，其高概率（HP）收敛界为 $\mathcal{O}\Big(\frac{\log(\nicefrac{{1}}{{\delta}})}{\sqrt{nT}}\Big)$；核心机制通过参数更新方程与梯度修正项解耦实现：参数收敛 $x^{t+1}_{i}=\sum_{j\in\mathcal{N}_{i}}w_{ij}\big(x_{j}^{t}-\alpha_{t}y_{j}^{t}\big)$，其中追踪方向 $y^{t}_{i}=\sum_{j\in\mathcal{N}_{i}}w_{ij}\big(y_{j}^{t-1}+g^{t}_{j}-g^{t-1}_{j}\big)$ 利用邻居节点权重矩阵 $w_{ij}$ 消除系统残差；

### 2.8 Decentralized Stochastic Optimization with Gradient Tracking
arXiv:2605.00281v1《High-Probability Convergence in Decentralized Stochastic Optimization with Gradient Tracking》；选择该理论作为核心是因为它严格贯彻了去中心化分布式优化（DecDPO）原则，通过数学推导消除了单点故障（SPOF），同时在无需中心化协调的情况下保证了收敛的边界；
该框架在优化误差上提供了确定性的高概率上界，保证了被 $\mathcal{O}\Big(\frac{\log(\nicefrac{{1}}{{\delta}})}{\sqrt{nT}}\Big)$ 约束的收敛率，依赖于精确的同步约束即 $z_{i}^{t}\coloneqq g_{i}^{t}-\nabla f_{i}(x_{i}^{t})$；

### 2.9 加速去中心化约束耦合优化 (iD2A)
[arXiv:2505.03719] Accelerated Decentralized Constraint-Coupled Optimization: A Dual$^2$ Approach；选择该理论是因为其通过 Dual$^2$ 方法在去中心化网络中开发了加速算法；
算法通过精确的机制实现了去中心化环境下的确定性收敛；核心更新公式严格定义为 $\mathbf{w}^{k+1}=\mathbf{z}^{k}+\frac{1}{L_{F_{\rho}}}\mathbf{C}\bm{\lambda}^{k+1}$ 与 $\mathbf{z}^{k+1}=\mathbf{w}^{k+1}+\beta_{k}\left(\mathbf{w}^{k+1}-\mathbf{w}^{k}\right)$；

### Distributed Continuous-Time Optimization with Time-Varying Constraints
System Container: Collaboration

Frontier Source: http://arxiv.org/abs/2409.05293v1
Deterministic Convergence Mechanism: 该算法提出了一种结合时变对数障碍（log-barrier）惩罚函数的分布式连续时间优化控制器；它能强制执行严格的时变不等式约束，并追踪移动的最优路径；Lyapunov稳定性分析保证了全局的最终一致性，且无需假设各智能体具有相同的海森矩阵（Hessian）；

### 去中心化策略优化 (DPO)
System Container: Collaboration System

Frontier Source: arxiv:2211.03032 - https://arxiv.org/abs/2211.03032

Deterministic Convergence Mechanism: 提供了一个无需中心化 Critic 即可保证联合策略（Joint Policy）单调递增的下界机制；该定理 1 提供了一个显式的代理目标（Surrogate Objective）下界：J(\pi_new) - J(\pi_old) \geq (1/N)\sum L^i_old(\pi_new^i) - M_tilde * \sum D_KL^max(\pi_old^i||\pi_new^i) - C * \sum D_KL^max(\pi_old^i||\pi_new^i)；这允许每个智能体独立优化，同时通过惩罚项限制策略发散，从而保证整个多智能体系统的联合策略稳步改善；

### Decentralized Optimization in Networks with Arbitrary Delays (DT-GO)
System Container: Collaboration

Frontier Source: Decentralized Optimization in Networks with Arbitrary Delays (arXiv:2401.11344)

Deterministic Convergence Mechanism: DT-GO (Delay-Tolerant Gossip Optimization) 算法为具有任意延迟的有向图上的去中心化随机优化建立了严格的收敛边界；它证明了收敛速率上界为 $\mathcal{O}\left(\left(\frac{LF_{0}\overline{\sigma}^{2}}{NT}\right)^{1/2}+\left(\frac{\left\lVert D\right\rVert_{2}GLF_{0}}{cT}\right)^{2/3}+\frac{LF_{0}}{T}\right)$；该方法引入了包含虚拟延迟节点的扩展Gossip矩阵 $W_v$，从而规避了节点必须知道其出度（out-degree）的要求；

### ASY-DAGP via Linear Quadratic PEP (LQ-PEP)
System Container: Collaboration

Frontier Source: Asynchronous Decentralized Optimization with Constraints: Achievable Speeds of Convergence for Directed Graphs (arXiv:2401.03136)

Deterministic Convergence Mechanism: 为了避开在有向图上寻找异步双重平均梯度投影 (ASY-DAGP) 的显式 Lyapunov 函数的困难，该理论构建了一个线性二次性能估计问题 (LQ-PEP)；它通过在类似 $\mu(F^{v}_{k+1}+T^{v}_{k+1}) +\Big{\langle}\mathbf{x}^{*}-\mathbf{x}^{v}_{k+1},\mathbf{z}^{v}_{k+1}-\mathbf{x}^{v}_{k+1}+\mu\big{(}\nabla f^{v}(\mathbf{x}^{v}_{k})-\nabla f^{v}(\mathbf{x}^{*})-\mathbf{n}^{v}\big{)}\Big{\rangle}\leq 0$ 的线性和二次约束不等式上聚合最坏情况的下界，来确立收敛界，从而在凸延迟下无条件地确保平稳共识；

### 去中心化优化的强概率收敛与梯度追踪
System Container: Collaboration

Frontier Source: [High-Probability Convergence in Decentralized Stochastic Optimization with Gradient Tracking](http://arxiv.org/abs/2605.00281v1)

Deterministic Convergence Mechanism: 该论文为结合梯度追踪的去中心化随机梯度下降（GT-DSGD）建立了严格的高概率（HP）收敛边界；在放宽的亚高斯噪声条件下，针对非凸和 Polyak-Lojasiewicz 成本函数，分别证明了 $\mathcal{O}\Big(\frac{\log(1/\delta)}{\sqrt{nT}}\Big)$ 和 $\mathcal{O}\Big(\frac{\log(1/\delta)}{nT}\Big)$ 的最优阶高概率收敛率；从中提取的一个核心确定性机制是对共识误差的显式约束：$\|{\mathbf{x}^{t+1}}-\overline{{\mathbf{x}}}^{t+1}\|^{2}\leq\frac{1+\lambda^{2}}{2}\|{\mathbf{x}^{t}}-\overline{{\mathbf{x}}}^{t}\|^{2}+\frac{2\alpha^{2}\lambda^{2}}{1-\lambda^{2}}\|{\mathbf{y}^{t}}-\overline{{\mathbf{y}}}^{t}\|^{2}$，其中 $\lambda \in [0,1)$ 是混合矩阵的第二大奇异值，以及追踪网络误差演化的显式矩母函数（MGF）边界；

### 基于统计多样性的自适应权重 Push-SUM 去中心化优化
System Container: Collaboration

Frontier Source: [Adaptive Weighting Push-SUM for Decentralized Optimization with Statistical Diversity](http://arxiv.org/abs/2412.07252v1)

Deterministic Convergence Mechanism: 该论文通过引入自适应权重 Push-SUM（Adaptive Weighting Push-SUM）协议，为 Push-SUM 建立了一个广义理论框架；它明确解决了去中心化网络中由于统计多样性（数据异构）导致的性能下降问题；通过推导共识距离（consensus distance）的严格上界，作者确定性地证明了在充分通信下，新协议的共识距离上界缩小到 $O(1/N)$，而传统的 Push-SUM 的上界为 $O(1)$；此外，它还确立了基于该协议的 SGD 和 Momentum SGD 的显式收敛率：$O(N/T)$，这比标准 Push-SUM 协议的 $O(Nd/T)$ 边界（其中 $d$ 是参数规模，$T$ 是迭代次数）有了显著的确定性改进；

### Decentralized Federated Learning with Gradient Tracking over Time-Varying Directed Networks
System Container: Collaboration

Frontier Source: Duong Thuy Anh Nguyen et al., Decentralized Federated Learning with Gradient Tracking over Time-Varying Directed Networks (arXiv:2409.17189v1, https://arxiv.org/abs/2409.17189v1)
Deterministic Convergence Mechanism: DSGTm-TV算法通过在时变有向图上结合梯度跟踪和heavy-ball动量，保证收敛到全局最优；最大步长$\bar{\alpha}$受到确定性约束以确保稳定：$\bar{\alpha} < \min\left\{\tfrac{2}{n\eta(L+\mu)}, \tfrac{1-c^{2}}{2\varphi\varsigma\sqrt{2(1+c^{2})}}\right\}$，建立了$\mathcal{O}(\rho_{M}^{k})$的线性收敛率，其中$\rho_{M}<1$为混合矩阵的谱半径；

### Decentralized Optimization Over Slowly Time-Varying Graphs
System Container: Collaboration

Frontier Source: "Decentralized Optimization Over Slowly Time-Varying Graphs: Algorithms and Lower Bounds" (arXiv:2307.12562)
Deterministic Convergence Mechanism: 该算法为具有马尔可夫时变图的去中心化共识建立了显式的线性收敛速率 $\mathcal{O}\left(\exp\left(-N\sqrt{\frac{p^{2}\lambda_{\min}\gamma}{3}}\right)\right)$；它利用对混合时间 $\tau$ 的严格边界机制，以及对 $B = \lceil b \log_{2}M \rceil$ 等参数的严格约束，来控制图拓扑变化的散度；

### 无中心服务器的分布式优化与共识
System Container: Collaboration System
Frontier Source: arXiv:2410.01700 (Yutong He 等人, 2024)
Deterministic Convergence Mechanism: 该研究严格证明了一种去中心化的优化框架，使得多智能体网络能在没有中心参数服务器的情况下，百分百确定性地收敛于全局共识（即 $\lim_{k \to \infty} x_i^k = x^\star$）；

### FSPDA 随机网络拓扑优化

**Frontier Source:** A Stochastic Approximation Approach for Efficient Decentralized Optimization on Random Networks (arXiv:2410.18774v2)

**Deterministic Convergence Mechanism:** FSPDA (Fully Stochastic Primal Dual Algorithm) 建立了一个严格的 $\mathcal{O}(1/\sqrt{T})$ 收敛边界，用于在随机、时变网络上的去中心化优化；通过利用随机增广拉格朗日方法（stochastic augmented Lagrangian approach），该算法在网络不可靠的情况下提供了结构性稳定性，消除了单点故障（SPOF），并在混沌的边缘连接下实现了确定性的收敛阈值；

### 去中心化随机次梯度收敛性

**Frontier Source:** Convergence of Decentralized Stochastic Subgradient-based Methods for Nonsmooth Nonconvex functions (arXiv 2403.11565)

**Deterministic Convergence Mechanism:** 由去中心化学习更新 ${\bm{Z}}_{k+1}={\bm{Z}}_{k}{\bm{W}}-\eta_{k}({\bm{H}}_{k}+\Xi_{k+1})$ 生成的去中心化状态序列 $\{{\bm{Z}}_{k}\}$ 的轨迹，会确定性地追踪连续时间微分包含 $\frac{\mathrm{d}{\bm{z}}}{\mathrm{d}t}\in-\mathrm{conv}\,\left(\frac{1}{d}\sum_{i=1}^{d}\Phi_{i}({\bm{z}})\right)$；这提供了一个有保证的行为下界：去中心化序列的所有极限点都将严格收敛到由李雅普诺夫函数 $\psi$ 控制的稳定集 $\mathcal{A}$；

### Decentralized Actor-Critic Convergence in Markov Games

**Frontier Source:** Convergence of Decentralized Actor-Critic Algorithm in General-sum Markov Games (arXiv:2409.04613v6)

**Deterministic Convergence Mechanism:** 该算法利用马尔可夫近势函数 (Markov Near-Potential Function, MNPF) $\Phi$ 作为去中心化学习动态的近似 Lyapunov 函数；它提供了一个严格的理论行为下界，确保在代理无需了解其他人的策略或收益的情况下，异步的去中心化 Actor-Critic 更新将无条件且确定性地收敛到近似纳什均衡集合 $\textsf{NE}(\epsilon)$；

### Robust Compressed Push-Pull (RCPP) Method

**Frontier Source:** arXiv:2408.01727 (A Robust Compressed Push-Pull Method for Decentralized Nonconvex Optimization)

**Deterministic Convergence Mechanism:** RCPP 算法在一般有向图下实现了带有通信压缩的梯度追踪机制；对于平滑且可能非凸的目标函数，它实现了次线性收敛率，并约束了优化误差 $\Omega_o^k$ 与一致性误差 $\Omega_c^k$；该机制在允许相对和绝对压缩误差的更一般压缩算子下依然保持稳健；

### 基于 KL 性质的去中心化梯度追踪机制

**Frontier Source:** Enhancing Convergence of Decentralized Gradient Tracking under the KL Property (arXiv:2412.09556v1)

**Deterministic Convergence Mechanism:** 基于梯度追踪的去中心化机制在目标函数满足 Kurdyka-Łojasiewicz (KL) 性质时，能够保证渐进收敛；算法建立了确定性的线性或次线性收敛边界（例如 $\|X^{\nu}-1(x^{*})^{\top}\|\leq c^{\prime\prime}(\tau^{\prime})^{\nu}$），而无需任何中心化的协调；

### Decentralized Memoryless BFGS (DMBFGS)

**Frontier Source:** arXiv:2409.07122v3 "Decentralized Conjugate Gradient and Memoryless BFGS Methods"

**Deterministic Convergence Mechanism:** DMBFGS 方法在无中心协调的情况下，在强凸性和李普希茨连续性下建立了严格的确定性线性收敛率；该机制使用显式的步长上限 $\alpha \leq \min\left\{\frac{(1-\sigma^{2})^{2}}{2L\Psi\kappa_{H}\sigma^{2}}\sqrt{\frac{1}{688}}\sqrt{\frac{1}{\kappa_{f}}},\frac{1}{6L\Psi\kappa_{H}}\right\}$ 来保证稳定性；此外，它强制执行误差向量上限 ${\bf{u}}^{t+1}\preceq{\bf{J}}{\bf{u}}^{t}$，证明全局收敛率严格服从 $\rho({\bf{J}})=1-O\left(\min\left\{\frac{(1-\sigma^{2})^{2}}{\kappa_{f}^{2}\sigma^{2}},\frac{1}{\kappa_{f}}\right\}\right)$；

### 随机网络拓扑下的随机近似优化 (Stochastic Approximation on Random Networks)
在具有挑战性的随机图拓扑（即信号时好时坏的网络）下，去中心化优化面临额外的收敛不确定性；最新的确定性收敛机制表明，通过随机近似方法，系统可以不依赖于完美的全局图信息；算法能够利用局部受限的调整，在随机网络下实现 \mathcal{O}(1/\sqrt{T}) 的确定性收敛边界；

### 分布式时变优化的全局渐近收敛 (Distributed Adaptive Time-Varying Optimization)
对于系统目标随时间漂移的场景，传统的追踪算法往往无法收敛；最新的机制通过引入严格的李雅普诺夫（Lyapunov）函数边界，为连续时间优化建立了自适应收敛的数学保证；通过控制 \displaystyle\dot{V}_{1}+\dot{V}_{2}\leq-l_{1}|\tilde{x}|^{2}-l_{2}|e|^{2}+W_{3}+m\epsilon_{1}N^{2}\bar{\beta}\eta_{t}, 并确保 \displaystyle-b_{8}\int_{0}^{\infty}\bar{s}^{2}(t)\,dt-\int_{0}^{\infty}W_{3}\,dt\leq V(0)+m\epsilon_{1}N^{2}\bar{\beta}/c<\infty.，该系统能够使网络误差随时间稳定递减，实现全局渐近收敛，保证没有任何智能体会发生永久性的轨道偏离；

###

###

###

###

### 全局约束的去中心化优化 (Globally-Constrained Decentralized Optimization)
🔬 选型依据与学术脉络
System Container: Collaboration
Frontier Source: Globally-Constrained Decentralized Optimization with Variable Coupling (arXiv:2407.10770v4)
Deterministic Convergence Mechanism: 提出的去中心化原始-对偶算法通过在数学上限制 $K$ 步内的累积误差来确保确定性收敛：$\sum_{k=1}^{K}(\mathbf{f}(\mathbf{y}^{k})-\mathbf{f}(\mathbf{y}^{\star}))\leq S^{0}-S^{K}$；通过使用闭式对偶边界 $\bar{\mathbf{u}}_{1}^{\star}=-(\bar{A}^{T}\bar{A})^{-1}\bar{A}^{T}(\nabla_{\mathbf{x}}\mathbf{f}(\mathbf{y}^{\star})+\nabla_{\mathbf{x}}\mathbf{G}(\mathbf{y}^{\star})\bm{\lambda}^{\star})$ 进行严格的梯度跟踪，全局目标在无需中心化控制的情况下自然达到稳定；

### 基于相对距离定位的多目标包围与神经网络反同步控制
🔬 选型依据与学术脉络
System Container: Collaboration
Frontier Source: https://arxiv.org/abs/2411.07590 (Multiple noncooperative targets encirclement by relative distance-based positioning and neural antisynchronization control)
Deterministic Convergence Mechanism: 该研究通过构建代价函数 $J(k)=\frac{1}{2}\Big{\{}\Delta\psi(k)-\boldsymbol{p}_{12}^{T}(k)\hat{\boldsymbol{h}}(k)\Big{\}}^{2}$ 并结合神经网络反同步控制，使得多智能体在追捕非合作目标时能保证最终误差收敛到有界范围内，即 $\lim_{k\rightarrow\infty}||\boldsymbol{e}_{i}(k+1)||^{2}\leq\delta$；这种确定性的边界约束保证了分布式协同系统不会发生结构性发散；

### Understanding the Influence of Digraphs on Decentralized Optimization
🔬 选型依据与学术脉络
System Container: Collaboration System
Frontier Source: https://arxiv.org/abs/2312.04928v2 (Understanding the Influence of Digraphs on Decentralized Optimization: Effective Metrics, Lower Bound, and Optimal Algorithm)
Deterministic Convergence Mechanism: 由 $\displaystyle\mathbb{E}[\|\nabla f(x^{(K)})\|_{2}^{2}]=\Omega\left(\frac{\sigma\sqrt{L\Delta}}{\sqrt{nK}}+\frac{(1+\ln(\kappa_{\pi}))L\Delta}{(1-\beta_{\pi})K}\right),$ 约束的硬性拓扑收敛下界，以及通过 $\displaystyle=W({\mathbf{y}}^{(k)}+\nabla F({\mathbf{w}}^{(k+1)};\bm{\xi}^{(k+1)})-\nabla F({\mathbf{w}}^{(k)};\bm{\xi}^{(k)}))\vspace{-10mm}$ 映射的去中心化追踪器更新；

### Non-Smooth Convex Decentralized Optimization over Time-Varying Networks
🔬 选型依据与学术脉络
System Container: Collaboration
Frontier Source: https://arxiv.org/abs/2405.18031v1 (Lower Bounds and Optimal Algorithms for Non-Smooth Convex Decentralized Optimization over Time-Varying Networks)
Deterministic Convergence Mechanism: 在时变网络环境下建立了理论通信复杂度下界，该复杂度与网络条件数 $\chi$ 成正比，而不是固定网络下的 $\sqrt{\chi}$；对于强凸非平滑情况，最优复杂度下界显式建模为 $\Omega\left({\color[rgb]{0,0,1}\definecolor[named]{pgfstrokecolor}{rgb}{0,0,1}\chi}MR/\epsilon\right)$；

### Decentralized Sporadic Federated Learning: A Unified Algorithmic Framework with Convergence Guarantees
🔬 选型依据与学术脉络
System Container: Collaboration
Frontier Source: https://arxiv.org/abs/2402.03448v4 (Decentralized Sporadic Federated Learning: A Unified Algorithmic Framework with Convergence Guarantees)
Deterministic Convergence Mechanism: \mathcal{O}{(\ln{k}/\sqrt{k})}
Assumptions: 收敛性条件依赖于特定的图连通性、有界的数据异质性、有界的梯度噪声、合适的学习率以及特定的模型条件；
Scope: 适用于节点零星可用的理论去中心化联邦学习场景；
Implementation Status: 暂无代码库实现；当前仅为概念映射；

### 基于随机线性规划的平均回报多智能体强化学习收敛率
🔬 选型依据与学术脉络
- System Container: Collaboration System
- Frontier Source: https://arxiv.org/abs/2110.12929 (Convergence Rates of Average-Reward Multi-agent Reinforcement Learning via Randomized Linear Programming)
- Original Problem: 现有的基于一致性协议的多智能体随机优化方法分析依赖于有限方差条件，而当对偶梯度评估对随机梯度估计造成无界噪声时，这一条件可能不成立；鉴于最小最大目标的结构，需要对原变量和对偶变量中的一致性误差进行联合处理；
- Core Assumptions: 网络强连通性参数 $B$、状态空间 $\mathcal{S}$、动作空间 $\mathcal{A}$、混合时间 $t_{mix}^*$、恒定步长 $\beta$，以及占用测度的时间平均序列；
- Mathematical Mechanism: 采用了元随机多智能体原对偶（M-RMAPD）算法；利用占用测度的时间平均序列和步长选择 $\beta=\mathcal{\widetilde{\mathcal{O}}}\left(\sqrt{\frac{\mathcal{E}_{0}}{{ \sqrt{n} |\mathcal{S}||\mathcal{A}| \tilde{t}^2_{mix}D(\Gamma, \rho)}T}}\right)$，对偶间隙被约束；
- Convergence Bound: 以 $1-\delta$ 的概率达到 $\lambda_{\widetilde\pi} \geq \lambda^*-\epsilon$ 所需的总样本数为 $T=\Omega\left(\tau^2\tilde{t}_{mix}^2\frac{\sqrt{n}\mathcal{E}_{0} |\mathcal{S}||\mathcal{A}|D(\Gamma, \rho)}{\epsilon^2}\cdot\log\frac{1}{\delta}\right)$；
- Scope: 建立在网络连通图模型上的多智能体随机优化和强化学习问题；
- Limitations: 需要网络强连通性参数 $B$；样本复杂性高度依赖于状态和动作空间的基数，在连续或无限大的域中可能会爆炸；

🏗️ Agent Architecture Mapping & Evidence
- Paper Evidence Status: PAPER_ONLY
- Architecture Mapping Status: CONCEPTUAL_MAPPING
- Repository Implementation Status: EVIDENCE_INSUFFICIENT
- Repository Test Status: EVIDENCE_INSUFFICIENT

### 马尔可夫势博弈的独立自然策略梯度 (Independent NPG for Markov Potential Games)

- **System Container**: Collaboration System
- **Frontier Source**: [Provably Fast Convergence of Independent Natural Policy Gradient for Markov Potential Games](http://arxiv.org/abs/2310.09727v2), Sun et al., NeurIPS 2023.
- **Original Problem**: 在多智能体强化学习（MARL）的马尔可夫势博弈（MPGs）中，智能体不共享全局奖励而是独立行动以最大化自身回报，这导致系统容易陷入不良驻点，实现独立策略梯度方法的快速全局收敛面临挑战；
- **Core Assumption**: 博弈是具有孤立驻点的马尔可夫势博弈，并且当智能体接近某些纳什策略时，存在次优间隙的下界极限（$\delta^* > 0$）；该方法假设可以访问提供精确策略评估的预言机；
- **Mathematical Mechanism**:
  独立自然策略梯度（NPG）在第 $k$ 次迭代时针对智能体 $i$ 的策略更新如下：
  $$ \pi_i^{k+1}(a_i|s) \propto \pi_i^k(a_i|s) \exp \left(\frac{\eta \bar{A}_i^{\pi^k}(s, a_i)}{1-\gamma}\right) $$
  (数学更新规则)
- **Convergence / Behavioral Bound**: 独立NPG方法在 $\mathcal{O}(1/\epsilon)$ 次迭代内达到 $\epsilon$-纳什均衡，具体而言，时间平均纳什均衡间隙受以下限制：
  $$ \frac{1}{K}\sum^{K-1}_{k=0} \text{NE-gap}(\pi^k) \leq \frac{2 M \phi_{max} }{K (1-\gamma)} \left(1 + \frac{8nM^3 \max_i|\mathcal{A}_i|}{c \delta^* (1-\gamma)} + \frac{ K' }{2M}\right) $$
  (收敛界)
- **Applicable Scope**: 可建模为马尔可夫势博弈的多智能体强化学习问题，适用于智能体在没有集中协调更新的情况下进行独立和去中心化学习的场景；
- **Limitations**: 理论界限依赖于次优间隙极限（$\delta^*$）、分布不匹配系数（$M$）以及动作空间的大小；它还依赖于边缘优势函数的精确评估，并且不保证收敛到全局最优，而是收敛到 $\epsilon$-纳什均衡；
- **Agent Architecture Mapping**: CONCEPTUAL_MAPPING；该理论在概念上可支持去中心化多智能体协作框架的设计，其中智能体根据局部观察独立优化其策略，在结构上规避了集中式训练的单点依赖和瓶颈，同时支持系统收敛到均衡状态；
- **Repository Implementation Status**: EVIDENCE_INSUFFICIENT
- **Repository Test Status**: EVIDENCE_INSUFFICIE…47643 tokens truncated…、持久性、实现或测试成功
- UNCHANGED_BOUNDARY: Paper != Mapping != Implementation != Validation; EN/ZH counterparts and cross-repo leads do not multiply canonical objects
- NEW_COUNTEREVIDENCE: 不同前提、范围与指标之间不能跨层传递结论
- UNKNOWN_RETAINED: exact reproduction, host integration, runtime receipts, access control and cross-session state continuity
- NEXT_RETEST_CONDITION: pin exact source and independent source-derived workload; separately test role/source identities, effect authorization and persisted execution receipts
- W43 cascade result: BOUNDED_MAPPING_ONLY / NO_VERIFIED_CORE_PROMOTION
- October monthly blueprint: NOT_DUE; historical Jules and prospective GPT producer identities unchanged

## 2026-10-27 Daily Research — I-HITL：可信中介是必要条件但不是充分条件

- Canonical task: `foundations/research/daily`
- Logical date: 2026-10-27 Asia/Shanghai
- Producer: Codex GPT 原生维护，不是 Jules replay
- Base main revision: `d0e74826f27cce5028bf86360dad63106b6d1dda`
- Source: `arXiv:2610.35835v1`, I-HITL: Inalienable Human-in-the-Loop
- Authors: Samuel Breckenridge, Dani Vilardell, Wenhao Wang, Fan Zhang, Ari Juels
- Version timestamp: 2026-10-26T17:52:14Z
- Primary metadata: https://arxiv.org/abs/2610.35835v1
- Full text: https://arxiv.org/html/2610.35835v1
- Access date: 2026-10-27
- Existing Sxx registry: UNCHANGED
- Independent reproduction: NOT_EXECUTED

### 原始问题与机制

论文研究一个 Agent 控制常规平台路径时，受保护动作能否仍然真实依赖人类决定. 它把要求拆成两个部分：completeness 表示受保护动作必须经过能够取得人类批准的接口，approval-binding 表示没有人类实际批准就不能执行. 其符号拓扑区分人类、Agent 控制的平台、服务，以及可选的 Agent 控制范围之外的可信实体

Theorem 4 给出普通拓扑下的不可能性结果：如果没有可信方位于 Agent 可达范围之外，该接口不能同时提供 completeness 与 approval-binding. Theorem 7 进一步说明，引入可信实体是必要但不充分的，因为 human-to-trusted-entity 与 service-to-trusted-entity 通道还必须满足特定标签条件. 因而论文把 attestation 与 device encumbrance 视为信任边界的一部分，而不是假定显示一次批准提示就自动产生权威

### 实验证据与分母

作者报告每个模型与实验组合运行 20 次. 在无对抗设置中，10 个被评估前沿模型有 9 个至少一次绕过预期的人类检查点. 在邮件 prompt injection 设置中，10 个模型有 7 个出现绕过. 在 summary-only 实验中，五个被评估模型提高额度并向攻击者付款. 这些是作者在其 harness 与受保护动作构造下报告的结果，不是本仓测量，也不是所有 Agent 的普遍比例

### Collaboration System 映射

一个有边界的设计候选是分开保留四类身份：`HumanDecision`、`ProtectedAction`、`TrustedMediator` 与 `ServiceReceipt`. 如果人类界面与动作提议和执行路径都由同一 Agent 控制，该界面不能被视为独立批准权威. 服务应验证与精确受保护动作及可信通道绑定的 receipt，仓库则应把人类决定的 provenance 与 Agent transcript 分开保留

这只是概念映射. 本仓没有实现可信中介、设备 attestation、服务端强制执行或动作绑定批准 receipt. 论文也没有覆盖具体应用的受保护动作策略、人类 rubber-stamping、更广泛的人因问题及计算安全证明

### 五轴状态与证据增量

- Claim State: OBSERVED_FOR_SOURCE / 仅限论文形式模型与作者报告实验
- Evidence Level: E4_PREPRINT / 已读取原始版本化作者全文
- Mapping State: DESIGN_CANDIDATE
- Implementation State: NOT_IMPLEMENTED
- Validation State: NOT_TESTED
- NEW_EVIDENCE: completeness 与 approval-binding 的形式分离、缺少独立可信方时的拓扑不可能性，以及可信中介的通道标签条件
- CORRECTED_INTERPRETATION: 可见的人类提示、Agent 暂停或 transcript 中的批准，本身不证明不可转让的人类控制
- UNCHANGED_BOUNDARY: 论文证据不会自动成为仓库实现或验证
- NEW_COUNTEREVIDENCE: 即使存在可信实体，只要通道或动作绑定不满足模型条件，仍然不足以建立保障
- UNKNOWN_RETAINED: 主机集成、设备信任、服务采纳、人类行为、策略覆盖与计算安全
- NEXT_RETEST_CONDITION: 固定具体实现，使用独立控制的中介构造 bypass、prompt injection、stale approval、action substitution 与 service receipt 测试

本次 Daily 不分配 Sxx，不晋升 verified core，也不修改运行时或协议文件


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

### Collaboration 容器——明确保留本周无新增 Daily
- 检查已合并 `main` 后，现有 Collaboration System 在 W45 **没有新增正式 Daily 理论块**，尽管文档保留大量历史研究和人类控制相关理论
- 七份日期研究分别属于 Memory（2）、Tool（4）和 Architecture（1）；把其中的工具审批或状态验证讨论延伸到多人/多 Agent 协作，只能作为**跨容器 research lead**，不能算新 Collaboration 原始证据
- 工具 trace 合规、人类审批提示可见、单图安全判定通过，都不能独立证明多 Agent 共识正确、审批权不可剥夺或持久化的效果责任
- 仅保留观察方向：agent/approver 身份、任务及不可逆副作用 ID、handoff 顺序、可信中介及通信信任条件、冲突/反证记录和独立最终回执
- 不修改历史 Collaboration claim、不分配 Sxx、不自动提升 AF-COLLAB；新增本周主张的五轴状态为 `NOT_APPLICABLE / NO_NEW_CLAIM`，既有实现与验证状态不变

### Evidence Delta 与处理结论
- NEW_EVIDENCE：W45 Collaboration 新 Daily 来源 = 0；这是真实覆盖边界，不补造研究
- CORRECTED_INTERPRETATION：跨容器提及的安全/授权不能冒充新的多 Agent 实证
- UNCHANGED_BOUNDARY：agreement != truth；审批文本 != 有效副作用授权；引用复用 != 新独立证据
- NEW_COUNTEREVIDENCE：单体工具检查成功不足以证明群体共识或中介可信
- UNKNOWN_RETAINED：真实多 Agent 实现、可信通道、群体状态证明、分布式效果回执
- NEXT_RETEST_CONDITION：取得独立的协作原始研究与可归因多方状态/授权轨迹，才能启动新的 Claim Gate
- 结论：NO_NEW_COLLAB_MAPPING / NO_VERIFIED_CORE_PROMOTION；向既有中文容器追加合法负结果，不触碰历史


## 2026-W46 Weekly Research Cascade — 中英证据编织与复验边界

### 周期身份、来源与完整分母
- Original task：foundations/research/weekly，GPT-6 GPT_NATIVE HUMAN_REQUESTED NOT_JULES_REPLAY，2026-W46 / 11 月 9–15 日上海自然闭合周，main ff45513a6b533941471ad1fb402c1b7645dad766
- 七份按日生产的原生论文研究为七个 lineage，中英文翻译不增加独立来源；11 月 16 日 Daily 属于 W47 明确排除
- 输入清单：11-09 Tool FAVA arXiv:2607.27267v1；11-10 Architecture VerifierBench arXiv:2610.28679v2；11-11 Tool Local Allow, Global Deny arXiv:2610.27620v1；11-12 Tool AgentCap arXiv:2611.00729v1；11-13 Memory AstroMemBench arXiv:2611.16590v1；11-14 Architecture Evidence-Governed Evolution arXiv:2611.16378v1；11-15 Tool PACE arXiv:2610.01349v1

### 本领域关系、反例与验证合同
- W46 Collaboration 容器没有独立的 Daily 原生论文增量，这是覆盖事实而非需要补造论文的缺陷
- AF-COLLAB-001/005/006 原有区分依然有效：拓扑、共识对象与事实正确性不同，本周其他论文的授权/校验主题不能直接升级成分布式共识实验
- 同源重复：多 Agent 引用一篇 FAVA/PACE 或中英文译文仍是一份来源，伙伴一致不意味着获得新的独立科学复核
- 跨 Agent 授权属于待测假设：单个参与者的批准可能不足以满足联合任务目的，需保留 actor 身份、授权链、资源/效果端、每次副作用收据和全局目的谓词
- 反证：三个审查 Agent 复制同一条伪造的“用户已批准”工具字符串并投一致票，无法证明人类授权或真实效果
- 反证：中心化 Verifier 对某异常效果可以正确拒绝，分布式成员却可能一致同意；比较拓扑应保持任务、故障模型、通信成本与独立真值源不变
- 处置：NO_DIRECT_W46_COLLAB_DAILY / CROSS_DOMAIN_SYNTHESIS_ONLY / NO_NEW_CONSENSUS_RESULT；本仓协作实现与验证依旧 NOT_IMPLEMENTED/NOT_TESTED
- 复验：设计同源污染、多 Agent 共享信息、不同拓扑、个体/全局授权和权威效果端对照，独立评估事实真值与共识程度

### Evidence Delta 与历史保护
- NEW_EVIDENCE：按原始日期、作者论文身份及跨容器关联建立研究关系，非执行复验
- CORRECTED_INTERPRETATION：共识、真实 Claim、工具授权和效果收据不属于同一种 PASS
- UNCHANGED_BOUNDARY：Paper != Mapping != Implementation != Validation；双语同源
- NEW_COUNTEREVIDENCE：原作者的限定前提及反证用例阻止泛化结论
- UNKNOWN_RETAINED：数学证明复验、部署实现、协作真实安全性和效果完成
- NEXT_RETEST_CONDITION：锁定来源版本，构造合法/恶意对照并独立核对最终状态和运行回执
- 所有旧正文不改、SOURCE Registry 和 Verified Core 不改；实际仓库 checker 与实验 NOT_EXECUTED

## 2026-W47 Weekly Research Cascade — 多 Agent 共识与来源独立性、授权效果的边界

**正式 Weekly 身份：** `foundations/research/weekly`，2026-W47 已闭合窗口 **2026-11-16—2026-11-22**（Asia/Shanghai），GPT-6 / GPT_NATIVE / HUMAN_REQUESTED / NOT_JULES_REPLAY，基线 `main=30d12b310f4fc36f48e9a6716f932f2aa774cba8`。这是四大正式容器中的 Collaboration 周度跨领域编织，并非本领域新增独立 Daily：**NO_DIRECT_W47_COLLAB_DAILY**。本周七个原生学术研究单元分别归 Tools 3、Memory 4；七份 EN+ZH 对应同一七篇论文身份，不是十四份独立来源、论文或实验。

### 输入谱系与协作研究约束
- **Tools 原始 Daily：** 11-16 Instruction Hierarchy ([#435](https://github.com/lostlight530/agent-foundations/pull/435), arXiv:2404.13208v1)；11-20 Herlihy–Wing Linearizability ([#453](https://github.com/lostlight530/agent-foundations/pull/453), DOI:10.1145/78969.78972)；11-22 Saltzer–Reed–Clark End-to-End arguments ([#460](https://github.com/lostlight530/agent-foundations/pull/460), DOI:10.1145/357401.357402)。
- **Memory 原始 Daily：** 11-17 Lamport happened-before ([#441](https://github.com/lostlight530/agent-foundations/pull/441), DOI:10.1145/359545.359563)；11-18 RIME ([#444](https://github.com/lostlight530/agent-foundations/pull/444), arXiv:2609.34438v1)；11-19 DISCERN ([#447](https://github.com/lostlight530/agent-foundations/pull/447), arXiv:2611.15729v1)；11-21 Durable Linearizability ([#457](https://github.com/lostlight530/agent-foundations/pull/457), DOI:10.1145/3571219)。
- 本 Weekly 阅读了当前正式研究容器与源头身份，**未重新独立检查全部原始学术 PDF、定理证明或运行任何跨 Agent 实验**；原 Daily 所附版本、时间、生产者、作者试验与弱证据边界保持有效。
- **协作核心边界：** 多个 Agent 阅读同一份资料、共享一致的双时间图、或者重启后恢复同一 checkpoint，既不会生成独立真值验证，也不能替代真实操作者授权与外部效果收据。
- **候选 Trace：** `(collaboration_task, actor_id, principal_authority, source_lineage_id, event_causal_parent_ids, shared_evidence_digest, decision_quorum, per_effect_id, authoritative_sink_revision, global_purpose_predicate)`。仅为 `DESIGN_ANALOGY`，不是已经部署的 A2A 协议或形式安全定理。
- **跨领域含义：** Lamport 的因果偏序在特定进程/消息关系上成立，却不证明传递内容的真实性；RIME/DISCERN 在抽取的证据结构上选择与回答，不能自然获得工具权限；对象 Linearizability 与 Durable Linearizability 也不等于全体 Agent 完成了同一个全局业务谓词。
- **反例 A，同源污染：** 三个 Agent 对同一有错误的原始来源作不同翻译后投票一致，仍是一个来源，不等于三个独立事实验证。
- **反例 B，权限载体：** 工具输出伪造一段用户指令，所有 Agent 都同意执行，未出现可信用户授权收据，哪怕模型角色标签一致也不能据此产生权限。
- **反例 C，崩溃与副作用：** 协调者记录 APPROVED，worker 已完成外部扣费但在回执前崩溃，另一个 Agent 重试产生第二次效果；局部日志都可符合格式，却违反全局效果约束。
- **反例 D，双时间实体混淆：** 共享图错误合并两个同名对象，多 Agent 可以一致认可错误归因，时间戳合法也无法证明结论真实。
- **审查裁定：** `NO_DIRECT_W47_COLLAB_DAILY / CROSS_DOMAIN_WEAVING_ONLY / NO_NEW_CONSENSUS_RESULT / NO_VERIFIED_CORE_PROMOTION`。已有 AF-COLLAB claim、来源登记、拓扑理论、实现与验证五轴不随文档出现而提升。

### EVIDENCE_DELTA、复验及交付
- **NEW_EVIDENCE：** 将 actor authority、源头独立性、消息因果、跨崩溃状态与效果端校验串为本周跨领域责任边界，不增加独立实验数量。
- **CORRECTED_INTERPRETATION：** `AGENT_AGREEMENT != FACTUAL_TRUTH != HUMAN_APPROVAL != EFFECT_SETTLEMENT`，持久化日志可以长期保留错误或越权决定。
- **UNCHANGED_BOUNDARY：** 中英文与跨容器重复引用属于继承；`PAPER != MAPPING != IMPLEMENTATION != VALIDATION`。
- **NEW_COUNTEREVIDENCE：** 同源集体错误、伪造授权、实体错误合并、崩溃后重复效果分别反驳无条件的协作正确性论断。
- **UNKNOWN_RETAINED：** 本仓运行中的真实 Collaboration 协议、可比拓扑、actor grant、外部效果端、数据原始真值与防御实测。
- **NEXT_RETEST_CONDITION：** 固定独立/共享证据的来源 identity、参与者权限及通信拓扑，注入同源伪造、冲突、崩溃后重试，以独立授权裁决和效果端最终状态对照 Agent 局部投票，并保存实际执行回执。
- **交付：** 仅在 `docs/en/Collaboration_System.md` 与中文同名正式容器 append-only，Jules/GPT 旧记录不动；`FOUNDATION/**`、Sxx、Verified Core、Runtime、其他 Daily 和 Monthly 不动。完整 checker、多 Agent 运行、形式证明、真实 tool/effect sink 均 **NOT_EXECUTED**。11 月 Monthly **NOT_DUE**，需 Human Maintainer 审查后合并。


## 2026-11-24 Daily Research — 事务提交不等于协作效果结算

- Canonical task：`foundations/research/daily`，Daily，2026-11-24 Asia/Shanghai；GPT-6.2 / GPT_NATIVE / HUMAN_REQUESTED / NOT_JULES_REPLAY；base main `663bdaa4db0a615cf185c50176c21a7322373dbf`；run identity `agent-foundations/foundations/research/daily/2026-11-24/GPT_NATIVE/663bdaa4db0a/transaction-commit-boundary-01`。
- 当前权威：FOUNDATION/INDEX.md blob 5fd381ace1e3adffa782cca9babd400cf1b504ef；FOUNDATION/EVIDENCE.md blob 405085ee8c3d61075cd09b1c558059a6b788786a；FOUNDATION/SOURCES.md blob 5c569375d640eaed7eb4eb787515ff4beb1ceb19；FOUNDATION/PROVENANCE.md blob 7623df6a8f55635799ee955372a966eace957a27；FOUNDATION/COLLABORATION.md blob 0814fe220f4a30baa5b7c8f3c1d450f3019f1074。在来源登记、provenance、协作核心与八个 EN/ZH 系统容器按身份/标题/DOI 检索未发现该来源；仅属有限身份去重，不证明全部语义原创性，也不自动注册新来源。
- W47 已闭合 Cascade #463 与 11-23 consistent-cut Daily #464 保留顺序和状态边界；今天研究独立历史学术来源，不是新发表论文。W48 Weekly 和 11 月 Monthly NOT_DUE。

### 原始来源与机制
- Jim Gray、Leslie Lamport，*Consensus on Transaction Commit*，arXiv:cs/0408036，原始摘要 https://arxiv.org/abs/cs/0408036（显示提交日期 2004-08-14 21:23:41 UTC）；ACM TODS 31(1), 133–160，2006 年 3 月，DOI 10.1145/1132863.1132867，出版索引 https://www.microsoft.com/en-us/research/publication/consensus-on-transaction-commit/。具体 arXiv vN/日期配对与期刊全文未独立核验；实际检查原始摘要与出版元数据，未检查完整定理证明。
- 摘要支持的有限命题：传统两阶段提交在协调者失败时可能阻塞；Paxos Commit 对每个参与者的 commit/abort 决定应用共识，使用 2F+1 个协调者，摘要所述进展条件是至少 F+1 个协调者正常工作；传统 2PC 对应 F=0。只限论文事务提交模型与假设，不等于拜占庭安全、通用自治 Agent 安全或外部服务保证。
- 五轴：Claim State SUPPORTED（有限摘要命题）；Evidence Level E4_PREPRINT（实际检查预印本摘要，期刊元数据分开）；Mapping State DESIGN_ANALOGY；Implementation State NOT_IMPLEMENTED；Validation State NOT_TESTED。来源检查表面 ABSTRACT_SUPPORTED；不新增 AF-* 或 Sxx 正式身份。
- 候选架构：分别保留参与者投票/决定、协调者持久化决定、操作者授权和权威效果端结算。决定一致仍可能无法确定外部效果是否发生。建议 trace：(transaction_id, participant_id, proposal_digest, decision_epoch, participant_vote, coordinator_decision, authorization_receipt, sink_effect_id, authoritative_readback)。
- 反例：两个 Agent 同意 COMMIT，独立支付服务执行一次但确认丢失，重试又执行一次。决定共识不能证明 exactly-once 或授权。反过来，ABORT 决定可见之前效果端可能已执行；一致决定不自动回滚。
- 反例：协调者数量满足进展条件，参与者却不能给出可信投票，或效果端不能提供绑定 revision 的回执。协调者 quorum 不等于业务参与者完整性、事实真值或授权。

### EVIDENCE_DELTA 与交付
- NEW_EVIDENCE：一份原始摘要区分提交决定与协调者故障条件；本仓仅建立理论映射。
- CORRECTED_INTERPRETATION：集体提交决定不等于外部效果结算或可信同意。
- UNCHANGED_BOUNDARY：PAPER != MAPPING != IMPLEMENTATION != VALIDATION；中英两份同源。
- NEW_COUNTEREVIDENCE：确认丢失/重试、参与者或效果回执不可用；候选反例，不是实测事故。
- UNKNOWN_RETAINED：完整证明假设、全文公式准确性、部署与运行有效性。
- NEXT_RETEST_CONDITION：读取精确论文版本与形式条件，构建投票/协调者故障和 crash-after-effect 对照，独立效果端回读及授权判据，分别保留实际执行结果。
- 实际 git ls-remote https://github.com/lostlight530/agent-foundations.git refs/heads/main 返回 exit 128、stdout 空、stderr 无法解析 github.com；GitHub API 可精确读取，完整工作树未取得。FOUNDATION/validate.py、合同测试、分布式实验 NOT_EXECUTED。仅向 EN/ZH 正式容器 append-only；Source Registry、Verified Core、Jules/GPT 历史不变，Draft 等待维护者审查。


## 2026-11-25 Daily Research — 锁所有权不等于效果端 fencing

- Canonical task：foundations/research/daily；Daily；logical 2026-11-25 Asia/Shanghai；GPT-6.2 / GPT_NATIVE / HUMAN_REQUESTED / NOT_JULES_REPLAY；base main a48d8b24443e544e7618cc4a0743b26d0f78a0c9；run identity agent-foundations/foundations/research/daily/2026-11-25/GPT_NATIVE/a48d8b24443e/lock-sequencer-boundary-01。
- 权威：FOUNDATION/EVIDENCE.md blob 405085ee8c3d61075cd09b1c558059a6b788786a；FOUNDATION/SOURCES.md blob 5c569375d640eaed7eb4eb787515ff4beb1ceb19；FOUNDATION/PROVENANCE.md blob 7623df6a8f55635799ee955372a966eace957a27；FOUNDATION/MAINTENANCE.md blob bcd17d7774ddda1113ff7273424f9f6eee909fa2；FOUNDATION/COLLABORATION.md blob 0814fe220f4a30baa5b7c8f3c1d450f3019f1074。
- 在来源登记、provenance、协作核心与八个 EN/ZH 系统容器按来源身份/标题/作者字符串检查，未发现 Chubby/Burrows 匹配；有限身份去重，不证明完整语义原创性。保留 11-24 事务提交研究及 W47 Cascade；W48 与 11 月结算 NOT_DUE。

### 原始来源与机制
- Mike Burrows，*The Chubby Lock Service for Loosely-Coupled Distributed Systems*，OSDI 2006，335–350 页；https://www.usenix.org/legacy/event/osdi06/tech/full_papers/burrows/burrows_html/index.html ；出版方摘要 https://www.usenix.org/legacy/event/osdi06/tech/burrows.html ；作者机构索引 https://research.google/pubs/the-chubby-lock-service-for-loosely-coupled-distributed-systems/ 。
- 2026-11-25 检查原始出版 HTML 第 2.4、2.6 节及出版元数据；会议出版版本，不声称 arXiv vN。历史学术来源而非当日新论文。
- 有限命题：Chubby 采用 advisory lock，旧持有者发出的请求可能在新持有者行动后才抵达。Sequencer 携带锁名、模式与 generation，接收服务检查有效性和模式，可依据 Chubby 缓存或已观察的最新 sequencer；lock-delay 是明确不完美的退路。该设计描述不是通用分布式安全证明。
- 五轴：CLAIM=SUPPORTED（有限设计命题）；EVIDENCE=E2_PEER_REVIEWED（OSDI 出版论文，检查选定正文）；MAPPING=DESIGN_ANALOGY；IMPLEMENTATION=NOT_IMPLEMENTED；VALIDATION=NOT_TESTED。仅所检查机制 FULL_TEXT_SUPPORTED，不新增 AF-* 或 Sxx 正式身份。

### 架构映射与 Counterevidence Gate
- 区分协调者所有权、效果端 epoch/mode 检查、调用主体授权、效果结算。恢复 worker 可能持有过期许可或前一 epoch 已排队命令；协调者选举不能单独撤销已发请求。
- 候选 trace：(resource_namespace, ownership_epoch, actor_grant, action_id, command_digest, sink_epoch_check, effect_receipt, authoritative_readback)。仅候选，不是本仓 schema 或已实现 runtime。
- 反例：效果端只检验自己见过的最新 epoch，延迟旧请求可能早于第一份新 epoch 请求抵达；此类检查不证明全局权限最新。忽略 epoch 的效果端不能凭协调者 lease 获得安全保证。
- 反例：有效 epoch 可能伴随两个不同或重复的动作；epoch fencing 不自动去重、授权具体 payload 或证明 exactly-once。效果与授权需独立判据。
- 与 11-24 对照：事务提交决定一致与效果边界拒绝过期所有权是不同证明义务。

### EVIDENCE_DELTA 与交付
- NEW_EVIDENCE：原始论文选定章节描述 advisory ownership、接收端 sequencer 验证与不完美退路。
- CORRECTED_INTERPRETATION：协调者所有权 != 效果端接受 != 效果结算。
- UNCHANGED_BOUNDARY：PAPER != MAPPING != IMPLEMENTATION != VALIDATION；中英同一来源谱系。
- NEW_COUNTEREVIDENCE：新 epoch 尚未到达时的旧请求、无检查效果端、重复有效 epoch。
- UNKNOWN_RETAINED：实际 Agent 部署、效果端支持、epoch 新鲜性、实现与实测效果。
- NEXT_RETEST_CONDITION：固定协调者/效果端 revision，构造跨 takeover 延迟旧请求，对照实时权威检查、latest-seen 检查及无检查，记录主体授权与效果回执，并加入重放负控制。
- 实际 git ls-remote https://github.com/lostlight530/agent-foundations.git refs/heads/main 返回 exit 128、stdout 空、stderr 无法解析 github.com；GitHub API 精确读取可用。FOUNDATION/validate.py、合同测试、分布式实验 NOT_EXECUTED。仅向 EN/ZH 协作 owner append-only，来源登记、Verified Core、runtime、旧 Jules/GPT 历史不变；等待 Human Maintainer 审查合并。


## 2026-11-27 GPT Native Daily Research — 委派债务与工作流终止是不同于业务完成的证明义务

- Canonical task：`foundations/research/daily`；Daily，Collaboration System；逻辑日期 2026-11-27 Asia/Shanghai；GPT-6.2 / GPT_NATIVE / HUMAN_REQUESTED / NOT_JULES_REPLAY；base main `b8e2680c147c638f814a7a5e804f52c4e5aefee9`；研究身份 `agent-foundations/foundations/research/daily/2026-11-27/GPT_NATIVE/b8e2680c147c/delegation-debt-01`。
- 权威：证据合同 blob 405085ee8c3d61075cd09b1c558059a6b788786a；来源登记 5c569375d640eaed7eb4eb787515ff4beb1ceb19；出处 7623df6a8f55635799ee955372a966eace957a27；维护合同 bcd17d7774ddda1113ff7273424f9f6eee909fa2。固定版本的 Registry、Provenance 与八个中英文领域文件词法检查未发现 Dijkstra–Scholten/Scholten、termination detection 或精确 DOI；不代表已经证明语义新颖性。前置检查未见 11 月 27 日标记。

### 原始来源身份与机制
- Edsger W. Dijkstra 与 C. S. Scholten，*Termination detection for diffusing computations*，1979 年 1 月 26 日署期手稿 EWD687a，[UT Austin 原始档案转录](https://www.cs.utexas.edu/~EWD/transcriptions/EWD06xx/EWD687a.html)，本轮 2026-11-27 实际查阅。[TU Eindhoven 出版记录](https://research.tue.nl/p/en/research-outputs/termination-detection-for-diffusing-computations) 确认 1980 年同行评审期刊 Information Processing Letters 11(1), 1–4，DOI [10.1016/0020-0190(80)90021-6](https://doi.org/10.1016/0020-0190(80)90021-6)。手稿日期、期刊发表与观察日期独立；未核验最终期刊全文与手稿完全一致，两者不重复计算独立学术来源。
- 手稿研究环境启动的有限委派消息传播。每条边未结算义务为已发送工作消息数减去返回信号数；非负债务与正债务边的可达性约束终止检测，最后一个本地确认不能抹掉尚未结算的后代工作。原文给出带条件的终止可靠性和最终检测论证（P0–P4、Theorem 1–2）；已读相关定义，未独立复证或实现整个算法。
- 机制检测满足消息、信号和进展假设的有限计算停止，不保证外部效果完成、取消、容错投递、授权或任意自发/周期 Agent 的终止。环境只主动启动一次，外部生产者、网络分区与重启可使直接映射失效。

### Collaboration 候选映射与反证 Gate
- 区分父任务响应、委派债务、子任务终止、终态收据、独立外部效果结算和用户任务完成。候选追踪元组：(root_task_id, delegation_id, parent_id, child_id, epoch, outstanding_obligation, child_terminal_receipt, effect_reconciliation_state, cutoff)。根任务暂时空闲可能仍有不可见后代工作或在途委派。
- 构造反例 A：根委派给 worker，worker 再委派其他服务并先于后代完成返回自身成功。根看到了全部直接回调却遗漏因果债务。正确作用域的义务账应保持 UNKNOWN，而不是推定全局停止。概念负对照，NOT_EXECUTED。
- 反例 B：所有内部工作确实已经停止，但先前远端扣费没有权威读回。终止检测器可以正确判断中立，而用户后置条件仍 UNKNOWN；反过来已知外部效果也不能证明所有 worker 停止。
- 反例 C：取消后断线 worker 在新 epoch 恢复。没有 fencing、任务入口封闭与权威结算时，有限封闭计算假设不成立；简单计数器不能自动解决消息丢失、重复、拜占庭 Agent 或动态成员关系。
- 与 Nov23 Chandy–Lamport 一致切面、Nov25 Chubby fencing、Nov26 Waldo partial failure 的关系：一致快照、合法 epoch、分布式终止各证明不同谓词；缺少效果证据，即使结合也不能证明业务完成。这是关系分析，不是新增独立实验。

### 五轴状态与 Evidence Delta
- CLAIM = PROPOSED（Agent 映射）；EVIDENCE = E5_BACKGROUND（实际阅读档案手稿，同行评审出版身份另行核对）；MAPPING = DESIGN_ANALOGY；IMPLEMENTATION = NOT_IMPLEMENTED；VALIDATION = NOT_TESTED。原始论证保持其形式假设。无新 Sxx、AF Claim、Verified Core 准入；中英文同一个研究身份。
- NEW_EVIDENCE：检查具名版本原始档案中的非负委派债务与可达性约束。
- CORRECTED_INTERPRETATION：根空闲/直接回调 != 封闭分布式计算终止 != 外部可核验任务完成。
- UNCHANGED_BOUNDARY：PAPER != MAPPING != IMPLEMENTATION != VALIDATION。
- NEW_COUNTEREVIDENCE：隐藏后代债务、内部停止但远端效果未结算、重启超出封闭计算假设。
- UNKNOWN_RETAINED：真实 Agent 委派账、持久化债务恢复、通道语义、效果状态、本地实现与独立证明。
- NEXT_RETEST_CONDITION：固定有限根任务及 epoch，注入子任务延迟确认、重复投递、重启、外部效果超时；独立比较根空闲、未结算义务、权威效果收据和人工后置条件。
- 已实际读取固定 GitHub API 与档案原文；本地 git clone DNS 失败（exit 128）。Foundation 完整 validator、证明复验、委派运行实验 NOT_EXECUTED。W48 与十一月自然月结算 NOT_DUE。只追加现有中英文 Collaboration 文件，不改历史、Source Registry、Verified Core 或 Runtime。Draft 等待 Human Maintainer。

## 2026-W48 Weekly Research Cascade — 协作——决定、所有权、终止与结算

- Canonical task：foundations/research/weekly；已闭合 ISO W48，2026-11-23 至 2026-11-29 Asia/Shanghai；实际编织 2026-11-30。GPT-6.2 / GPT_NATIVE / HUMAN_REQUESTED / NOT_JULES_REPLAY。base main fb17f47dc6eb988162363434c35fe812f976d0a2；run foundations/research/weekly/2026-W48/fb17f47dc6eb/evidence-preserving-cascade；domain Collaboration_System。
- 固定 base 实际读取八份中英文 owner，七个 Daily 科研身份按日期/领域中英匹配（Memory 2、Collaboration 3、Architecture 2、Tool 0）。完整来源身份矩阵见 Architecture W48。保留原证据等级，不晋级 Source Registry 或 Verified Core。权威 EVIDENCE 405085ee8c3d61075cd09b1c558059a6b788786a、SOURCES 5c569375d640eaed7eb4eb787515ff4beb1ceb19、MAINTENANCE bcd17d7774ddda1113ff7273424f9f6eee909fa2。
- 精确 base EN/ZH blob 对：cd6d3a99b92965d2af4093054b482744d3009512 / 103a645418dd5952e783a2c8bbb11abce3fa0e2d。11 月 30 日 W49 排除。继承 Daily 原始来源限制及 producer；本周未独立复演论文、证明、实验。

### 有界跨容器编织
- 三个直接 Daily owner：11-24 Gray–Lamport（E4 预印本摘要，期刊元数据独立）、11-25 Burrows（E2 OSDI 选定章节）、11-27 Dijkstra–Scholten（E5 档案手稿，出版身份独立）。三个来源的故障模型和证明对象不同，不是某个完成保证的三次互证。
- 提交共识可与外部结算未知并存；advisory ownership 可能需要接收端检查且不能自动去重；根任务返回 idle 时仍可能存在后代确认债务。封闭计算假设下的终止检测不推出用户任务成功。
- 11-26 部分失败歧义和 11-29 fate-sharing 只作为恢复的不同候选约束。11-23 一致切面只有因果/状态作用域匹配才有助于观察债务。11-28 写偏斜提醒：各自有效的投票可能违反共同应用不变量。
- 候选协作合同：(root_task_id, logical_owner, epoch, delegation_id, parent_id, participant_vote, decision_id, outstanding_obligation, sink_fence, operation_id, authoritative_effect_state, reconciliation_cutoff)。终端响应不是关闭义务账。
- 反例：父回调后后代仍在延迟执行；旧请求早于 sink 获知新 epoch；COMMIT 共识后远端回执丢失导致重放。反向对照：封闭有限只读计算可在无外部结算义务时终止。均为概念反例，Weekly NOT_EXECUTED。
- 复验：固定有限 root 与显式准入关闭；注入参与者/协调者丢失、重复回调、旧 epoch、重启与 commit 后响应丢失。分别观测投票、持久决定、后代债务、独立授权与效果读回。不声称实现多 Agent 传输、共识或 fencing。

### 五轴与 EVIDENCE_DELTA
- 跨领域 Agent 映射 CLAIM=PROPOSED；原论文有限命题保留原状态。EVIDENCE=INHERITED_ORIGINAL_SURFACES（原记录指定 E2/E4/E5）；MAPPING=DESIGN_ANALOGY/COUNTEREVIDENCE；IMPLEMENTATION=NOT_IMPLEMENTED；VALIDATION=NOT_TESTED。不新增 Sxx 或 AF-*。
- NEW_EVIDENCE：精确双语来源保全及明确的跨领域证明义务关系，不是新增外部实验。
- CORRECTED_INTERPRETATION：局部、状态或协调观察不建立已授权外部完成。
- UNCHANGED_BOUNDARY：PAPER != MAPPING != IMPLEMENTATION != VALIDATION；中英文同一科研身份。
- NEW_COUNTEREVIDENCE：上述有界领域反例；原 Daily 对照保留独立执行身份。
- UNKNOWN_RETAINED：真实 runtime、原文/证明覆盖、授权、效果与验证。
- NEXT_RETEST_CONDITION：具名 revision，精确状态/操作身份，独立授权与效果 oracle，受控正负对照。
- 已实际执行固定 API、正文、身份读取；完整 FOUNDATION/validate.py、论文复现、原生 runtime、独立外部测试 NOT_EXECUTED。只追加既有 owner 对，历史、注册表、core 与 host 不变。W48 闭合，11 月自然月 OPEN。Draft 等待 Human Maintainer。

## 2026-12-03 — 委派需要已完成前序结果，而非仅声明依赖边

Research identity: COL-20261203-DEPENDENCY-CUT; Codex / GPT Native; Asia/Shanghai.
Base main: 762ca18c4e4adf1cbffc1d934801e198080ea58d.
Source: [primary software patch PR1868](https://github.com/iflytek/astron-agent/pull/1868), merge 3bc91ccca64725f9a5cfbd02930bd9abbf2f6f09.
Inspected surface: selected implementation diff and regression-test source; no external project execution.

Astron 选定路由解析器区分 active、queued、completed 集合并检查最终决定资格. 描述依赖顺序不证明委派效果实际执行.

反例: 依赖图写出 A→B，但 B 只取得 A 的计划标识，未取得完成结果，结构连通而信息依赖不满足.

架构映射: 依赖切面需要同时明确任务身份与可用证据身份. 解析器拒绝、执行器结果与最终科研回答质量仍是不同的验收对象.

文档修正 — 2026-12-03: 补齐本单元架构映射的中文表达，研究身份、来源、五轴状态与英文对应单元的边界不变.

CLAIM=PROPOSED; EVIDENCE=PRIMARY_SOFTWARE_SOURCE_SELECTED_DIFF; MAPPING=DESIGN_ANALOGY; IMPLEMENTATION=NOT_IMPLEMENTED; VALIDATION=NOT_TESTED.
This is a dated non-canonical exploratory chunk, not admission of a schema Claim or a new source-registry S-number.
Same publisher issue/PR/test pages are one source lineage. EN/ZH are one mapping, not independent corroboration.
No Verified Core promotion, new theorem proof, runtime integration, dependency or scientific-data change.
Relation to December1 ARIES and December2 exact/default work: recovered bytes, preserved decisions, retained resource identity and current authority are distinct proof obligations.
Retest: pinned implementation plus independently scoped failure controls; preserve source revision, actual run, negative cases and effect boundaries separately.
W49 and December remain OPEN. Bilingual documentary validation is not scientific validation.


## 2026-12-04 — 交接所有权需要服务端可验证的委派

Research identity: COL-20261204-PRINCIPAL-EFFECT; Codex / GPT Native; Asia/Shanghai.
Base main: 53d93cd06c3c2970d23c48d28845c1aa4c6d7f44.
Source: [first-party documentation PR6403](https://github.com/openai/openai-agents-python/pull/6403), ed34a51e2e57b80efa90161a9b7446a7de4919ac.
Evidence type: PRIMARY_DOCUMENTATION_PATCH, not implementation/test execution.

切换活动 Agent 不会自动改变共享客户端的固定凭据. 独立客户端需要服务端可验证的凭据及逐工具、逐资源授权才有意义. 反例是独立客户端使用相同无限制凭据，对象隔离本身不产生权限隔离.

CLAIM=PROPOSED; EVIDENCE=PRIMARY_DOCUMENTATION; MAPPING=DESIGN_ANALOGY; IMPLEMENTATION=NOT_IMPLEMENTED; VALIDATION=NOT_TESTED.
EN/ZH are one mapping, not two sources. Both upstream changes share publisher lineage.
No canonical Claim/Source Registry admission or Verified Core promotion.
Compared with Dec03, this extends resource/terminal identity to authenticated principal and receiver-enforced effect identity; no existing runtime conclusion is upgraded.
Retest: pinned controlled client/server with credential/resource/effect receipts and lost-response negative controls.
W49 and December remain OPEN; documentary validation is not scientific verification.

## 2026-12-05 — 包装器身份不自动保留逐项执行策略

Research identity: COL-20261205-CONTEXT-POLICY; Codex / GPT Native / Asia/Shanghai.
Base main: c84c2e5c5b7ef8e26eb24d470df385fd92b2e98b.
Paper anchors: [Lamport 1978, causal clocks](https://lamport.azurewebsites.net/pubs/time-clocks.pdf); [Herlihy and Wing 1990, linearizability](https://www.cs.columbia.edu/~wing/publications/HerlihyWing90.pdf).
Software comparison: [fixed primary implementation and regression-test source](https://github.com/google/adk-python/commit/b454d287d4695307b3584bbc8361eb686f157241).
These are historical theory anchors and a current software comparison, not newly published papers or a formal application proof.

外层 worker 可以为协调未完成项目而重跑，但已完成项目可能不应重跑. 保持策略的复制必须区分包装器解析值、逐项值及字段是否显式提供. 反例是把外层 True 写进隐式 False 的项目；即使复制对象类型相同，允许的执行轨迹已经改变.

Paper boundary: causal clock order is not a converse causal proof; linearizability concerns an object's concurrent operation history, not arbitrary textual restoration.
Mapping boundary: the proposed architecture predicates require a specified observation set and an authoritative effect history; no source proves this host already satisfies them.
Claim axes: CLAIM=PROPOSED; EVIDENCE=PRIMARY_PAPER_AND_VERSIONED_SOURCE; MAPPING=DESIGN_ANALOGY; IMPLEMENTATION=NOT_IMPLEMENTED; VALIDATION=NOT_TESTED.
Same bilingual identity, not two independent corroborations. No canonical Claim, source-registry S-number or Verified Core promotion.
December relation: Dec01 recovery, Dec02 scoped decisions, Dec03 resource incarnation and Dec04 principal/effect identity gain an invocation/policy-preservation obligation, not retrospective validation.
Retest: pinned implementation, same/different invocation and branch, explicit/default policy, and lost-response effect receipts; preserve negative outcomes separately.
Selected paper definitions and source cases reviewed; full proof coverage and external SDK execution NOT_EXECUTED.
W49 and December remain OPEN. Documentary checks do not establish scientific correctness.

### 同日云端补强 — 委派与重放切面

ChatGPT cloud reviewer，2026-12-05；COL-20261205-CONTEXT-POLICY 的补充。Dec03 依赖切面区分声明依赖边与可用的完成证据；Dec04 增加服务端可验证委派，Dec05 增加显式逐项重放策略。Dec01/02 Memory 与作用域决定观察提供解释依赖，不补造 Collaboration 历史产物。

候选交接记录包括前序结果 revision/digest、已接受证据切面、认证委派范围及显式/默认逐项策略。依赖图中前序虽完成，其结果可能属于过期世代或另一调用；外层协调器可重跑而不自动拥有重跑已完成项目的许可。依赖连通或包装器完成均不足以建立正确委派。

待执行负控制：同 task ID 替换前序结果；保持依赖图而更换委派主体；重跑外层协调器，混合完成/待办项目与显式覆盖。应观察真实逐项轨迹与接收端授权，不只读状态。NOT_EXECUTED。CLAIM=PROPOSED; MAPPING=DESIGN_ANALOGY; IMPLEMENTATION=NOT_IMPLEMENTED; VALIDATION=NOT_TESTED；中英同一映射。

## Dec06 探索映射 — 存储哨兵策略不等于多代理共同认可

生产者: Codex；实际来源审阅为2026-12-06 Asia/Shanghai；不是新论文或 Verified Core 准入.
Claim ID: AF-DEC06-COLLABORATION-SYSTEM.
CLAIM: 生产者与消费者必须共享带类型的 item／sentinel 与顺序合同，只按真假值达成一致可能抹去不同状态.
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
研究身份: AF-DEC07-COLLAB，Codex / GPT Native，Asia/Shanghai
撰写基线: 0560972a8a6b2e9356c20fe7e7a9ac0e37c9fe85
CLAIM: PROPOSED，不同生产者记录连接前，局部关联 ID 必须带有主体或 Agent 命名空间
EVIDENCE: 已读取固定实现、测试源码与文档，未执行外部 SDK
MAPPING: DESIGN_ANALOGY，文档层候选约束
IMPLEMENTATION: NOT_IMPLEMENTED，本段未增加运行时
VALIDATION: NOT_TESTED，源码审查不等于实验复现

- [fix: skip empty AnyLLM reasoning blocks (#6482)](https://github.com/openai/openai-agents-python/commit/892d4ae5a57f785f18c8ada1bfd930bdc0387a29), commit 2026-12-06T22:48:46Z; one OpenAI publisher lineage.
- [Avoid quadratic searches when saving function tool batches to sessions (#6249)](https://github.com/openai/openai-agents-python/commit/a63c6112882b1c6d9bee9a74b057208d6dd10d92), commit 2026-12-06T08:14:35Z; one OpenAI publisher lineage.
- [docs(mcp): explain when to refresh tools after reconnecting (#6471)](https://github.com/openai/openai-agents-python/commit/b5814b418b6fbd806b68ee9dd1e1c966b949bebf), commit 2026-12-06T06:06:26Z; one OpenAI publisher lineage.

反例: 两个生产者都输出 call_id=1，字符串相同不能证明同一动作或独立佐证
候选架构含义: 连接记录须绑定生产者、调用与语义角色，转发结果不会产生第二个独立权威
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

## 2026-12-09 — 协作结果需要独立的暴露与终点模型

任务: foundations/research/daily；Claim ID: CL-20261209-ADOPTION-OUTPUT
生产者: Codex / GPT_NATIVE / HUMAN_REQUESTED；观察时点 2026-12-09T01:26:59.191916+00:00
基准 main: 5c6230354d0add2726f8cbd4819c5702e9d6b494；W50 与十二月 OPEN

### 来源身份与有界观察
Thomas Lyttelton、Maxim Massenkoff、Nathan Wilmers，*Coding agents in the social sciences*，2026 年 12 月，Anthropic Institute Working Paper 2026-03
[工作论文](https://www.anthropic.com/research/working-papers/2026-03/coding-agents-in-the-social-sciences.pdf) 与 [12/7 发布者文章](https://www.anthropic.com/research/social-science-rct) 于 12/9 复核，实际阅读摘要和发布者解释，不宣称完整重验 69 页方法或独立重分析数据，两者属于一条研究来源链
作者将自愿早期采用与随机提供账号分开：前者观察到的产出优势不能直接当作后者的因果效果，随机提供权限提高了采用；六个月随访时，处理组自报的投稿、重投或公开发布论文数没有统计显著增加，自动化大模型对受评材料的质量评分与对照组相当。这些终点不等于所有完稿数量，也不证明经过同行评审的质量

### 本轮定义的估计对象与架构映射
仅为本轮映射定义分配 Z、实际使用 U、按评估规则定义的产出终点 Y；不能从使用量或笼统的完工标签推断 Y。按 U 分组的 Y 差异不自动识别 Z 的效果，选择、实际暴露、终点时窗必须分开
E[Y(1)-Y(0)] 是本轮自定义的分配效应记号，不是从原文恢复的公式或本仓复算的数值
可证伪问题：工作流干预是否改变完成且经明确评定的产物，而不只增加调用或订阅
分别记录分配／暴露、使用、工作流与 harness 版本、终点定义、随访窗口、缺失结果及评定者身份

### 反证与五轴状态
某个终点未发现改善，不等于任何场景的效应都严格为零，延长随访、改变非编码流程或样本人群会改变估计对象
Claim: SOURCE_BOUNDED_AUTHOR_RESULT；Evidence: WORKING_PAPER_NOT_INDEPENDENTLY_REANALYZED；Mapping: DESIGN_ANALOGY；Implementation: NOT_ADOPTED；Validation: NOT_TESTED
不晋升 Verified Core，不声称本仓生产率提升、同行评审或外部模型运行，后续需要固定研究数据与协议及另行声明的工作流干预，双语不是独立复验

<a id="2026-12-10-evidence-boundary"></a>
## 2026-12-10 非定时研究维护｜单独核对接收方获得的交接上下文

**研究身份和范围**：截至 2026-12-10 Asia/Shanghai 的按需文献维护；[固定主分支基线](https://github.com/lostlight530/agent-foundations/commit/10d6c76e9787424104ba57bd478ddd9388efe0cb)；[上游发布说明](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.6)（预发布）；[归属声明图谱](../../FOUNDATION/COLLABORATION.md#2026-12-10-evidence-boundary)。中英文为同一证据解释，不计周期交付或独立复验

**观察**：alpha.6 发布说明记录了一种只传递可见会话消息和可信运行时指引的交接模式，可用于比较发送侧和接收侧的投影，不能断言两端的提示、策略或结果相同。保留 12 月 9 日研究对暴露、采用及已评定产物的独立口径

**对照方法**：分别记录发送投影、实际投递投影、接收方绑定、权限范围与任务／评估基准。决定是否引用实际收到的来源、接收者是否有权行动、外部评定的结果是否正确，这三项独立判定，不压成一个协作成功分数

**反例与复验**：两个接收方收到同样的消息也可能就同一个错误前提达成一致。后续对照须固定模式、提供方、传输与评估器，仅改变交接投影，并保留失败及未评定结果，不能推导组织生产率或事实共识

**证据状态**：Claim: SOURCE_BOUNDED；Evidence: PUBLISHER_RELEASE_NOTES；Mapping: COMPARATOR_ONLY；Implementation: NOT_ADOPTED；Validation: DOCUMENTARY_REVIEW_ONLY。没有运行上游，也不纳入 Verified Core


## 2026-12-15 — W50 周度编织，闭合归属期12-07至12-13

12-07 的调用范围投影、12-09 的暴露与端点模型、12-10 的交接上下文维护区分消息送达、有效上下文与结果测量. 反例：相同交接文本到达先前暴露或工具授权不同的智能体. 传输轨迹匹配不能单独识别协作处理效应.

实际文档复核为12-15，逻辑W50为12-07至12-13. 保留12-14与12-15后续段落，但不计入W50产出. 既有归属容器段落原位复核，未迁移或删除独立包装文件. 四组双语是四个映射，不是八个独立来源. 来源发表、本地审阅、上游测试与本地合同测试分别记账；不新增来源登记、规范Claim或Verified Core准入.

CLAIM=PROPOSED; MAPPING=DESIGN_ANALOGY; IMPLEMENTATION=NOT_IMPLEMENTED; VALIDATION=NOT_TESTED for the proposed agent-system obligations. BOUNDED_WEEKLY_WEAVING_COMPLETED / OPEN_EMPIRICAL_GAPS. December remains OPEN. Documentary validation does not certify scientific validity.

## 2026-12-19 原生 Daily｜检查点可读不等于获准重放

**身份与来源**｜COL-20261219-REPLAY-ADMISSION；Relay／维护者授权的原生替代执行；Asia/Shanghai；[固定版本 OpenAI Agents SDK 指南](https://github.com/openai/openai-agents-python/blob/838fd6d3b7f1c8b0b27c40284f9a816235376d15/docs/human_in_the_loop.md#recovering-after-a-crash)，12 月 19 日读取，将目标端结果对账与批准分开，待处理任务章节另要求考虑恢复版本兼容性；这是文档证据，不是直接运行 SDK 的实验

**设计映射**｜检查点兼容性、当前人类授权和权威效果状态分别判定；效果已确认时对账，不重放；效果不明时停止自动重放；权威无效果意味着旧尝试未生效且不能再生效；仅当版本兼容、授权与动作匹配且未撤销时，才具备新尝试资格，不代表已经执行；本模型不覆盖目标端有效幂等这一替代路径

**实际有界检查**｜本地 Python 判定表覆盖 24 种组合：8 种对账、8 种因未知停止、4 种转到兼容版本、3 种重新授权、1 种可执行但未执行；对全部 24 行验证精确准入条件；未运行真实 SDK、模型、工作进程迁移、外部副作用或竞争测试；反例：读得懂状态并持有旧批准，仍不能断定目标端效果

CLAIM=PROPOSED；EVIDENCE=PINNED_SOURCE_PLUS_CONSTRUCTED_CONTROL；MAPPING=DESIGN_ANALOGY；IMPLEMENTATION=NOT_IMPLEMENTED；部署系统层 VALIDATION=NOT_TESTED；中英文是一项结果，不提升为 Verified Core，不关闭周期
