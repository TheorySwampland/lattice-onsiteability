# 版本与研究边界 · Source and scope

本稿沿用既有构造及证明，加入后续独立补证。题面、论文版本、原稿与复核意见分别定版。未发现覆盖全部条件的公开结果只反映下述检索范围，不能用于宣称首创、开放性或优先权。版本标识用于追溯，读者无需登录题库或取得旧稿。

The paper develops an existing construction with subsequent independent arguments. This record distinguishes the problem, the mathematical drafts, the source papers and the proof-assistant record. It reports a bounded comparison through 12 December 2026 UTC. It gives no priority or open-status guarantee. The equations and proofs needed for review are in the two papers.

## 题面 · Formulation

* *Theoretical Physics Research Atlas*, Problem 96, *Completeness of fermionic lattice onsiteability obstructions*, admitted 22 October 2026. Collection at `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`. The earlier collection at `c239c9dc470205da00724fa3d3b5600855714993` gave the same mathematical text. The original entry has SHA-256 `abb871a82dc80372effa656078e881368b9995d5c2b7d847673519d5d9cc9eef`. The copy with relative links expanded has SHA-256 `e2e50937e77f5db9cd4a41d32188f3d00cca49606d7e3f3b51ceeabf3cb1fd22`. The [clause map](mapping.md) gives the correspondence. No authenticated link is needed.
* 第 18 行只有有限模式数的条件，第 40 行约束物理辅助输入，第 65 行直接允许稳定化的是边界电路代表。故本文保留零模式，优先采用先算缺陷、后加真表示的完整分次检验。选盘时即可扩充是另列的命题。第 67 行半区间规则的使用要求关注全部有效模式。检验区间与原来取相同张量恒等缺陷，仍不能据此断定两套盘共轭相同。
* Lines 18, 40, 65 and 67 leave a real distinction between the original mode count, the physical ancillary representation, the timing of adding matrices for a boundary circuit, and the action on them during the interval calculation. The paper permits zero modes, prioritizes the late fully graded interpretation, and also treats disk-level padding. A common amplified defect alone does not determine the conjugation of mixed operators.

## 数学稿与勘误 · Mathematical provenance

| 固定版本 · Revision | 取用与改动 · Use in the paper |
| --- | --- |
| `70cb5d33a3f1449119fd098a38658087bbb59876`, unit tree `23e9ef7478c02aa358c469e442a2c8ce6b1dba5d` | 原自足稿及分路线证明。The starting draft supplied the graded reference, finite-volume cancellation, local density method, cut and sewing strategy, endpoint comparison and Majorana construction. SHA-256 of `proof.md` is `11b6cdc9b77ceab99fcb8f43a1a5f4b307c6bb7c0da67d120f9145a3d835d521`. Its proposed unqualified equivalence is not used as a premise. |
| `35bff4b5c928f6b83d2354a5f47a31084583ad02` and `0a17c98f12fe9849e96d15025c41287791d11869` | 双语稿的盘级证明与时点分离。This paper's earlier revisions include the repaired geometry, the explicit nonzero scalar example and a five-qubit square-lattice domain-wall implementation. |
| `0d4f3430599269208c12227823743b81b2c8def0` and `d4900c3658d28d94e42471c4403d486e512159b2` | 平行推导的三价格点畴壁与双端恒等式。The cyclic pullback and endpoint argument were compared with a separate derivation using a trivalent lattice and an ordered transport calculation. The paper uses the square circuit and a two-stage change keeping one endpoint fixed. |
| `c862b7c74b3302494992a868b772f081413c5995`, `bf6a0b10cbdab340640aba2346e1213460ad7130` | 直接采用原生因子的素因子论证、端点次数校正和旁观反例。The native-resource argument and the two integral cycles are used directly. §12.2 writes the scalar action in the paper's triangular input-label convention. |
| `1144556cc2e74c206c33430174b352fbd9840013` | 更新有限检验、任意圆心的平直窗口、四步交换和纯玻色分界。The later finite test, timing comparison and two-slot proof replace a longer disk routing argument. The finite examples include the accompanying integral cycle and signed exchange checks. See [notice](../NOTICE.md). |

The amended proofs address three specific issues in the earlier drafts.

* `local-sewing-route.md`, lines 41, 47, 64, 83 and 85. An arbitrary disk lift cannot be assumed to be a circuit on a square tile. Lemma 6.1 reads a raw index in one common lattice window. Lemma 6.2 reconstructs the disjoint lifts from the actual gates, using signed shifts only on the inside of each tile. Theorem 4.3 gives a depth-two normal form on a window of at least $12r$ columns, gate widths at most $4r$ and end margins at most $5r$. Section 7 fixes these bounds before the tile scale and uses only fixed-label propagation at that stage.
* `constructive-route.md`, lines 569–585. Different disk supports require a common effective parity before taking a quotient. Section 5.1 adds an honest companion to each missing factor, preserving the old multiplication defects exactly. Merely extending the mask introduces a parity multiplier. The example following Theorem 12.1 also exhibits dependence on the internal split if part of the grading is omitted.
* 旧稿不能从任意盘代表推出方形上有支撑适配电路，不能在面尺度定下后才选边界传播界，也不能直接把两个有效宇称不同的盘相除。上述三处由定理 4.3、§5.1、§6、§7 分别补齐。2026-12-12 的独立复核文本固定在 SHA-256 `9457b8fad4bb03ff286549bf5a8c56304a9aa43407dd2675e2310fb7a476dc89`，含时点与旁观例的末次评估。其结论仍属纸面复核。The mathematical status remains under review.

## 公开原文 · Public literature

* [Chavda and Kobayashi, v3](https://arxiv.org/abs/2608.12455v3), [restriction formulas](https://arxiv.org/html/2608.12455v3#S5) and [Conjecture 1](https://arxiv.org/html/2608.12455v3#S8). The source uses a complex fermion at each site. Its split-extension theorem is one-dimensional. The 26 September revision updates the nonsplit discussion in light of [Kobayashi, Inamura and Shiozaki](https://arxiv.org/abs/2609.12042v1). The latter's exponentially quasi-local realization has different hypotheses. 本文未把非分裂示例扩大为排除所有对称可逆相的论断。
* [Shirley, Zhang, Ji and Levin, v1](https://arxiv.org/abs/2507.21267v1) and [published article](https://doi.org/10.1103/zrs1-j2xd) supply the bosonic rational-flow obstruction and the domain-wall mechanism. [Seifnashri and Shirley](https://doi.org/10.1103/bscj-r5tg) treat spin chains. [Kawagoe and Shirley, v2](https://arxiv.org/abs/2507.07430v2) give the bosonic endpoint method. The extension multiplier and the signed endpoint factors require a separate calculation here.
* [Gross, Nesme, Vogts and Werner](https://doi.org/10.1007/s00220-012-1423-1) and [Fidkowski, Po, Potter and Vishwanath](https://doi.org/10.1103/PhysRevB.99.085115) are the index and exchange precedents. See the [four exchange layers](https://arxiv.org/pdf/1703.07360v1#page=3). Lemma 11.3 fixes the sign by the explicitly displayed quarter rotation. [Kwan, Long and Haah, v2](https://arxiv.org/abs/2609.09317v2), revised 7 December, corrects the proofs of 3.43 and 5.21. The present proof uses its own finite windows and makes no inference from a decomposition of a single two-dimensional QCA to a common symmetry conjugator.
* [Bulmash and Barkeshli, §IV.B.4](https://link.aps.org/accepted/10.1103/PhysRevB.105.155126) already give the operation represented by $T_\omega$. Here it is calculated from the specified interval split and realized by a controlled circuit. [Benson's finite-group answer](https://mathoverflow.net/a/498724) motivates the central extension in §12.2. The two detecting integral cycles and their evaluations are given in full.
* [Yao and Kobayashi](https://arxiv.org/abs/2611.15857v1) treat crystalline equivalence for bosonic anomalies. [Kawasumi and Tachikawa](https://arxiv.org/abs/2611.35862v1) address one spatial dimension. [Su](https://arxiv.org/abs/2611.31366v1) permits nonlocal relocalization of Dirac symmetries. [Numasawa, Tsuji and Watanabe](https://arxiv.org/abs/2612.05797v1) study specified Villain boundary conditions. Their settings differ from the exact periodic finite-depth problem. 这些相近工作的维数、局域性或输入模型不同，未把它们列为本稿的新结论。

## 相关检索 · Related work search

The comparison used the problem title, the source identifiers, and combinations of `onsiteability`, `fermionic anomaly`, `fermionic symmetry`, `boundary index`, `Majorana`, `CAR` and `quantum cellular automata`. The following fixed software revisions and public catalogs supplement the literature check.

| 记录 · Source | 相关范围 · Boundary |
| --- | --- |
| [OpenAI math](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68) | Jordan–Wigner and CAR infrastructure in the OInfinity work. The [separate lattice measure result](https://arxiv.org/abs/2610.09093) concerns four-dimensional Euclidean gauge theory. |
| [Anthropic formal-math](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b) | The six listed projects and the [black-hole study](https://www.anthropic.com/research/claude-black-hole-physics) gave no matching graded circuit result. |
| [Google DeepMind formal-papers](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Analysis/CStarAlgebra) | Fock and graded embedding modules are used with attribution. The [public catalog](https://google-deepmind.github.io/formal-papers/data/catalog/opensource.json) contained 24,807 entries in the examined response, SHA-256 `9f8288bb507473d32736367b105bdf1bc7916148b3a0947ced42a9aaeee74cec`. The [quantum algorithm work](https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification/) addresses a different optimization question. |
| [TNLean](https://github.com/LionSR/TNLean/blob/4be0153a42371d519310898e7af23385dd84d729/TNLean/QCA/SupportAlgebra/GNVWGroupHomomorphism.lean) | `SpinChain.gnvwIndexHom` takes positive rational values on ordinary spin chains. It supplies no graded Majorana layer for this paper. |
| [Hexagon catalog](https://hexagonmath.org/api/v1/works?limit=100) | 34 cursor pages, 3,335 distinct works in the consulted snapshot. SHA-256 of the sorted version-identifier list `46424de691802d1388ff957e2c00811b5a97eda5f4c2f15a7382bc6afc44c763`. The endpoints of the observed ordering were `2612.01341v1` and `2609.00001v1`. |
| [Palomar registry](https://data.palomar-registry.org/api/v1/results) | A separate comparison recorded 2,578 entries at revision 2521. The [finite-ring CAR entry](https://data.palomar-registry.org/entries/PALOMAR-2026-12-06-000014-v1.json) treats Gaussian-state support. This count is reported from that comparison. |

No match for the entire periodic equivalence was identified in this material. The catalog checks used titles, available abstracts and metadata, with follow-up on related entries. Catalogs change over time. They are neither an exhaustive full-text search nor a proof that a result is absent.

检索在所列固定版本、题名、摘要、可用元数据和相关全文内进行。已有的指标理论、畴壁机制、端点方法、杯积运算与形式化基础均保留归属。检索未发现覆盖全部条件的同题解答，不排除其他表述、新提交或尚未收录的工作。
