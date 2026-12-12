# 使用与归属 · Use and attribution

本目录是供审阅的匿名稿。两版论文、两份说明、补证与随附代码的交付不授予对外发布或再许可的权利。已有第三方许可继续有效。公开传播前应另行确认原稿、后续补证及非第三方代码的授权和署名。稿件没有复制私有题库的整篇条目或第三方论文的图版。

This is an anonymous review copy. No general publication or redistribution license for the original manuscript, subsequent proofs or original code is granted here. Existing third-party licenses remain in force. Permission and author attribution for public distribution of the original material would have to be settled separately. The papers give their own formulation, proofs and diagrams. The [source record](review/source.md) identifies the earlier mathematical drafts. The [bibliography](article/reference.tex) credits the published work.

## 证明源码 · Proof source

* [PaperLib](lean/PaperLib/README.md) includes two modified files from [Google DeepMind formal-papers](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Analysis/CStarAlgebra) under the [Apache License, Version 2.0](lean/PaperLib/LICENSE). Upstream revision `6fbdced1be1cb1154052f19f5ca64052e32dc819`. The [patch](lean/PaperLib/port.patch) and file headers mark the changes. [Locality.lean](lean/Onsiteability/Locality.lean) adapts the twisted centralizer argument from the same project's `CARAlgebra.lean`. The upstream package had no separate package-level NOTICE in this snapshot. Retain this attribution, the modification notices and the enclosed license with these materials.
* [Lean](https://github.com/leanprover/lean4) and [Mathlib](https://github.com/leanprover-community/mathlib4/tree/31ce06eaadf4a200c0e1407c5f10953cf606b8f8) are external dependencies. The [manifest](lean/lake-manifest.json) fixes the other packages. No toolchain, package cache, compiled object or full external library is bundled.
* [cycle.py](script/cycle.py) and [pump.py](script/pump.py) adapt the review calculations at `1144556cc2e74c206c33430174b352fbd9840013`. The introductory descriptions refer to this paper and the entry points guard against disabled assertions. The mathematical provenance and the role of the other finite checks are recorded in the [source](review/source.md) and [verification](review/verification.md) notes.

已保留两份 PaperLib 移植文件的原许可、修改标记、补丁与校验值。混合代数的交换子论证有同源改写。上游依赖由清单固定，不随稿分发本机缓存。两份循环及交换检验脚本沿用同一组研究材料中的原计算。

## 排印 · Typesetting

The PDFs embed font subsets. [Fandol](https://ctan.org/pkg/fandol) is distributed under GNU GPL version 3 with the font exception. [STIX Two](https://ctan.org/pkg/stix2-otf) and [Libertinus](https://ctan.org/pkg/libertinus-fonts) use the SIL Open Font License. Font programs and LaTeX packages are obtained from the reader's TeX installation. No separate font files or private style files are distributed. The figure is drawn from [geometry.tex](article/geometry.tex).

PDF 仅嵌入所用字形的子集。字库及宏包由 TeX 发行版提供。图形由稿件内的 TikZ 源码生成。
