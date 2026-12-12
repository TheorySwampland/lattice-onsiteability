# 形式化摘录 · Frozen Lean package

版本为 `41fae26816adca250bc027691e40137a44fafe8f`。源码、工具链、依赖清单、两个已注明修改的 PaperLib 文件和对应的独立审计记录见[源文件校验表](../evidence/source.sha256)。此处不含本机缓存。少数源码注释提及原稿文件，仅用于说明来源，不参与导入。请先读[正文与定理对照](../review/verification.md)。

The snapshot contains the formal source, [toolchain](lean-toolchain), [package definition](lakefile.toml), [pinned dependencies](lake-manifest.json), [PaperLib attribution and patch](PaperLib/README.md) and [archived audit transcripts](../evidence/lean/). Source comments referring to earlier drafts do not create build dependencies.

* [Definition.lean](Onsiteability/Definition.lean) states `Atlas96` for disk-level graded collar enlargement. The separate [Late.lean](Onsiteability/Late.lean) uses the inert convention on added fermion matrices.
* [AuditResult.lean](AuditResult.lean) and its [record](../evidence/lean/result.log) show `necessity : Necessity` and `atlas96_iff_sufficiency : Atlas96 ↔ Sufficiency`. The latter leaves `Sufficiency` to be proved.
* [Fixed data](AuditFixedScalar.lean), [full coverage](AuditFullScalar.lean), [cyclic quotient](AuditCyclic.lean), [degree](AuditDegree.lean), [spatial lifts](AuditSpatial.lean), [overlap](AuditIndex.lean), [tensor product](AuditTensor.lean) and [collar extension](AuditCollar.lean) have their own audits. The root import alone does not cover all of them.

## 独立复现 · Optional independent replay

The paper and all three finite checks are independent of Lean. To inspect this package without compiling, run the [file checker](../script/check.py) from the review root. It reads the archived dependency reports as text. The following separate commands are provided for an independent reader with elan, Git and network access, in a clean writable copy of this directory. They were **not run during manuscript preparation**.

复现用 Lean 4.37.0-rc1 与 Mathlib `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`，不更新清单。如下命令从本目录开始。它们会下载依赖、建立本地缓存并独立编译，交付时未执行。文件检查和 TeX 编译均不调用这些命令。

```sh
set -eu
export LEAN_NUM_THREADS=1
lake exe cache get
set -- +Onsiteability
for file in Onsiteability/*.lean
do
    module=$(basename "$file" .lean)
    set -- "$@" "+Onsiteability.$module"
done
lake build "$@"
for audit in Audit*.lean
do
    lake env lean "$audit"
done
```

The explicit [Lake module targets](https://lean-lang.org/doc/reference/latest/Build-Tools-and-Distribution/Lake/) include the separately audited files. Compare declarations, hypotheses and listed axiom sets with the transcripts. Timing, formatting and cache output can vary. Neither this procedure nor the text check constitutes an accepted Comparator challenge.

复现应逐项比较定理类型、前提与公理集。运行时长和缓存输出不属于定理内容。任何依赖下载失败也不构成对数学命题的否定。
