# 费米格点对称作用可稳定现场化的相容障碍

**Compatible obstructions to stable onsiteability on fermionic lattices**

*Theoretical Physics Research Atlas*, Problem 96 · Anonymous review copy · 2026-12-12 UTC

| 阅读 · Read | 中文 | English |
| --- | --- | --- |
| 论文 · Paper | [全文及参考文献](output/pdf/paper-zh.pdf) · [TeX](article/paper-zh.tex) | [Full text and bibliography](output/pdf/paper-en.pdf) · [TeX](article/paper-en.tex) |
| 重要性 · Significance | [重要性说明](output/pdf/significance-zh.pdf) · [TeX](article/significance-zh.tex) | [Statement of significance](output/pdf/significance-en.pdf) · [TeX](article/significance-en.tex) |

## 审阅入口

**一般充分性仍待审阅。** 原题明确允许在选边界电路代表时加入通常的矩阵因子。本文优先讨论先计算盘缺陷、后以真表示补齐完整分次的读法。若允许原系统没有费米模式，必要性可失败。定理 11.2 的正方格畴壁例给出独立于一般四次类比较的证明。定理 11.1 将能否推迟稳定化归结为一张原始指标表。

从选盘时起就允许在有界边带加入分次矩阵，盘酉只须双向传播有界时，定理 2.2 给出必要性，§10.3 给出拟议的充分性证明。每个周期元胞已有一个复费米模式时，定理 11.4 还可在检验中撤去全部新增因子。若后加费米模式被盘共轭固定，且盘宇称也没有覆盖它们，§12 说明两个方向均可失效。物理辅助输入的稳定化条件始终不变，除非另行标明比较用的群或辅助类别。

可先独立审阅定理 3.7、3.8 的给定标量模型，再看定理 10.2 中强类的像条件。完整构造的关键是先有统一的有限边电路界，再选面尺度，最后在同一盘、同一弧上比较端点。定理 10.3 从满足题设的精确代数数门给出有限检验。

## Reading guide

**General sufficiency is submitted for mathematical review.** Under the conservative reading, physical disk defects are fixed before adding fermion matrices with honest section actions and full parity. Theorem 11.2 separates necessity on a purely bosonic input. Theorem 11.1 gives the exact additional transport condition. If graded collar enlargement is allowed at disk level and disk lifts need only bounded two-sided propagation, Theorem 2.2 proves necessity and §10.3 develops the proposed converse. With a physical complex mode per cell, Theorem 11.4 removes all auxiliary test matrices. Section 12 treats the distinct operation that leaves new modes inert and outside disk parity.

Theorems 3.7 and 3.8 are independent results on prescribed scalar data. Theorem 10.2 identifies the image condition for a scalar action. Theorem 10.3 gives a finite test on promised inputs with algebraic gates. The paper does not presume a prior bound on the widths of unknown witnessing disks.

* [审阅交接与恢复 · Review checkpoint](review/checkpoint.md)
* [原题、假设与证明依赖 · Clause and proof map](review/mapping.md)
* [已证明的声明与未形式化的论证 · Formal evidence and limits](review/verification.md)
* [固定版本、相关工作与勘误 · Source, prior work and correction](review/source.md)
* [使用与归属 · Use and attribution](NOTICE.md)

## 匿名重现 · Independent reproduction

Use this directory as a unit. All paths below are relative to this directory. No repository history, account or private source is required. The review PDFs are ready to read. For the file check use Python 3.10 or later with the standard library and Poppler's `pdfinfo`, `pdffonts` and `pdftotext` on the search path. The following command tests the frozen copy before any rebuild.

```sh
python3 -B script/check.py --manifest
```

先对原件运行校验，再在副本中编译。TeX 需 XeLaTeX、latexmk 及带中文支持的完整 TeX Live。采用发行版的 Fandol、STIX Two、Libertinus、TikZ、ctex 与 amsthm，若已安装可选的定理包则自动使用。无需另取图像或文献库。独立环境中执行如下两行，使用共享编译锁的环境须在运行前把 `TEX_LOCK` 设为该锁文件。脚本逐份申请锁，不在脚本外再加锁。

```sh
sh script/build
python3 -B script/check.py --logs
```

Build in a writable copy with XeLaTeX, latexmk and a full TeX Live including Chinese support. Each invocation processes the four documents serially. A single stem such as `paper-zh` selects one document. The script honors an externally supplied `TEX_LOCK` on systems using BSD lockf and otherwise supports a standalone build. The theorem layout falls back to amsthm on a standard installation. Differences in engine, package versions or PDF timestamps can change the PDF bytes and pagination. Use `--manifest` on the untouched copy and `--logs` after rebuilding. The latter compares numbering between languages and the local logs with the delivered PDFs in that copy.

[构建记录 · Build record](evidence/build.txt) · [文件校验值 · File digest](SHA256) · [固定 Lean 源码与独立复现说明 · Optional Lean replay](lean/README.md)

文件检查复算三个有限例，比较双语公式和引用，核对 PDF 元数据、嵌入字体与中文提取，并只读解析既有形式化记录。它不启动 Lean。整题未获 Comparator 接受。独立回放现有定理也不能代替对纸面证明的审阅。

The checks reproduce three finite calculations, compare both languages, inspect PDF text and metadata and read the archived formal transcripts. No Lean command runs as part of the document build or file check. The full equivalence has no Comparator acceptance record.
