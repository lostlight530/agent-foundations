> [!NOTE]
> **Current architecture interpretation — 2026-09-18**
> - **Subject class:** `SOURCE REGISTRY`
> - **Role:** Canonical contiguous external-source identity registry
> - **Authority:** Current repository-native authority for Current Sxx identity, bibliographic identity, source use and per-source verification boundary
> - **Current meaning:** Read every claim through its explicit claim/evidence/mapping/implementation/validation fields and current repository-realization boundary. Historical research and external literature remain evidence inputs rather than automatic capability promotion
> - **Evidence / implementation boundary:** Registration means eligible documentary evidence only; it does not establish claim truth, theorem correctness, local implementation, reproduction or independent corroboration
> - **Cross-document relation:** EVIDENCE defines support semantics; PROVENANCE governs versions/check surfaces; REVIEW governs admission/reuse/correction
> - **Update trigger:** Update for source admission, identity/version correction, deduplication or materially changed source boundary
> - **Preservation rule:** Existing claim text, source history and dated examples remain in the same file. This pass clarifies current authority and repairs confirmed drift without rewriting historical evidence

# Primary Source Registry / 一手来源登记

Current calibration: 2026-10-04. Registry presence means “eligible to cite”, not “repository capability”.

当前校准：2026-10-04，进入登记表仅表示“可引用”，不表示“仓库已经具备该能力”

Canonical rules:

- source IDs are contiguous and documentary identifiers, not a daily counter
- one canonical source identity must not be registered under multiple `Sxx` IDs
- for arXiv, the base arXiv identifier is the canonical paper identity; a later revisit/version does not create a new source ID
- explicit `vN` and its version date are provenance fields and must be checked separately when material
- registration does not establish theorem correctness, formula accuracy, experimental reproduction, or repository implementation

<a id="source-key-predicate-boundary"></a>
## Source identity key boundary / 来源键判定边界

In the actual [validator](validate.py), `source_blocks` closes a source at the next level-two heading. `canonical_source_keys` scans the block for numeric base arXiv IDs matching `ARXIV_ID_RE`; when any are present it returns the deduplicated base-ID keys and does not also derive the Identifier/URL fallback keys. For non-arXiv entries, the fallback case-folds the identifier; URL normalization case-folds scheme and authority, removes the fragment, and trims trailing path slashes (normalizing an empty path to `/`) while retaining the path case and query. These deterministic keys catch the specified duplicates but do not establish equivalent content at two different URLs, authenticate an upstream paper, or guarantee that incidental arXiv citations inside a full block describe its owning paper.

Review the owning Identifier, URL, bibliographic identity and version provenance before reusing or adding an S ID, rather than allocating by the date of a revisit. Existing registry entries are unaffected by this interpretation.

源码中 source 区块在下一二级标题处结束，`canonical_source_keys` 先查找区块内匹配 ARXIV_ID_RE 的数字 arXiv base ID，若存在则返回去重的 base ID 键而不并用 Identifier/URL 回退键；非 arXiv 回退键对 Identifier 进行大小写折叠，URL 规范化处理 scheme 和 authority 的大小写、去除片段与末尾路径斜杠，空路径规范为 `/`，同时保留路径大小写和 query；这些确定性键只能检查特定重复，不能证明不同 URL 的内容相同、认证上游论文或保证正文中附带的 arXiv 引用一定就是该条目本身

重访或新登记前仍需独立核对归属 Identifier、URL、论文身份和版本溯源，不按日期分配新编号；现有注册项保持不变

## S01 — NIST AI 600-1

- Type: `E1_PRIMARY_STANDARD`
- Title: *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile*
- Version: NIST AI 600-1; page updated 2026-04-08
- URL: https://doi.org/10.6028/NIST.AI.600-1
- Use: risk identification, measurement, governance, and lifecycle controls; not a certification of any repository.

## S02 — OWASP Agentic Top 10 2026

- Type: `E1_PRIMARY_STANDARD`
- Version: 2026, released 2025-12-09
- URL: https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/
- Use: agent goal hijack, tool misuse, identity/privilege abuse, supply-chain risk, unexpected code execution, memory poisoning, and related mitigations.

## S03 — OpenAI trustworthy third-party evaluations

- Type: `E1_PRIMARY_STANDARD`
- Date: 2026-05-29
- URL: https://openai.com/index/trustworthy-third-party-evaluations-foundations/
- Use: model, harness, tools, safeguards, retries, budgets, elicitation, and validity checks are part of an evaluation claim.

## S04 — OpenAI chain-of-thought monitorability evaluation

- Type: `E3_REPRODUCIBLE_PREPRINT`
- Date: 2025-12-18
- URL: https://openai.com/index/evaluating-chain-of-thought-monitorability/
- Use: monitoring can add evidence but remains system- and monitor-dependent and imperfect.

## S05 — OpenAI internal coding-agent monitoring

- Type: `E1_PRIMARY_STANDARD`
- Date: 2026-03-19
- URL: https://openai.com/index/how-we-monitor-internal-coding-agents-misalignment/
- Use: monitoring architecture, alerting, deployment feedback, and explicit limitations.

## S06 — Anthropic Constitution

- Type: `E1_PRIMARY_STANDARD`
- Version: January 2026
- URL: https://github.com/anthropics/claude-constitution/blob/6ac324c75ae4c1e52c222b0a4c7ad10a2269a6f6/20260120-constitution.md
- Fixed publisher edition: January 2026 v1.
- Live publisher URL: https://www.anthropic.com/constitution (December 2026 v2 on 2026-12-30; not substituted for v1)
- Use: natural-language constitutions shape intended behavior but are living documents and do not ensure adherence.

## S07 — Anthropic constitutional classifiers

- Type: `E3_REPRODUCIBLE_PREPRINT`
- Date: 2026-01-09
- URL: https://www.anthropic.com/research/next-generation-constitutional-classifiers
- Use: measured safeguard improvements and residual jailbreak risk; no perfect defense claim.

## S08 — PM-Bench

- Type: `E2_PEER_REVIEWED`
- Identifier: arXiv:2607.12385v1; COLM 2026
- URL: https://arxiv.org/abs/2607.12385
- Use: prospective-memory benchmark; the reported best configuration reached 65.1% F1 in that study.

## S09 — Agentic Context Management

- Type: `E3_REPRODUCIBLE_PREPRINT`
- Identifier: arXiv:2607.21503v1
- URL: https://arxiv.org/abs/2607.21503
- Use: context as a lifecycle spanning ingest, scope, anticipation, compaction, consolidation, and provenance; vendor-linked results remain source-specific.

## S10 — RAFA

- Type: `E2_PEER_REVIEWED`
- Identifier: arXiv:2309.17382v3; ICML 2024
- Authors: Zhihan Liu, Hao Hu, Shenao Zhang, Hongyi Guo, Shuqi Ke, Boyi Liu, Zhaoran Wang
- URL: https://arxiv.org/abs/2309.17382
- Use: regret result under the paper’s Bayesian adaptive MDP, posterior-sampling, and planner assumptions; not a universal agent-convergence result.
- August 2026 note: the 2026-08-27 Memory-System Daily Research Chunk is a later revisit of this existing canonical source. It does not create a new source identity.

## S11 — CHMAS

- Type: `E2_PEER_REVIEWED`
- Identifier: arXiv:2607.19555v1; ACC 2026
- URL: https://arxiv.org/abs/2607.19555
- Use: centralized strategic planning plus distributed tactical execution; counterexample to blanket rejection of all central coordination.

## S12 — HalluProp

- Type: `E4_PREPRINT`
- Identifier: arXiv:2607.26836v1
- URL: https://arxiv.org/abs/2607.26836
- Use: pre-hoc hallucination-risk inference and propagation modeling; not prevention proof.

## S13 — AgentLocate

- Type: `E2_PEER_REVIEWED`
- Identifier: arXiv:2607.07989v1; COLM 2026
- URL: https://arxiv.org/abs/2607.07989
- Use: multi-agent failure localization using multiple evaluators; attribution remains evaluator-dependent.

## S14 — AgentDebugX

- Type: `E4_PREPRINT`
- Identifier: arXiv:2607.18754v1
- URL: https://arxiv.org/abs/2607.18754
- Use: Detect–Attribute–Recover–Rerun debugging loop and reported benchmark results; external implementation only.

## S15 — Plover

- Type: `E4_PREPRINT`
- Identifier: arXiv:2607.15193v1
- URL: https://arxiv.org/abs/2607.15193
- Use: inspectable and revisable plans for supervised GUI-agent repair; GUI implementation is out of this repository’s scope.

## S16 — From Agent Failures to Text Policies

- Type: `E4_PREPRINT`
- Identifier: arXiv:2607.20668v1
- URL: https://arxiv.org/abs/2607.20668
- Use: human-written policies improved tested frozen agents while generated policies did not reliably beat fixed prompting in the reported setting.

## S17 — AlphaEvolve

- Type: `E1_PRIMARY_STANDARD`
- Date: 2025-05; impact update 2026-05-07
- URL: https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/
- Use: LLM proposals paired with executable evaluators and evolutionary selection; applicable where objective scoring exists.

## S18 — SLSA 1.2

- Type: `E1_PRIMARY_STANDARD`
- Version: 1.2, approved
- URL: https://slsa.dev/spec/v1.2/
- Use: software supply-chain provenance and incremental assurance; not an AI-behavior standard.

## S19 — On the Convergence of Bounded Agents

- Type: `E4_PREPRINT`
- Identifier: arXiv:2307.11044v1
- Version date: 2023-07-20
- URL: https://arxiv.org/abs/2307.11044
- Use: two bounded-agent convergence definitions centered on minimal future behavioral state size and performance change relative to internal-state change; not a proof of convergence for general LLM agents.
- Verification boundary: paper identity and abstract-level propositions are primary-source supported; formulas/theorems require separate full-text verification.

## S20 — Variational Policy Propagation for Multi-agent Reinforcement Learning

- Type: `E4_PREPRINT`
- Identifier: arXiv:2004.08883v4
- Version date: 2022-01-29
- v1 date: 2020-04-19
- URL: https://arxiv.org/abs/2004.08883
- Use: collaborative MARL, MRF-form joint policy under the paper’s conditions, and variational-inference-based policy layers; architecture mapping remains conceptual.
- Verification boundary: v4/date pairing is primary-source verified; exact formulas and assumptions require theorem/formula-level checks before strong transcription labels.

## S21 — No-regret learning in harmonic games

- Type: `E4_PREPRINT`
- Identifier: arXiv:2412.20203v1
- Version date: 2024-12-28
- URL: https://arxiv.org/abs/2412.20203
- Use: vanilla FTRL non-convergence/cycling phenomena in harmonic games and extrapolated FTRL convergence with at-most `O(1)` regret under the paper’s conditions.
- Verification boundary: these are harmonic-game results, not a general multi-agent or LLM-agent convergence guarantee.

## S22 — Compatibility of Fairness and Nash Welfare under Subadditive Valuations

- Type: `E4_PREPRINT`
- Identifier: arXiv:2407.12461v4
- Version date: 2025-11-07
- v1 date: 2024-07-17
- URL: https://arxiv.org/abs/2407.12461
- Use: existence of partial EFX and complete EF1 allocations with `1/2`-of-optimal NSW guarantees under subadditive valuations; the abstract also describes a polynomial transformation from an arbitrary input allocation.
- Historical conflict note: during the 2026-08-17 audit, the then-observed abstract and rendered theorem surface were not treated as interchangeable for the exact polynomial-transformation coefficient (`PRIMARY_SOURCE_CONFLICT`).
- Current fixed-version correction (2026-12-30): [v4 abstract](https://arxiv.org/abs/2407.12461v4), [PDF](https://arxiv.org/pdf/2407.12461v4), and [HTML](https://arxiv.org/html/2407.12461v4) agree. Theorems 1.1 and 4.1–4.2 establish existence of partial EFx and complete EF1 allocations with NSW at least half the globally optimal NSW. Theorems 1.3 and 3.1 give a polynomial-time, value-oracle transformation from an arbitrary input allocation to complete EF1 with NSW at least `1/e^(2/e)` (approximately `1/2.08`) times the input NSW, not necessarily optimal NSW. Theorem 4.3 gives the tight EF1 existence bound for subadditive valuations; the introduction separately discusses tightness of partial EFx under additive valuations.
- Verification boundary: the three current fixed-v4 primary surfaces agree; the earlier discrepancy remains historical and is not reconstructed or erased. The fixed-version theorem text/comparator was checked, not independently proved or reproduced.

## S23 — MAC-SQL

- Type: `E2_PEER_REVIEWED`
- Identifier: arXiv:2312.11242v6; COLING 2025 (Oral)
- Version date: 2025-03-18
- v1 date: 2023-12-18
- URL: https://arxiv.org/abs/2312.11242
- Use: multi-agent Text-to-SQL decomposition with Decomposer, Selector, and Refiner roles plus reported empirical execution accuracy.
- Verification boundary: the sequential-generation factorization is a paper mechanism; it is not by itself a formal convergence or numerical error-accumulation bound.

## S24 — Decentralized Blockchain-based Robust Multi-agent Multi-armed Bandit

- Type: `E4_PREPRINT`
- Identifier: arXiv:2402.04417v2
- Version date: 2024-07-25
- v1 date: 2024-02-06
- URL: https://arxiv.org/abs/2402.04417
- Use: decentralized MAMAB with malicious participants, validators, signatures, secure multiparty computation, UCB-style coordination, and paper-reported logarithmic regret under stated assumptions.
- Verification boundary: paper-level result is supported; long transcribed equations require separate `FORMULA_TRANSCRIPTION_VERIFIED` status before being treated as exact.

## S25 — Finite-Time Frequentist Regret Bounds of Multi-Agent Thompson Sampling on Sparse Hypergraphs

- Type: `E2_PEER_REVIEWED`
- Identifier: arXiv:2312.15549v1; AAAI 2024
- Version date: 2023-12-24
- URL: https://arxiv.org/abs/2312.15549
- Use: epsilon-exploring MATS, sublinear worst-case frequentist regret in the studied MAMAB hypergraph setting, and matching lower-bound interpretation up to constants/log terms when sufficiently sparse.
- Verification boundary: the regret guarantee remains tied to the paper’s hypergraph, reward-additivity, exploration, and sparsity assumptions; it does not transfer automatically to generic agent architectures.

## S26 — Multi-Agent Probabilistic Ensembles with Trajectory Sampling for Connected Autonomous Vehicles

- Type: `E4_PREPRINT`
- Identifier: arXiv:2312.13910v3
- Version date: 2024-07-17
- v1 date: 2023-12-21
- Authors: Ruoqi Wen, Jiahao Huang, Rongpeng Li, Guoru Ding, Zhifeng Zhao
- URL: https://arxiv.org/abs/2312.13910
- Use: group regret bounds for multi-agent model-based RL under limited communication range.
- Verification boundary: exact v3/date identity corrected by the 2026-08-24 W34 post-hoc audit; theorem/formula scope remains independently reviewable.

## S27 — Optimal Regret Bounds for Collaborative Learning

- Type: `E4_PREPRINT`
- Identifier: arXiv:2312.09674v1
- Version date: 2023-12-15
- Authors: Amitis Shidani, Sattar Vakili
- URL: https://arxiv.org/abs/2312.09674
- Use: CExp$^2$ algorithm, mixed reward collaborative bandit problem formulation, and optimal $\mathcal{O}(\log(T))$ regret bound under bounded expected communication rounds.
- Verification boundary: the bound is structurally tied to the static agent weight matrix $W$ and the assumption that an oracle $\mathcal{P}(\Delta)$ exists to solve the constrained optimization problem for arm allocation; it does not automatically scale to dynamic communication topologies or unpredictable environments.

## S28 — ADMM-Tracking Gradient for Distributed Optimization

- Type: `E4_PREPRINT`
- Identifier: arXiv:2309.14142v3
- Version date: 2025-02-04
- v1 date: 2023-09-25
- URL: https://arxiv.org/abs/2309.14142
- Use: decentralized consensus optimization via an ADMM-based dynamic consensus protocol, maintaining linear convergence under asynchronous updates and unreliable network communications.
- Verification boundary: exact v3/date identity corrected by the 2026-08-24 W34 post-hoc audit. The convergence result remains bounded by the paper's strongly convex setting and ADMM-based consensus assumptions.

## S29 — Robust Multi-Agent Bandits with Heavy-Tailed Rewards and Information Asymmetry

- Type: `E4_PREPRINT`
- Identifier: arXiv:2608.10529v1
- Version date: 2026-08-11
- Authors: Daphne Feng, Ricardo Parada, Lily Jiang, Sophia Yi, William Chang
- URL: https://arxiv.org/abs/2608.10529
- Use: mRUCB-Intervals algorithm for decentralized action selection with observable actions but independent heavy-tailed rewards.
- Verification boundary: the bound holds under a bounded $1+\varepsilon$ moment condition and remains tied to the studied horizon/agent/action regime.

## S30 — Exploiting hidden structures in non-convex games for convergence to Nash equilibrium

- Type: `E4_PREPRINT`
- Identifier: arXiv:2312.16609v1
- Version date: 2023-12-27
- Authors: Iosif Sakos, Emmanouil-Vasileios Vlatakis-Gkaragkounis, Panayotis Mertikopoulos, Georgios Piliouras
- URL: https://arxiv.org/abs/2312.16609
- Use: Preconditioned Hidden Gradient Descent (PHGD) algorithm and theoretical convergence bounds in hidden non-convex multi-agent games under monotone assumptions bounded by representation maps.
- Verification boundary: guarantees depend strictly on latent monotone structure, non-critical representation maps, smoothness, and bounded second moments; they do not generalize unconditionally to all non-convex learning topologies.

## S31 — Multi-Agent Learning in Contextual Games under Unknown Constraints

- Type: `E4_PREPRINT`
- Identifier: arXiv:2310.14685v2
- Version date: 2024-01-14
- v1 date: 2023-10-23
- URL: https://arxiv.org/abs/2310.14685
- Use: no-regret, no-violation approach for repeated contextual games where feasible action sets are unknown a priori.
- Verification boundary: exact v2/date identity corrected by the 2026-08-24 W34 post-hoc audit. Guarantees depend on the paper’s feasibility/slack and RKHS assumptions.

## S32 — On the Variational Interpretation of Mirror Play in Monotone Games

- Type: `E4_PREPRINT`
- Identifier: arXiv:2403.15636v1
- Version date: 2024-03-22
- Authors: Yunian Pan, Tao Li, Quanyan Zhu
- URL: https://arxiv.org/abs/2403.15636
- Use: variational interpretation of mirror play in monotone games, finite-time quantification of closed-loop equilibrium paths, and exponential convergence when the game is strongly monotone.
- Verification boundary: guarantees depend strictly on strong monotonicity with respect to the aggregated mirror map; they do not generalize unconditionally to non-monotone multi-agent settings.

## S33 — Distributed Stochastic Optimization under Heavy-Tailed Noises

- Type: `E4_PREPRINT`
- Identifier: arXiv:2312.15847v3
- Source identity date: 2023-12-26 (base arXiv record first submission)
- Exact v3 date: 2025-05-09T01:41:45Z
- Authors: Chao Sun, Huiming Zhang, Bo Chen, Li Yu
- URL: https://arxiv.org/abs/2312.15847
- Use: distributed optimization without a centralized server under heavy-tailed gradient noise, combining neighbor consensus with gradient clipping / stochastic subgradient projection and a paper-level almost-sure convergence result under stated conditions.
- Verification boundary: source identity, authors, problem statement, and abstract-level convergence proposition are primary-source supported. The exact v3 submission date was reread on 2026-12-30; long formula transcription remains a separate check.

## S34 — Stability of Multi-Agent Learning in Competitive Networks: Delaying the Onset of Chaos

- Type: `E4_PREPRINT`
- Identifier: arXiv:2312.11943v1
- Version date: 2023-12-19
- Authors: Aamal Hussain, Francesco Belardinelli
- URL: https://arxiv.org/abs/2312.11943
- Use: stability analysis of multi-agent learning in competitive network games, including conditions under which connectivity/local interaction structure affects instability onset in the studied model.
- Verification boundary: conclusions remain tied to the paper’s competitive-game parameterization and asymptotic/statistical assumptions; they are not a universal stability law for arbitrary multi-agent or LLM-agent systems.

## S35 — Distributed Optimization via Kernelized Multi-armed Bandits

- Type: `E4_PREPRINT`
- Identifier: arXiv:2312.04719v1
- Version date: 2023-12-07
- Authors: Ayush Rai, Shaoshuai Mou
- URL: https://arxiv.org/abs/2312.04719
- Use: decentralized kernelized multi-armed-bandit formulation for distributed global optimization, including MA-IGP-UCB and delayed extension results under the paper’s RKHS/network assumptions.
- Verification boundary: the regret bounds and privacy/communication trade-offs remain paper-specific; they do not establish a repository implementation or generalized multi-agent convergence guarantee.

## August 24–27 registry reconciliation

- S33, S34, and S35 are retained as distinct canonical sources after source-identity review.
- S35 historical generated research originally carried incorrect author names; current canonical authors are `Ayush Rai, Shaoshuai Mou`.
- the source that had been introduced as `S36` on 2026-08-27 is RAFA, already canonical as S10. It is therefore **not** retained as a second source ID. The stable identifier remains recorded only in the S10 source block so registry parsers do not misassign it to S35.
- the 2026-08-27 bilingual Memory-System research chunk remains historical evidence of a later RAFA revisit; current source identity resolves to S10.

## S36 — Near Optimal Memory-Regret Tradeoff for Online Learning

- Type: `E4_PREPRINT`
- Identifier: arXiv:2303.01673v2
- Version date: 2023-03-09
- Authors: Binghui Peng, Aviad Rubinstein
- URL: https://arxiv.org/abs/2303.01673
- Use: provided the memory-regret tradeoff lower bound against an adaptive adversary $\mathcal{O}(\sqrt{n}/\epsilon)$ space for $\epsilon T$ regret.
- Verification boundary: bounds depend on full feedback multi-expert assumptions and theoretical space limits, not a generalized multi-agent reinforcement learning guarantee.

## S37 — Joint Lyapunov Certificates for K-Agent Generative AI Governance

- Type: `E4_PREPRINT`
- Identifier: arXiv:2608.09087v1
- Version date: 2026-08-10
- Authors: Sriram Nagaraj
- URL: https://arxiv.org/abs/2608.09087
- Use: abstract-supported joint Lyapunov analysis, critical-coupling, noise-floor, and zero-knowledge-attestation claims under the paper's linear, homogeneous, state-independent-noise assumptions.
- Verification boundary: checked against official arXiv identity and abstract on 2026-08-31; exact formula transcription, numerical studies, cryptographic construction, repository implementation, and reproduction were not independently re-certified in this pass.

## S38 — Provably Fast Convergence of Independent Natural Policy Gradient for Markov Potential Games

- Type: `E2_PEER_REVIEWED`
- Identifier: arXiv:2310.09727v2; NeurIPS 2023 Main Conference Track
- Version date: 2023-10-27
- v1 date: 2023-10-15
- Authors: Youbang Sun, Tao Liu, Ruida Zhou, P. R. Kumar, Shahin Shahrampour
- URL: https://arxiv.org/abs/2310.09727
- Proceedings: https://proceedings.neurips.cc/paper_files/paper/2023/hash/8936fa1691764912d9519e1b5673ea66-Abstract.html
- DOI: 10.52202/075280-1907
- Use: independent natural policy gradient in Markov potential games; the paper reports asymptotic attainment of an epsilon-Nash equilibrium within `O(1/epsilon)` iterations under its technical assumptions, including exact policy evaluation and the suboptimality-gap condition.
- Verification boundary: source identity, v2 date, authors, peer-reviewed venue, and abstract-level proposition were independently checked during the 2026-09-01 reconciliation. Exact equation transcription in the historical 08-31 Daily chunk, repository implementation, and experimental reproduction were `NOT_RECERTIFIED_IN_THIS_PASS` / `REFERENCE_ONLY` / `NOT_TESTED` respectively.


## S39 — Provably Safe Decentralized Contingency MPC under State-Only Information and Limited Sensing for Nonlinear Multi-agent Systems

- Type: `E4_PREPRINT`
- Identifier: arXiv:2608.30874v1
- Version date: 2026-08-31
- Authors: Max Studt, Georg Schildbach
- URL: https://arxiv.org/abs/2608.30874
- Use: memory-free, state-dependent safe-set interaction mechanism and Lyapunov-type convergence bounds for decentralized contingency MPC.
- Verification boundary: explicitly assumes the contingency cost is bounded by a recursively maintained scalar bound $\hat J_i^{\mathrm c}(t)$ which monotonically decreases; does not universally guarantee safe fallback outside the localized control problem parameterization.


## S40 — TAPE: Leveraging Agent Topology for Cooperative Multi-Agent Policy Gradient

- Type: `E4_PREPRINT`
- Identifier: arXiv:2312.15667v3
- Version date: 2024-01-15
- v1 date: 2023-12-25
- Authors: Xingzhou Lou, Junge Zhang, Timothy J. Norman, Kaiqi Huang, Yali Du
- URL: https://arxiv.org/abs/2312.15667
- Use: topology-based policy-gradient objectives that use coalition utility to balance cooperation against centralized-decentralized mismatch in cooperative MARL.
- Verification boundary: the paper's agent topology describes which agents' utilities enter policy updates; it is explicitly not the test-time communication network. The topology may be arbitrary subject to self-consideration edges. The stochastic policy-improvement theorem is stated for tabular policies and sufficiently small updates; Erdős–Rényi topology is used in the paper's graph analysis/experiments and in the variance relation of Theorem 2, not as a universal prerequisite for Theorem 1.
- Correction 2026-09-24: the prior registry entry conflated the v1 date with v3 and over-compressed the topology/theorem assumptions. Historical generated prose remains point-in-time evidence; current source interpretation uses the corrected identity and boundary above.

## S41 — Replication-proof Bandit Mechanism Design with Bayesian Agents

- Type: `E4_PREPRINT`
- Identifier: arXiv:2312.16896v2
- Version date: 2025-01-31
- v1 date: 2023-12-28
- Authors: Suho Shin, Seyed A. Esmaeili, MohammadTaghi Hajiaghayi
- URL: https://arxiv.org/abs/2312.16896
- Use: hierarchical exploration-then-commit framework and replication-proof equilibrium
- Verification boundary: explicitly assumes stochastically ordered family of arms and discrete priors; ensures sublinear regret for truthful behavior.


## S42 — On Sparse Modern Hopfield Model

- Type: `E4_PREPRINT`
- Identifier: arXiv:2309.12673v2
- Version date: 2023-11-29T22:45:39Z
- Authors: Jerry Yao-Chieh Hu, Donglin Yang, Dennis Wu, Chenwei Xu, Bo-Yu Chen, Han Liu
- URL: https://arxiv.org/abs/2309.12673
- Use: sparsemax-based energy and retrieval dynamics for modern Hopfield networks
- Verification boundary: bounds and exact capacity rely on explicit distribution and norm bounds of memory patterns.

## S43 — ToolChain*: Efficient Action Space Navigation in Large Language Models with A* Search

- Type: `E4_PREPRINT`
- Identifier: arXiv:2310.13227v1
- Version date: 2023-10-20
- Authors: Yuchen Zhuang, Xiang Chen, Tong Yu, Saayan Mitra, Victor Bursztyn, Ryan A. Rossi, Somdeb Sarkhel, Chao Zhang
- URL: https://arxiv.org/abs/2310.13227
- Use: Proposed ToolChain*, an efficient tree search-based planning algorithm incorporating A* search to prune high-cost invalid tool actions, bounding exploration space dynamically.
- Verification boundary: Guarantees rely strictly on task-specific heuristic function quality from long-term memory and large language model self-consistency/imagination bounds, under specific multi-step API function call environments.


## S44 — Multi-Agent Resilient Consensus under Intermittent Faulty and Malicious Transmissions (Extended Version)

- Type: `E4_PREPRINT`
- Identifier: arXiv:2403.17907v1
- Version date: 2024-03-26
- Authors: Sarper Aydın, Orhan Eren Akgün, Stephanie Gil, Angelia Nedić
- URL: https://arxiv.org/abs/2403.17907
- Use: Proposed adaptive consensus dynamics against intermittent attacks via a windowed trust metric
- Verification boundary: Bound guarantees assume identical expected trust of legitimate transmissions, which are strictly higher than expected trust of malicious transmissions (d - c_j > 0), and connected legitimate graph.


## S45 — Discretized Distributed Optimization over Dynamic Digraphs
- Type: `E4_PREPRINT`
- Identifier: arXiv:2311.07939v2
- Version date: 2024-03-26T11:54:27Z
- Authors: Mohammadreza Doostmohammadian, Wei Jiang, Muwahida Liaquat, Alireza Aghasi, Houman Zarrabi
- URL: https://arxiv.org/abs/2311.07939
- Use: Proposed discretized distributed optimization over dynamic networks eliminating the need for real-time bi-stochastic weight redesigns under link removals.
- Verification boundary: Guarantees dynamically convergent optimization assuming the underlying dynamic network topology remains weight-symmetric and balanced.


## S46 — Accelerating the Convergence Rate of Consensus for Second-Order Multi-Agent Systems by Memory Information

- Type: `E4_PREPRINT`
- Identifier: arXiv:2303.14023v1
- Version date: 2023-03-24
- Authors: Jiahao Dai, Jing-Wen Yi, Li Chai
- URL: https://arxiv.org/abs/2303.14023
- Use: memory-assisted acceleration of consensus for second-order multi-agent systems, including one-tap and M-tap memory formulations under the paper's control/stability assumptions.
- Verification boundary: source identity, authors, first-version date, and abstract-level proposition are primary-source supported. The result is specific to the paper's second-order consensus/formation-control model and does not establish a general agent-memory mechanism, LLM-agent memory property, or repository implementation.

## S47 — Self-Play Q-learners Can Provably Collude in the Iterated Prisoner's Dilemma

- Type: `E4_PREPRINT`
- Identifier: arXiv:2312.08484v3
- Exact v3 date: 2025-12-19T22:24:49Z
- Authors: Quentin Bertrand, Juan Duque, Emilio Calvano, Gauthier Gidel
- URL: https://arxiv.org/abs/2312.08484
- Use: self-play epsilon-greedy Q-learning dynamics in the iterated prisoner's dilemma, including convergence toward a cooperative Pavlov / win-stay-lose-shift policy under the paper's stated assumptions.
- Verification boundary: base source identity, authors, and paper-level proposition are primary-source supported. The exact v3 submission date was reread on 2026-12-30; historical formula transcription remains unchecked in that reread. The result is bounded to the studied game, memory, initialization, learning-rate, discount/exploration assumptions and does not establish generic multi-agent collusion, repository implementation, or real-market behavior.

## S48 — Distributed Proximal-Correction Algorithm for the Sum of Maximal Monotone Operators in Multi-Agent Network

- Type: `E4_PREPRINT`
- Identifier: arXiv:2310.15607v1
- Version date: 2023-10-24
- Authors: Kai Gong, Liwei Zhang
- URL: https://arxiv.org/abs/2310.15607
- Use: Distributed proximal-correction algorithm and linear convergence rate guarantees under inexact criteria for maximal monotone operators.
- Verification boundary: Guarantees depend strictly on the strong monotonicity of the operator or Lipschitz continuity of the inverse operator at zero. Does not guarantee exact proximal operator execution without sub-problem solvers.

## S49 — Leveraging Partial Symmetry for Multi-Agent Reinforcement Learning

- Type: `E4_PREPRINT`
- Identifier: arXiv:2401.00167v1
- Version date: 2023-12-30
- Authors: Xin Yu, Rongye Shi, Pu Feng, Yongkai Tian, Simin Li, Shuhao Liao, Wenjun Wu
- URL: http://arxiv.org/abs/2401.00167v1
- Use: Proposed adaptive tuning of symmetry constraints in partially symmetric multi-agent reinforcement learning.
- Verification boundary: Theoretical bounds apply to bounded performance errors for partially symmetric Markov games. Requires hyperparameter tuning for decay rates.


## S50 — Sample Efficient Reinforcement Learning with Partial Dynamics Knowledge

- Type: `E4_PREPRINT`
- Identifier: arXiv:2312.12558v3
- Version date: 2024-06-03T06:17:33Z
- Authors: Meshal Alharbi, Mardavij Roozbehani, Munther Dahleh
- URL: https://arxiv.org/abs/2312.12558
- Use: Proposed optimistic Q-learning algorithm that achieves sublinear regret independent of state and action cardinalities by incorporating partial knowledge of additive disturbance models.
- Verification boundary: Theoretical regret bound guarantees strictly depend on the additive disturbance model assumption (independent of states and actions) and the presence of bounded approximation errors without structural mismatch amplifications.

## S51 — Semantic Fusion: Verifiable Alignment in Decentralized Multi-Agent Systems

- Type: `E4_PREPRINT`
- Identifier: arXiv:2601.12580v1
- Version date: 2026-01-18
- Authors: Sofiya Zaichyk
- URL: https://arxiv.org/abs/2601.12580
- Use: ontology-scoped validation, slice/global stuttering bisimulation, causal isolation, and communication-cost bounds for decentralized multi-agent semantic coordination
- Verification boundary: official arXiv abstract and HTML full text were checked on 2026-09-21. The deterministic slice/global bisimulation result depends on slice-scoped validation, reliable refresh propagation, and deterministic merge/no reordering. The stated `O(d)` communication bound is scoped to agents whose semantic slices intersect the update. The paper's simulation is author-reported validation, not independent repository reproduction, and does not establish an Agent Foundations collaboration runtime



## S52 — Macroscopic Motion Patterns from Generalized Velocity Rigidity in Multi-Agent Networks

- Type: `E4_PREPRINT`
- Identifier: arXiv:2609.18276v1
- Version date: 2026-09-16
- Authors: Ronghai He, Changhuang Wan
- URL: https://arxiv.org/abs/2609.18276
- Use: Generalized velocity rigidity for macroscopic multi-agent motion patterns, mapping the kinematic differential inclusion to curved flocking and spatial shearing.
- Verification boundary: Guarantees depend strictly on maintaining infinitesimal velocity rigidity at all times, with acceleration confined to the instantaneous null space. It regulates position indirectly and does not explicitly guarantee bounded formation size or collision avoidance.


## S53 — Internal State-Based Policy Gradient Methods for Partially Observable Markov Potential Games

- Type: `E4_PREPRINT`
- Identifier: arXiv:2604.00433v1
- Version date: 2026-04-01
- Authors: Wonseok Yang, Thinh T. Doan
- URL: https://arxiv.org/abs/2604.00433
- Use: Internal State-Based NPG for Partially Observable Markov Potential Games
- Verification boundary: Guarantees depend strictly on a bounded total variation distance $d_b$ between true belief states and approximate internal states, and strictly positive initial policy exploration. The average Nash Equilibrium gap convergence floor is bounded by the approximation error.



## S54 — Epistemic-Probabilistic Model for Guarded Multi-Agent LLM Coordination

- Type: `E4_PREPRINT`
- Identifier: arXiv:2609.29366v1
- Version date: 2026-09-24
- Authors: Mehdi Nasiri, Mohammad Saeed Arvenaghi, Sadegh Vaezi, Ebrahim Ardeshir-Larijani
- URL: https://arxiv.org/abs/2609.29366
- Use: Proposed an epistemic-probabilistic model and a neuro-symbolic architecture with a Guard to control execution against an authoritative state.
- Verification boundary: Bound guarantees (e.g., conditional ranking progress) require a non-goal state waiting time bounded by a geometric random variable of mean 1/varepsilon, restricted to the source-compatible knowledge fragment, and do not imply an implemented validation in a general agent environment.



## S58 — Relational Weight Optimization for Enhancing Team Performance in Multi-Agent Multi-Armed Bandits

- Type: `E4_PREPRINT`
- Identifier: arXiv:2410.23379v1
- Version date: 2024-10-30
- Authors: Monish Reddy Kotturu, Saniya Vahedian Movahed, Paul Robinette, Kshitij Jerath, Amanda Redlich, Reza Azadeh
- URL: https://arxiv.org/abs/2410.23379
- Use: Daily Research Chunk (Architecture Principles)
- Verification boundary: Verified from LaTeX source. The convergence of running consensus requires a doubly stochastic matrix $P$ with maximum eigenvalue equal to 1, and only implies stable convergence to a constant when considering network regret. Negative values in $P$ via FDLA optimization may accelerate convergence in certain theoretical networks.

## S61 — Offline-to-Online Multi-Agent Reinforcement Learning with Offline Value Function Memory and Sequential Exploration

- Type: `E4_PREPRINT`
- Identifier: arXiv:2410.19450v3
- Version date: 2026-03-04T16:33:38Z
- Authors: Hai Zhong, Xun Wang, Zhuoran Li, Longbo Huang
- URL: https://arxiv.org/abs/2410.19450
- Use: Daily Research Chunk (Memory System)
- Reason for selection: Provides Offline Value Function Memory (OVM) mechanism and sequential exploration strategies to preserve offline knowledge and adapt seamlessly to online fine-tuning in MARL settings.
- Actually extracted paragraphs or formulas: Extracted the OVM loss mechanism $\mathcal{L}_{\text{OVM}}$ which trades off between the offline memory target $\bar{Q}_{\text{OVM}}$ and the online temporal difference target.
- Verification boundary: Verified from LaTeX Source. The loss function assumes bounded temporal difference targets and relies on the $\lambda_{\text{memory}}$ coefficient, bounded by $1$ and annealed to $\lambda_{\text{memory\_end}}$, without guaranteeing general non-stationary convergence outside these conditions.

## S62 — Logarithmically Quantized Distributed Optimization over Dynamic Multi-Agent Networks

- Type: `E4_PREPRINT`
- Identifier: arXiv:2410.20345v1
- Version date: 2024-10-27
- Authors: Mohammadreza Doostmohammadian, Sérgio Pequito
- URL: https://arxiv.org/abs/2410.20345
- Use: Daily Research Chunk (Collaboration System)
- Reason for selection: Addresses logarithmic quantization in distributed optimization over dynamic networks, proving exact convergence instead of just converging to an error neighborhood.
- Actually extracted paragraphs or formulas: Extracted the gradient tracking differential equation: $\dot{\mathbf{x}}_i = \sum_{j=1}^{n} w_{ij}^{\theta} (q(\mathbf{x}_j)-q(\mathbf{x}_i)) - \alpha \mathbf{y}_i$.
- Verification boundary: Verified from LaTeX Source. The mathematical mechanism proves asymptotic global stability for the continuous-time system under sufficiently small learning rates $\alpha$, but does not guarantee the exact convergence rate.

## S64 — Decentralized Event-Triggered Online Learning for Safe Consensus of Multi-Agent Systems with Gaussian Process Regression

- Type: `E4_PREPRINT`
- Identifier: arXiv:2402.03174v1
- Version date: 2024-02-05
- Authors: Xiaobing Dai, Zewen Yang, Mengtian Xu, Fangzhou Liu, Georges Hattab, Sandra Hirche
- URL: https://arxiv.org/abs/2402.03174
- Use: Daily Research Chunk (Collaboration System)
- Reason for selection: Addresses decentralized multi-agent learning with unknown dynamics, providing a mathematical event-trigger mechanism to bound prediction errors while proving ultimate convergence bounds (safe consensus) mathematically rather than just empirically.
- Actually extracted paragraphs or formulas (historical): Extracted the trigger function $\rho(x_i, \bar{x}_i) = \eta_i(x_i) - \max \left\{ c |x_i - \bar{x}_i| - \sqrt{N-1} \underline{\eta} , \underline{\eta} \right\}$ and the consensus error bound $\lim_{t \to \infty}\| \tilde{\bm{x}}(t) \| \le 2 c^{-1} N \underline{\eta}$; the latter was recorded without its probability qualification.
- Verification boundary: the historical extraction was labelled `Verified from LaTeX Source`. On 2026-12-30, the [fixed v1 PDF](https://arxiv.org/pdf/2402.03174v1) and [HTML, Theorem 1, Eq (17)](https://arxiv.org/html/2402.03174v1#Thmtheorem1) agree that $\Pr\{\lim_{t\to\infty}\|\bm{x}(t)-\bm{1}_N\bar{x}^*\|\le\epsilon\}\ge 1-N\delta$, with $\epsilon=2c^{-1}N\underline{\eta}$ and $0<\delta<1/N$. This is probabilistic approximate average consensus under the connected undirected topology, controlled dynamics, data and GP assumptions, not unconditional or exact convergence. No local controller implementation or paper experiment reproduction.


## S65 — Adversarial Network Optimization under Bandit Feedback: Maximizing Utility in Non-Stationary Multi-Hop Networks

- Type: Paper
- Identifier: arXiv:2408.16215v1
- Version date: 2024-08-29
- Authors: Yan Dai, Longbo Huang
- URL: http://arxiv.org/abs/2408.16215v1
- Use: Daily Research Chunk (Tool System)
- Reason for selection: Provides rigorous bounds for multi-hop utility maximization under bandit feedback, directly informing non-stationary multi-step tool routing.
- Actually extracted paragraphs or formulas: Extracted the utility gap convergence bound: $\frac 1T \mathbb{E}\left [\sum_{t=1}^T \left (g_{t}(\mathring{\bm \lambda}(t)) - g_{t}(\bm \lambda(t))\right )\right ]=\mathcal{O}_T(V^{-1})$.
- Verification boundary: Verified from LaTeX Source. The guarantee requires bounded feasible action sets and Lipschitz continuous, concave utility functions, assuming bandit feedback without full gradient knowledge.


## S66 — On the Optimal Regret of Locally Private Linear Contextual Bandit
- Type: Canonical Source
- Identifier: arXiv:2404.09413v1
- Version date: 2024-04-15
- Authors: Jiachun Li, David Simchi-Levi, Yining Wang
- URL: http://arxiv.org/abs/2404.09413v1
- Use: Daily Research Chunk (Tool System)
- Reason for selection: Provides rigorous regret bounds for linear contextual bandits under local privacy constraints, offering tools for privacy-preserving bounded tool routing.
- Actually extracted paragraphs or formulas (historical): the original entry attributed the cumulative regret bound $O(n_1 + A^2\sum_{t=2}^{t_0} n_t\mathcal{E}_{\alpha,\delta}(n_{t-1}))$ to `Algorithm 2 (RegCB.Elimination)`.
- Current fixed-version correction (2026-12-30): [v1 PDF, Section 3/Theorem 3 and Section 4.7/Theorem 4](https://arxiv.org/pdf/2404.09413v1) and [HTML, Theorems 3.2 and 4.7](https://arxiv.org/html/2404.09413v1) agree on the mechanism despite different theorem numbering. Algorithm 1 is action elimination (simplified RegCB.Elimination); Algorithm 2 is layered private linear regression (LPLR). The former's conditional bound is $O(n_1 + A^2\sum_{\tau=2}^{\tau_0}n_\tau\mathcal{E}_{\alpha,\delta}(n_{\tau-1}))$ when the oracle success conditions hold for all action/epoch oracles. The final stated bound uses the prescribed epoch schedule, LPLR parameters and horizon exponent `1/2+2β`.
- Verification boundary: the original LaTeX verification label is historical. Section 1.1 specifies finite actions, bounded linear features/rewards and stochastic contexts sampled from a common unknown distribution; the authors explicitly exclude adaptively adversarial contexts in that analysis. The previous reference to non-stationary distribution environments is not supported. Privacy guarantee concerns the paper-defined local differential privacy policy, not arbitrary Agent tool routing, and no implementation or independent experiment is claimed.

## S67 — Critic as Lyapunov function (CALF): a model-free, stability-ensuring agent

- Type: `E4_PREPRINT`
- Identifier: arXiv:2409.09869v1
- Version date: 2024-09-15
- Authors: Pavel Osinenko, Grigory Yaremenko, Roman Zashchitin, Anton Bolychev, Sinan Ibrahim, Dmitrii Dobriborsci
- URL: https://arxiv.org/abs/2409.09869
- Use: 2026-10-19 Daily Research Chunk (Architecture Principles), English and Chinese
- Reason for selection: Examines an online model-free critic-as-Lyapunov control agent with a nominal stabilizer as a fallback under its stated dynamical assumptions.
- Actually extracted paragraphs or formulas: Quadratic class-ℶ-infinity bounds `kappa_low(r)=C_low*r^2`, `kappa_up(r)=C_up*r^2`; critic decrease and fallback-policy constraint scheme as described in the source-linked bilingual research chunk.
- Verification boundary: Paper metadata and abstract cross-checked against arXiv:2409.09869v1. Paper-only source eligibility; no independent theorem reproduction, local controller implementation, host-runtime tests, general safety guarantee or durable-claim admission. Source identity registration is not verification of mathematical correctness.
- Provenance correction: Source block admitted during explicit human-authorized pre-merge GPT-6 review on 2026-10-19. Original Jules bilingual research text and `S67` citation preserved; earlier unregistered `S67` gap was recorded in this PR review.

## Registry-state rule

The canonical current range is the contiguous sequence from `S01` through the highest registered `Sxx` entry present in this file at the reviewed revision.

Do not place a fixed historical upper-bound sentence in the middle of the registry. A later legitimate source addition changes registry state, not evidence vocabulary. Historical source counts belong to dated research/reconciliation records, not to this current registry authority.



## S59 — Cooperative Multi-Agent Constrained Stochastic Linear Bandits

- Type: `E4_PREPRINT`
- Identifier: arXiv:2410.17382v1
- Version date: 2024-10-22
- Authors: Amirhossein Afsharrad, Parisa Oftadeh, Ahmadreza Moradipari, Sanjay Lall
- URL: https://arxiv.org/abs/2410.17382
- Use: Daily Research Chunk (Tool System)
- Reason for selection: Provides algorithms for networked constrained linear bandit problems, offering rigorous multi-agent regret bounds for exploration-exploitation phases with communication delays.
- Actually extracted paragraphs or formulas: Extracted the MA-OPLB regret bound $R(T) \leq O(T^{\frac{1}{2}}(\tau-c_0)^{-1})$ and the mix function algorithm $\alpha_{h+1}^i = \frac{c_h}{c_{h+1}} z_h^i - \frac{c_{h-1}}{c_{h+1}} \alpha_{h-1}^i$.
- Verification boundary: Verified from LaTeX Source. Guarantees strictly depend on assumptions such as the spectral gap of the structure matrix $(1 - |\lambda_2|)$ and the cost gap of a known feasible action. The lack of estimation update during communication periods contributes to an increase in regret.

## S55 — Multi-Agent Flow Matching with Decoupled Generative Guidance
- Type: Canonical Source
- Identifier: arxiv-2609.38133v1
- Version date: 2026-09-29
- Authors: Ruoyu Lin, Magnus Egerstedt, Fabio Pasqualetti
- URL: http://arxiv.org/abs/2609.38133v1
- Use: Daily Research Chunk (Architecture Principles)
- Verification boundary: Verified from LaTeX Source


## S56 — Dynamics and Convergences for Markov Coevolutionary Opinion Formation Games in Dynamic Social Networks
- Type: Canonical Source
- Identifier: arxiv-2607.05580v3
- Version date: 2026-08-06
- Authors: Po-An Chen, Chi-Jen Lu, Chuang-Chieh Lin, Jim Shi, Chih-Chieh Hung
- URL: http://arxiv.org/abs/2607.05580v3
- Use: Daily Research Chunk (Collaboration System)
- Verification boundary: Verified from LaTeX Source


## S57 — Consensus and Factual Dynamics in Large Populations of Interacting Language Models
- Type: `E4_PREPRINT`
- Identifier: arxiv-2609.39211v1
- Version date: 2026-09-30
- Authors: Emanuele Ricco, Elia Onofri, Vincenzo Sammartino, Roberto Di Pietro
- URL: http://arxiv.org/abs/2609.39211v1
- Use: Daily Research Chunk (Collaboration System)
- Reason for selection: Provides a rigorous study on how consensus dynamics decouple from factual correctness in LLM populations, directly informing decentralized multi-agent topologies.
- Actually extracted paragraphs or formulas: Extracted the whitened spin projection mechanism and the equations for Semantic Magnetisation $\mathbf{m}(t) = \frac{1}{N_a}\sum_{i=1}^{N_a}\mathbf{s}_i(t)$ and Semantic Cohesion $\bar{c}(t) = \frac{2}{N_a(N_a-1)}\sum_{i<j}\mathbf{s}_i(t)\cdot\mathbf{s}_j(t)$.
- Verification boundary: Verified from LaTeX Source
- Current verified-core relation: `AF-COLLAB-006`
- Current review disposition: `ACCEPTED_FOR_VERIFIED_CORE` as a bounded documentary claim only
- Repository implementation: `REFERENCE_ONLY`
- Repository validation: `NOT_TESTED`
- Non-claim: consensus, cohesion, or interaction convergence is not factual correctness, truth, safety, or repository runtime behavior

## S63 — Online Convex Optimization with Memory and Limited Predictions
- Type: Academic Paper
- Identifier: arxiv-2410.23574
- Version date: 2025-12-25T01:43:07Z (v3); originally submitted 2024-10-31T02:33:47Z (v1)
- Authors: Zhengmiao Wang, Zhi-Wei Liu, Ming Chi, Xiaoling Wang, Housheng Su, Lintao Ye
- URL: http://arxiv.org/abs/2410.23574v3
- Use: Constraints on predictive memory windows.
- Verification boundary: Eq (1) is total cost; Eq (3) defines dynamic regret; Theorem 1 bounds initialization-phase regret; Theorem 2 gives the full prediction-window regret bound (Eq (12)). These results do not verify an agent memory runtime.

## 2026-09-23 dual-view annotation for S52

### View 1 — N-1 / 2026-09-22 source-entry calibration

S52 / arXiv 2609.18276v1 is a canonical bibliographic source identity. Registration establishes provenance/identity only.

### View 2 — N / 2026-09-23 current interpretation

Current repository use keeps S52 at paper-level evidence. Later blueprint/current-owner state does not convert registration into verified-core admission, implementation, validation, or independent reproduction.

```text
SOURCE_REGISTRATION_AT_N_MINUS_1
+
CURRENT_MAPPING_AT_N
!= VERIFIED_CORE_ADMISSION
!= IMPLEMENTATION
!= VALIDATION
```
## S60 — An invariance principle based concentration result for large-scale stochastic pairwise interaction network systems

- Type: Paper
- Identifier: arXiv:2410.22820v1
- Version date: 2024-10-30T08:57:16Z
- Authors: Giacomo Como, Fabio Fagnani, Sandro Zampieri
- URL: http://arxiv.org/abs/2410.22820v1
- Use: Architecture Principles (PIN Systems Concentration via Mean-Field Lyapunov Function)
- Verification boundary: Theorem 2

## 2026-09-24 full-period source-registry annotation

### A1 / N-1 cutoff — September source history through 2026-09-23

- Re-read the September source-registration / revisit history through the 2026-09-23 cutoff together with the current S01–S52 registry state.
- Canonical identity, paper evidence, mapping, implementation, validation, and verified-core admission remain separate states.
- Revisited canonical sources do not become new independent source support merely because they appear on another Daily or system surface.
- The registry is current provenance/identity authority; historical Daily counts and point-in-time mapping language remain historical evidence.
- No 2026-09-23 Daily source addition is inferred from current registry presence where no such original Daily contribution is retained.


## 2026-10-04 special source-registry closeout

At this special closeout, the current canonical contiguous source range is `S01` through `S57`.

S57 is retained as one canonical external scientific source identity:

```text
arXiv:2609.39211
v1 provenance
E4_PREPRINT
checked LaTeX source surface
```

The 2026-10-04 disposition does not create a second source identity and does not upgrade the paper into repository implementation or experimental reproduction.

```text
SOURCE_REGISTRATION
!= CLAIM_TRUTH
!= LOCAL_IMPLEMENTATION
!= VALIDATION_EXECUTION
```

## 2026-10-14 S63 forward provenance correction
- Native production PR: #284; original source registration retained under the same S63 identity
- arXiv:2410.23574v3 source version date: 2025-12-25T01:43:07Z, distinct from v1 submission on 2024-10-31T02:33:47Z
- Eq (1) total cost; Eq (3) dynamic regret; Theorem 1 initialization regret; Theorem 2 / Eq (12) prediction-window dependent overall regret
- Paper guarantee does not imply runtime or general agent-memory performance; current mapping stays DESIGN_CANDIDATE / NOT_IMPLEMENTED / NOT_TESTED
- Primary version and full text: https://arxiv.org/abs/2410.23574 and https://arxiv.org/html/2410.23574v3

## 2026-10-16 forward reconciliation — historical `S63` label collision, no silent alias promotion
- Original 2026-10-12 architecture PR #274 used `S63` for `Safe Multi-Agent Reinforcement Learning for Behavior-Based Cooperative Navigation` (arXiv:2312.12861v3) in English and Chinese Architecture Principles, but did not add a matching canonical SOURCES.md source registration.
- The current `## S63` canonical source in this registry is instead `Online Convex Optimization with Memory and Limited Predictions` (arXiv:2410.23574v3), introduced under 2026-10-14 native PR #284 and separately corrected in #285.
- These are two different paper objects, subjects, source versions and source roles. The shared literal `S63` label in historical architecture text is a collision, not evidence of identity or supersession.
- Source lookup gate: `S63` alone is AMBIGUOUS across current repository text; resolve by exact arXiv ID+version+paper title+original PR before reading mathematics, judging source support or transferring a claim.
- Registry authoritative current mapping remains `S63 -> arXiv:2410.23574v3` for the memory-system paper, pending separately reviewed source-ID governance. Do not invent or automatically assign a replacement number for arXiv:2312.12861v3.
- Preserve original Oct12 and Oct14 sections and PR histories byte-for-byte; this is a dated reconciliation note, not an original-producer rewrite or retrospective S63 registration.
- Current disposition: SOURCE_ID_COLLISION_OPEN / ORIGINAL_ARXIV_OBJECTS_DISTINCT / NO_NEW_ID_ALLOCATED / CLAIM_TRANSFER_BY_S63_ONLY_BLOCKED.
- Verification performed: compared current source register and EN/ZH architecture citation strings and original PR source scope; no external math theorem replication or document validation command executed here.


## 2026-12-30 exact-version bibliographic reconciliation / 精确版本书目对账

Current observation: an exact-version arXiv abstract-page reread of the 58 versioned canonical records, including their submission-history entries and author lists. The following fields are corrected in their owning registry rows; the old values remain visible here and in the earlier Git revision. This is a later bibliographic review, not a historical Jules retrieval receipt or theorem verification.

本次重新读取 58 项 canonical arXiv 精确版本摘要页及版本历史、作者字段，下表修正现行登记字段，原字段与此前 Git 版本仍可追溯，本次复核不替代 Jules 历史采集回执，也不构成定理复现

| Source / 来源 | Previously recorded / 原登记 | Current exact-version primary surface / 当前一手版本 |
| --- | --- | --- |
| S33 | v3 date not recertified | [v3](https://arxiv.org/abs/2312.15847v3), 2025-05-09T01:41:45Z |
| S42 | 2023-09-22 | [v2](https://arxiv.org/abs/2309.12673v2), 2023-11-29T22:45:39Z |
| S43 | Yuchen Zhuang only | [v1](https://arxiv.org/abs/2310.13227v1), eight authors listed in the corrected row |
| S45 | 2023-11-14 | [v2](https://arxiv.org/abs/2311.07939v2), 2024-03-26T11:54:27Z |
| S47 | title omitted Self-Play; v3 date not recertified | [v3](https://arxiv.org/abs/2312.08484v3), 2025-12-19T22:24:49Z |
| S50 | 2023-12-19 | [v3](https://arxiv.org/abs/2312.12558v3), 2024-06-03T06:17:33Z |
| S59 | Amirhossein Reisizadeh, Negar Kiyavash | [v1](https://arxiv.org/abs/2410.17382v1), Amirhossein Afsharrad, Parisa Oftadeh, Ahmadreza Moradipari, Sanjay Lall |
| S61 | 2024-10-25; Yi Ma, Chenyang Wu, Yunsheng Tian, Guannan Zhang, Jianye Hao | [v3](https://arxiv.org/abs/2410.19450v3), 2026-03-04T16:33:38Z; Hai Zhong, Xun Wang, Zhuoran Li, Longbo Huang |

All canonical IDs, historic study text, source-use boundaries and implementation/validation statuses are preserved. This review is restricted to bibliographic identity, authors and version chronology; it does not resolve the S22 theorem-surface conflict or the historical S63 label collision.

The S06 live URL now presents December 2026 v2, whereas its registered edition is January 2026 v1. Both publisher files are retained at [fixed upstream revision](https://github.com/anthropics/claude-constitution/tree/6ac324c75ae4c1e52c222b0a4c7ad10a2269a6f6), with [publisher changelog](https://github.com/anthropics/claude-constitution/blob/6ac324c75ae4c1e52c222b0a4c7ad10a2269a6f6/CHANGELOG.md); this pins v1 without promoting v2 evidence. The historical noncanonical S63 alias points to [arXiv:2312.12861v3](https://arxiv.org/abs/2312.12861v3), dated 2025-10-19T00:00:39Z, by Murad Dawood, Sicong Pan, Nils Dengler, Siqi Zhou, Angela P. Schoellig and Maren Bennewitz. It remains distinct from canonical S63; no new ID is assigned.
