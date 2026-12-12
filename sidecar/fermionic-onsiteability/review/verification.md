# 结论、假设与核验 · Claims and evidence

**整题仍待审。** 本记录读取已提交的 Lean 源码、导入关系和已有审计输出。整理稿件时没有启动 Lean，也没有重新核验。`Atlas96` 是命题定义。`necessity` 是盘级约定下的必要性定理。`atlas96_iff_sufficiency` 只说明余下任务等价于充分性。一般充分性、几何实现、全部反例及原题等价没有 Comparator 接受记录。

**Review status.** The frozen formal package is at `41fae26816adca250bc027691e40137a44fafe8f`. Its [source manifest](../evidence/source.sha256) records the included files byte for byte. The review used source and existing transcripts only. No fresh Lean build, kernel replay or Comparator run was performed for this paper. At Comparator revision `7ef5dba19eafb45ca622c236980032d7e76ab6a7`, the status for Problem 96 was `Blocked`. No accepted comparison of this candidate with the target is asserted. The references to an earlier statement snapshot in source comments are historical.

## 语义对应 · Predicate correspondence

The paper writes $G_f,G$ where the formal package uses `G,B`. Its `Admissible` constrains a periodic rule and the actual circuits on the compatible tail. Equality of conjugation is tested on odd operators as well. In `Reference` a nonzero minimal projector fixed by left multiplication selects an even fixed vector. A projectively invariant line would be weaker. `StablyOnsite` is a literal unitary identity with one conjugator at each volume. The analytic plane action is obtained from the periodic data. `Vanishing` reads the action through the local plane predicate.

`Cut.P` 计入有效边带内的检验因子。`Restriction.Agrees` 用 `DiskQCA` 的双向传播界，未要求剥离内部辅助空间后仍有盘内电路。`Cut.IndexOne` 对每个切口检验两个重叠平方相等。`BoundaryValid` 同时要求真实电路逐项等于缺陷。`IntervalChoice.Factors` 将实际截断、两端调整与两段电路绑定。`EvenAssociators`、`EndpointSupport` 和 `Coboundary` 沿用这些选择。纸面与形式化的对应是数学解释，尚无等价翻译获 Comparator 接受。

The geometric constants in the formal model are specific sufficient buffers. The paper absorbs fixed enlargements in its uniform bound. In the finite overlap test the product matrix units have signs determined by the CAR ordering. Those signs disappear on squaring absolute values. The common trace scaling cancels in the equality. With inverse conjugation the ratio in (4.4) is reciprocated, leaving the test for one unchanged. Trace normalization and invariance under independent padding have dedicated formal records. The support-algebra calculation relating the ratio to the two transport layers is a paper argument.

## 记录分级 · What each transcript establishes

A definition can compile and have a dependency report without supplying a proof of the proposition it defines. Each row below is restricted to the named declarations and their displayed hypotheses. The mathematical bridge to the paper is for human review.

| 正文位置 · Paper | 现有记录 · Record | 证明边界 · Scope |
| --- | --- | --- |
| §1 | [Definition](../lean/Onsiteability/Definition.lean), [Restriction](../lean/Onsiteability/Restriction.lean), [statement transcript](../evidence/lean/statement.log) | `Atlas96`, `Sufficiency`, `Necessity` and `Vanishing` are propositions. `split_target` is a logical decomposition. 通过编译的定义不提供其证明。 |
| §§1–2 | [plane](../evidence/lean/plane.log), [foundation](../evidence/lean/foundation.log) | `Admissible.patch`, `Admissible.unique_action` and local cutoff results concern a fixed periodic rule. The CAR relations, `nonabelian_identity` and `nu_rephase_trivial_iff` cover specified algebraic steps in §5. 未涵盖全部端点搬运和五边形比较。 |
| Lemma 2.1, Theorem 2.2 | [necessity](../evidence/lean/necessity.log), [honest disks](../evidence/lean/exact-disk.log), [source](../lean/Onsiteability/Necessity.lean) | `Admissible.choose_volume`, `Blocking.dressed_rep`, `cancel_onsite`, `OnsiteAt.exact_disk` and `vanishing_of_exact_disks` combine in `necessity : Necessity`. This proves $S\Rightarrow\mathsf Z_{\rm col}$ for the formal candidate. 不得改读为晚扩充、原生盘电路或整题等价。 |
| Lemma 2.3 | [scalar](../evidence/lean/scalar.log) | `supported_iff`, `character_of_phase`, `OnsiteAdAt.to_exact`, `scalar_lift`. Lift a common adjoint conjugacy between honest actions. 不构造尚未给出的共轭。 |
| §1.2, §§5–7 | [regular](../evidence/lean/regular.log) | `has_regular_padding`, `defect_pad_disjoint`, `defect_change`, `interval_pad` and covariance identities. The arguments include honest graded padding. 从两套任意盘数据到整个端点比较仍须纸面证明。 |
| §5.1, Lemma 10.1 | [collar](../evidence/lean/collar.log), [source](../lean/Onsiteability/CompatiblePadding.lean) | `compatible_padding` preserves a specified disk restriction, its exact boundary circuits and **all** its valid interval choices under an honest disjoint onsite enlargement satisfying `Collar`. It keeps the cutoff fixed and uses a literal inclusion of registers. 只处理给定的合规分离扩充，未证明任意两套不同几何、寄存器重编码或电路共轭间的搬运。 |
| Lemma 3.2, Theorem 3.3, Lemma 3.4 | [spatial](../evidence/lean/spatial.log), [descent](../evidence/lean/descent.log) | `spatial_exact`, `sum_zero_iff`, `Laws.lifts`, `Lifts.strongTrivial_iff`, `local_descent` and `periodic_primitive`. Recorded spatial exactness, lift comparison and finite blocked sums. Do not infer that every abstract cohomology isomorphism or physical application in §3 was formalized. |
| Lemma 3.5 | [degree](../evidence/lean/degree.log) | `Density.Degree.Laws.lifts` and `Density.Degree.primitive` give the local algebraic descent under the degree laws and strong vanishing. 未给出顶点几何分离、实际对门、圆盘端点识别。 |
| Theorem 3.7 | [fixed scalar](../evidence/lean/fixed-scalar.log), [source](../lean/Onsiteability/FixedScalar.lean) | `fixed_scalar_sufficient` proves `StablyOnsite` from `Admissible`, `FixedScalar`, an equivariant free coordinate, `Density.Lifts` and `Density.StrongZero` for the same lift. The readout, bounded schedule and scalar correction are part of the proof. 允许仅实现部分标签，仍须给出固定密度和相容提升。 |
| Theorem 3.8 | [phase law](../evidence/lean/phase-law.log), [source](../lean/Onsiteability/FullScalar.lean) | `FullScalar.extract` derives lifts and a strong cocycle from a **supplied density** with full configuration coverage and honest laws. `full_scalar_sufficient` uses a free coordinate and a trivialization condition on the recentered lifts. The lift comparison makes this independent of the choice. 从任意受控作用的矩阵单位提取共同密度不是该定理的结论。 |
| Theorem 3.8, cyclic case | [cyclic](../evidence/lean/cyclic.log), [source](../lean/Onsiteability/CyclicScalar.lean) | `Density.Cyclic.primitive₄` and `cyclic_scalar_onsite` remove the separate strong-zero hypothesis for a finite cyclic quotient. A fixed density, `FullScalar`, a base label and an equivariant free coordinate remain required. 未从一般作用或畴壁物理门构造 `FullScalar`。 |
| §4, (4.4) | [overlap](../evidence/lean/index.log), [tensor](../evidence/lean/tensor.log) | `localBasis`, `patchTrace_mul_comm`, `normalizedOverlap_eq`, `overlapIndex_pos` and `indexOneAt_iff` concern the actual operator basis and normalized trace test. `overlapIndex_tensor` and `indexOneAt_padding` handle disjoint tensor factors and identity extensions. 已有分离系统的张量乘法性，未包含作用在同一链上的任意两个 QCA 的复合乘法性。 |
| §§5, 9, 11–12 | [convention](../evidence/lean/convention.log), [Late](../lean/Onsiteability/Late.lean) | `Wall.rational_impossible` and `Wall.radical_corrects` concern the numerical transport equation. `pair_shared`, `pair_path` and `canonical_delta_pair` concern individual Majorana signs, the last for identity disk action. They do not give the full wall, texture or cycle proof. |
| §10.3 | [root result](../evidence/lean/result.log), [root import](../lean/Onsiteability.lean) | `atlas96_iff_sufficiency : Atlas96 ↔ Sufficiency` follows using `necessity`. This is not a term of `Sufficiency`. Dedicated audits also cover modules beyond that root import. |

**名称易混处。** `Late.Vanishing` 的新增费米因子不进入盘截面的共轭与乘子。其操作对应本文 $\mathsf Z_{\rm sp}$。它不能用作 $\mathsf Z_{\rm late}$ 的证明。`Late.Claim` 是另一命题定义。`Late.extra_mode_changes_defect` 说明单改宇称遮罩可能改变乘法缺陷。

**Terminology.** `Late.Vanishing` computes the physical defect first and leaves the disk action inert on later fermion factors. Its interval convention matches the paper's spectator variant. In the late fully graded test the new factors carry actual sections of honest representations, with their own parity multipliers.

## 符号核对 · Sign dictionary

The paper writes group cochains on input configurations and deletes the chronological first vertex with positive sign. The [formal differential](../lean/Onsiteability/Cochain.lean) agrees in degrees zero, one and three. Its `d₂` is the negative of the paper's degree-two differential. The paper uses $\partial_2 b=(-\nabla_2 b,\nabla_1 b)$. For the [scalar lift](../lean/Onsiteability/ScalarDescent.lean) compare paper (3.7) as follows.

| Paper | Lean |
| --- | --- |
| $d$ | `d` |
| $a=(a_1,a_2)$ | `a` and `b` |
| $b$ | the negative of `c` |
| $c=(c_1,c_2)$ | negatives of the constants `r` and `s` |
| $v$ with $\delta b=\delta v$ | the negative of `t` in `StrongZero` |

符号差在二元系数下消失。对圆群系数，它把四次代表变为相反数，消失性不变。正文式 (8.2) 先在输出标签上读回输入，式 (8.23) 按起点取正。换终点也会反号。式 (5.14) 的像被二消去，两次相反数不会改变所检验的像条件。

## 仍需数学审阅 · Beyond the formal record

The full finite-edge index law and circuit normal form, disk comparison with canonical half intervals, round-to-square transfer, gate sewing, geometric identification of both endpoint classes, the full controlled Majorana circuit, the finite decision criterion, the timing equivalences and the two directions of separation remain mathematical arguments in the paper. A proof of an algebraic ingredient is not a proof of its geometric realization.

* [example.py](../script/example.py) checks the small integral pairing, the cup squares of all 512 normalized binary two-cochains there, all local triangle, edge and corner identities for (9.3) in that example, the cyclic carry, the square-wall routing on all 512 configurations of a three-by-three torus and Clifford generator and gradient identities on three finite tori.
* [cycle.py](../script/cycle.py) computes the normalized integral boundaries of $Z,Q$ in §12.2 and the two formal cup-product evaluations. The resulting integer chains have 165 and 48 nonzero entries.
* [pump.py](../script/pump.py) checks the signed bulk identity and unit net flux on 16 finite disks for Lemma 11.3.

这些有限计算能检出符号、顺序与循环边界错误。它们不证明对任意盘半径或任意群成立的结论。文件校验、已有日志中的公理清单、Lean 定理以及 Comparator 接受是不同层次的证据。
