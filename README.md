# Public review of a 293-page Dirichlet GRH exposition

This repository invites mathematical review of specific steps used in a condensed exposition of the generalized Riemann hypothesis for Dirichlet characters. The case of modulus one gives the Riemann hypothesis for the zeta function. The underlying Lean proof is attributed to Levent Alpöge and Claude. Kaiwen Jin prepared the upstream English exposition. This independent review project used OpenAI Codex. [Pinned 322-page upstream manuscript](https://github.com/yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis/tree/163ad1f1289299b14dad7f48aa292cd5f85c69ca)

**Access to the 293-page edition.** The revised PDF and its LaTeX sources are held locally pending permission to distribute the adapted manuscript. Its PDF SHA-256 is **f23c93162130fbc8c0ad94be04de036234a5936304a93b0f4d57452c24251587**. The public notes below contain arguments a reader can evaluate directly. A full line-by-line review of the revised English text still requires that text.

## Where a reviewer can start

| Question | Material |
|---|---|
| When the covolume estimates concern a nearly spanning family, which sign of the common height can spoil cancellation? | [Direct calculation, example and substitution into the prime-power bound](covolume-bound.md) |
| Does the signed average of reciprocal determinants give the reciprocal complete-flag count, with the correct powers and factorial? | [Independent derivation](flag-count.md) and [exact-arithmetic script](check_flag.py) |
| Can the auxiliary-prime argument retain a unit coordinate after imposing specified zero values at the full prime-power modulus? | [Finite-module lemma and example at equality](primitive-coordinate.md) |
| Which formal statements were actually checked? | [Pinned inputs, commands and five target names](replay.md) and [raw Windows checker output](con-ron.log) |
| Where do the two manuscript versions differ? | [Index guide and PDF fingerprints](index-guide.md) and [file hashes and changed line intervals](review-index.tsv) |

Run the finite check with Python 3.8 or later:

~~~sh
python check_flag.py
~~~

**[Submit a mathematical review or counterexample](https://github.com/lunarlwhite-ui/dirichlet-grh-293-review/issues/new).** Identify the note or upstream section, quote the particular mathematical claim, and give your calculation. For a mismatch between two steps, name the object or hypothesis that changed. Please distinguish a hand calculation, a checker run you made, and a result you read in someone else's log. English and Chinese reports are welcome.

## 中文入口

可以从三个问题开始复核：缺失维数会怎样影响协体积主项的相消、有限域旗标计数是否归一化正确、完整模数上的单位坐标能否在指定点取零后保留。欢迎在 [Issues](https://github.com/lunarlwhite-ui/dirichlet-grh-293-review/issues) 用中文给出推导或反例。上游原稿可从页首固定链接阅读。293 页修订正文尚待转载授权，本仓库的公式笔记、逐段索引和形式验证日志已公开。

The [MIT license](LICENSE) applies to the original review materials in this repository. The upstream manuscript and Lean project retain their own terms.
