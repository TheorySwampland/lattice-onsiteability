# 原题与构造对照 · Problem and proof map

两种语言的定理号与公式号相同。下列行号指 2026-10-22 的 *Theoretical Physics Research Atlas* 第 96 题，核对版本为 `a722fedb`。本表重述所用条件，审阅无需访问原题库。完整定义见[中文正文](../output/pdf/paper-zh.pdf)与[英文正文](../output/pdf/paper-en.pdf)第 1 节。另见[版本与归属](source.md)和[形式化边界](verification.md)。

The line numbers refer to Problem 96 as fixed in the [source record](source.md). The complete mathematical conventions are in Section 1 of both papers. The numbering is shared. This map describes the proposed mathematical argument. The [formal record](verification.md) distinguishes proved declarations from definitions and paper arguments.

## 原题逐项对应 · Clause by clause

| 原题行号 | 要求与取舍 | 正文中的实现 |
| --- | --- | --- |
| 5–16 | 有限群，中心二阶元，商群与规范化截面。 | §1.1，$G=G_b$。§5.2 以 $P_D^{\lambda(g)}$ 改换提升，验证换截面不影响消失。 |
| 18–24 | 每一群元有一条固定周期偶门规则。所有充分大的 $q$ 的倍数，两个方向 CAR 无扭转，群律含标量。 | 式 (1.1)。地址取模保留门内顺序。引理 2.3 仅对两边均为真表示的共轭恢复标量。定理 3.6 用相邻整数的平方消常值余项。 |
| 26–28 | 全部分次代数，盘内深处与平面相同，外部恒等，任意大盘及长弧上一致有界。 | §1.1、定义 1.2、§6.1。使用圆盘、双向严格传播界、弧及补弧均长。按盘选一次数据，再对每条弧选择端点。未要求各盘平移协变。 |
| 34–40 | 物理辅助空间有界，$v_x(p)$ 为完整宇称，有偶不变乘积向量。 | 定义 1.1 与式 (1.3)。分次正则表示及独立的玻色标签适用于非分裂群。检验矩阵与实际输入分别记账。 |
| 42–52 | 一个固定后续周期，分块与电路统一有界，全群共用共轭，目标为偶真表示。 | 式 (1.2)、(10.3)。每个允许体积可在一个块吸收特征标。未叠加逆指标对称作用、手征层或拓扑序态。 |
| 56–63 | $P_D$ 的位置及有效代数，缺陷由实际提升相乘得到。 | 式 (5.1)–(5.3)。不同有效盘用伴随寄存器补齐，缺陷只张量恒等。§12 单列漏计新增模式的另一种操作。 |
| 65 | 每个缺陷的完整指标为一，同一边界电路代表供后续使用。 | 引理 4.1、4.2，式 (4.4)，定理 4.3。$n_2$ 是模有理数的陪集。余下的有理类受式 (11.2) 的进位影响。 |
| 66 | 由这些代表截弧，按原论文式 (45) 消去端点次数。 | 式 (5.4)、(5.13)，引理 8.1。实际截断得 $n_3=\kappa_3$。一次更换区间使次数改变 $\delta\chi$。 |
| 67 | 原论文式 (60) 必须分解同一个区间算符，式 (57) 的标量须为上边界。 | 式 (5.5)–(5.10) 与引理 5.1。依据原论文式 (49) 固定共轭顺序。完整分次下分割点无关。端点三上链取互逆相位。 |
| 69–78 | 早期选择必须保留，不能借逆指标层或连续理论商关系消去障碍。 | 定理 5.3、引理 10.1。两套结合子都偶时 $\delta\chi=0$，第四层变化为 (5.14)。由定理 9.2 在真表示上以共轭电路实现。 |
| 82–90 | 分开讨论充分性和必要性。 | 盘级约定见定理 1.3、2.2 与 §10.3。保守读法见定理 11.1、11.2、11.4。漏计分次的变式见 §12。 |
| 94–106 | 限于周期精确候选，母猜想的范围、开放状态与物理意义须分别判断。 | §1.3 及两份重要性说明。零模式边界例没有否定每点含一复模式的母问题。 |

| Lines | Requirement and interpretation | Location in the argument |
| --- | --- | --- |
| 5–16 | Finite central parity extension and normalized section. | §1.1. In §5.2 multiplication by $P_D^{\lambda(g)}$ changes the section without changing the test. |
| 18–24 | Fixed even periodic gate rules. No twists or projective ambiguity on any sufficiently large multiple of $q$. | (1.1) preserves the order of CAR generators. Lemma 2.3 recovers a character only between honest actions. Theorem 3.6 uses consecutive squares. |
| 26–28 | Full graded algebra, uniform restriction bounds and all large disks and intervals. | §1.1, Definition 1.2 and §6.1. Round disks with strict spread in both directions. One choice per disk precedes all arcs with long complements. No covariance of disk witnesses is used. |
| 34–40 | Bounded honest ancillary action with full parity and an even invariant product vector. | Definition 1.1 and (1.3). Graded regular factors work also for nonsplit groups. Test registers and physical inputs have separate roles. |
| 42–52 | One further period, uniform bounds, exact conjugacy for all group elements by one circuit per volume. | (1.2), (10.3). One block may absorb a volume character. No inverse-index symmetry, chiral layer or topologically ordered state is supplied. |
| 56–63 | The disk product determines the operator and its parity mask. | (5.1)–(5.3). Companions put different cutoffs on a common fully graded algebra while preserving the defects. §12 isolates the alternative mask. |
| 65 | Index one for each defect, with actual circuit representatives. | Lemmas 4.1–4.2, (4.4), Theorem 4.3. The Majorana coset and the rational part are related by the carry in (11.2). |
| 66 | Cut those representatives and trivialize the degree in the source's (45). | (5.4), (5.13), Lemma 8.1. The literal cut gives $n_3=\kappa_3$. Changing an interval adds $\delta\chi$. |
| 67 | The source's (60) splits the very same interval operator, then (57) must be a coboundary. | (5.5)–(5.10), Lemma 5.1. The full identity (49) fixes the order. Moving the split is harmless with full grading. The endpoint rephasings are reciprocal. |
| 69–78 | Retain earlier choices. No inverse-index layer or continuum identification. | Theorem 5.3 and Lemma 10.1. Two even systems give $\delta\chi=0$ and (5.14). Theorem 9.2 realizes the change by conjugating an honest representation. |
| 82–90 | Examine both implications. | Theorems 1.3, 2.2 and §10.3 for disk-level stabilization. Theorems 11.1, 11.2 and 11.4 for the conservative reading. §12 for an incomplete parity mask. |
| 94–106 | Keep the periodic candidate separate from the parent conjecture. | §1.3 and both statements of significance. The zero-mode example leaves the parent formulation with a complex mode at each site untouched. |

## 判据分界 · Scope of the test

Here $S$ always allows the original honest physical stabilizations. Let $J_0$ mean that the raw straight-cut table admits $r_g r_h j(g,h)=r_{gh}$ in $F_0$. In §11 the coefficient group is $F_0=F=\mathbb Q_{>0}\cup\sqrt{2}\,\mathbb Q_{>0}$ if a period cell contains a complex mode, and $\mathbb Q_{>0}$ otherwise. Equation (11.4) forces all prime factors back into the physical cell dimension, so the same test works in the subgroup generated by the available primes and, when present, $\sqrt{2}$.

$S$ 始终允许原题的物理辅助真表示。$J_0$ 表示上式在原有输运值群中有解。式 (11.4) 将解的素因子限制在原元胞维数内。纯玻色时，在 $S$ 成立的前提下，唯一解模有理因子给出一个二元特征标，它为零恰好可以晚加费米矩阵。

| 检验 · Test | 原文取舍 · Convention | 纸面关系 · Mathematical claim |
| --- | --- | --- |
| $\mathsf Z_{\rm col}$ | 选盘已可扩充，盘提升为双向传播有界的偶酉。Graded collar pads at disk level, two-sided disk QCA. | $\mathsf Z_{\rm col}\iff S$ under the proposed proof. Necessity has a separate Lean theorem for the explicit formal predicate. |
| $\mathsf Z_{\rm late}$ | 优先采用。缺陷先定，再加真表示，全部模式纳入分次。Defects first, then honest onsite sections and full grading. | $\mathsf Z_{\rm late}\iff S\land J_0$. Theorem 11.2 separates necessity when zero modes are allowed. |
| $\mathsf Z_{\rm col}^{\rm circ}$ | 边带可先补，盘提升限于有效盘上的有界深度偶电路。Disk circuits on the active factors only. | Equivalent to $\mathsf Z_{\rm late}$ by Theorem 11.4, including purely bosonic inputs. |
| $\mathsf Z_{\rm bare}^{\rm circ}$ | 检验全程仅用原格点。Original sites throughout the test. | Equivalent to $S$ with positive mode density. On a bosonic input equivalent to $S_{\rm bos}$ with only bosonic ancillary inputs. |
| $\mathsf Z_{\rm sp}$ | 后加费米模式不受盘宇称分次，盘截面固定它们。Inert added modes outside the parity mask. | Theorems 12.1–12.3. Neither implication holds in general. The false positive persists with one physical mode per site. With positive mode density, $S$ implies even the bare test. |

The first four rows use the same effective grading from the moment a factor is present. The last row is a diagnostic variant. For a bosonic input it tests $S_{\rm split}\land J_0$ with the group changed to the split extension. The paper makes no claim that the original wording explicitly authorizes the last row.

前四行都在加入矩阵时把它计入完整分次。原题第 65 行明文把普通稳定化用于边界电路代表，未明定可用于盘提升的最早时点。故优先读作第二行，同时保留第一行作为显式扩充命题。最后一行是诊断变式。纯玻色时它检测换为分裂扩张的 $S_{\rm split}\land J_0$。

## 证明依赖 · Dependencies for review

* **独立必要性 · Necessity.** Lemma 2.1 and Theorem 2.2 use one compatible torus per disk. Only the interior ancillary action is removed. The remaining honest disk representation is a QCA. The proof does not claim an even circuit on the reduced disk. 每盘选一环面，只剥去内部辅助作用。余下边带必须保留。
* **独立标量定理 · Prescribed scalar data.** Theorem 3.7 permits sparse sectors with local even readout. The fixed density, free coordinate and the simultaneous lifts (3.7) are hypotheses. Theorem 3.6 instead extracts a density from a scalar action on all product sectors. Theorem 3.8 requires every configuration to occur, then derives the lifts for a supplied density. A cyclic quotient removes the final strong-zero hypothesis. None of these results requires sewing. 3.7 的提升是前提，3.6 的密度提取要求全部乘积扇区。3.8 对给定密度要求全构型覆盖，循环商群时强类自动消失。
* **标量判据 · Scalar criterion.** Theorem 10.2 uses Lemma 8.2 and Theorem 5.3 for necessity. Sufficiency uses Theorems 9.2 and 3.6 directly. Equation (8.23) gives $+\kappa_4$ at the initial endpoint in the input-label convention. Reversing the endpoint reverses the sign. The image of $T_\omega$ has exponent two. 强类一般只须在像中，§10.4 的循环排除了把条件改成零。
* **一般充分性 · General sufficiency.** Lemmas 6.1–6.2 transfer only the raw index table. Theorem 4.3 fixes the edge bounds before the face size is chosen. Lemma 7.1 and Theorem 7.2 use controlled gates with bounded physical propagation at fixed labels. Lemma 10.1 transports the original witness. Lemma 8.1, Theorem 5.3 and Lemma 3.5 remove degrees. Theorem 10.2 finishes §10.3. 这里沿用原圆盘见证，正方形只负责构造基变换。一般方向仍为待审论证。
* **直接判定 · Finite criterion.** Theorem 10.3 starts with the gates, with admissibility promised. Passing its tests gives a conjugator without endpoint comparison. Proving that failure excludes all choices uses comparison. Exact algebraic entries permit finite matrix operations and Smith normal form. 不检验输入承诺本身，也没有浮点容差或效率主张。
* **分离 · Separation.** Theorem 11.2 uses the vertex reduction for the order-two wall followed by pullback to $C_4$. Its last two steps use the binary carry and $H^4(C_4,\mathbb T)=0$, independently of the general fourth-class comparison. Theorems 12.1 and 12.2 use the scalar criterion and integral cycles. 物理输入的群不同，§11 的 $C_4\times\langle p\rangle$ 是分裂扩张，§12.1 的 $C_4\times C_2$ 取 $p=(2,0)$。
