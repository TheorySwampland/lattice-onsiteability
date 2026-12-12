# 审阅交接 · Review checkpoint

2026-12-12 UTC · Problem 96 · Anonymous review copy

## 恢复入口 · Resume here

从[总入口](../README.md)打开四份 PDF。先在原件运行 `python3 -B script/check.py --manifest`。如需重排，在一份干净副本内按总入口编译。核稿所需的旧稿差异和来源已写入[版本记录](source.md)。不需要另取私有题库、原稿、讨论记录或任何本机缓存。

The complete review copy is defined by the root [checksum list](../SHA256), with paths relative to the directory containing [README.md](../README.md). Run the manifest check before rebuilding. [Build evidence](../evidence/build.txt) describes the two typesetting branches. The [archived Lean material](../lean/README.md) can be inspected separately. Its last included fixed-cut padding theorem is `compatible_padding` at `41fae26816adca250bc027691e40137a44fafe8f`.

## 审阅重点 · Questions for mathematical review

1. **题意。** 第 65 行是否允许在选择盘提升前就用费米矩阵，以及是否排除零模式，决定原题双向结论。先对照[各检验](mapping.md)和定理 11.1、11.2、11.4。The main interpretive issue is the earliest allowed use of a fermionic collar. The paper also treats the independent requirement of a circuit on the reduced disk.
2. **尺度次序。** 先查定理 4.3 的窗口界，再查引理 6.1 对原始指标的转移及第 7 节固定标签后的物理传播。无需给任意圆盘见证选择一套可平移的电路。Check that the edge margin is fixed before the tile size and that the final controlled coloring uses only a fixed period.
3. **同一分次。** 式 (5.1) 及 (5.11) 必须在共同有效代数上使用。式 (5.5) 的左半区间是同一算符的一个因子。审阅时保留两个端点，核对式 (5.14) 中两项符号。The section multiplier acts on every active odd generator. The split-point ambiguity in §12.1 explains the importance of this assumption.
4. **相位。** 式 (8.23) 的输入标签约定与 (9.3) 的实际受控门相配。§10.4 的循环检出非零强类。式 (12.3) 的两条整数循环把一类旁观误判排除在允许的像之外。Verify both the ordered operator calculation and the independent realization of the scalar shift. The finite examples only check selected identities.

## 结论范围 · Status

正文的总论证供数学审阅。第 2 节的盘级必要性、第 3 节的给定密度模型和已有单项形式化结论可分开审读。现有固定版本未给出一般充分性的 Lean 证明。整题没有 Comparator 接受记录。未对外发布。

The formal evidence is itemized in the [claim ledger](verification.md). In particular the names of the late predicates in the paper and the formal package differ. Do not infer acceptance or an entire proof from a compilation record. The [notice](../NOTICE.md) applies to this review copy.
