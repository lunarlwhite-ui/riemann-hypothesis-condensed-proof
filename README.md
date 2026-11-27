# 黎曼猜想证明压缩版（322 页 → 293 页）

**[阅读 293 页英文全文（PDF）](manuscript/dirichlet-grh-293.pdf)** · **[下载 LaTeX 源码（ZIP）](https://github.com/lunarlwhite-ui/dirichlet-grh-293-review/releases/download/293p-v1/dirichlet-grh-293-tex.zip)** · [在线浏览源码](manuscript/) · [提交勘误](https://github.com/lunarlwhite-ui/dirichlet-grh-293-review/issues/new)

这份英文稿将 Kaiwen Jin 整理的 **322 页狄利克雷广义黎曼猜想证明**压缩到 **293 页**。两版使用相同的 11 pt 字号、Letter 纸张和 AMS 版式，全文减少 29 页，正文及附录 A–F 均保留。

证明讨论所有狄利克雷特征：在开临界带内，狄利克雷 $L$ 函数的零点实部均为 $1/2$。取模数 1 时，$L$ 函数就是黎曼 $\zeta$ 函数，由此得到经典黎曼猜想。底层证明由 Levent Alpöge 与 Claude 完成，Kaiwen Jin 将其整理成英文，本压缩版使用 OpenAI Codex 协助改写。[322 页原稿](https://github.com/yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis/tree/163ad1f1289299b14dad7f48aa292cd5f85c69ca) · [底层 Lean 证明](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207)

## 压缩了什么

| 从哪里读 | 可复核的问题 |
|---|---|
| [§3.2–3.3 协体积上下界相消](covolume-bound.md) | 向量族缺少若干维数时，怎样控制误差，并在素数幂余项估计中少损失一个对数因子？ |
| [§8.4 有限域旗标计数](flag-count.md) | 怎样用置换的带符号求和得到完整旗标数的倒数？附 [32 组精确算术复算](check_flag.py)。 |
| [附录 E.2 单位坐标的保留](primitive-coordinate.md) | 在完整素数幂模数上，增加指定点取零的条件后，何时仍能选到一个可逆坐标？ |

逐段对读时，可用[改动索引说明](index-guide.md)和[342 处变动的行号、文件哈希](review-index.tsv)定位原文与新文。底层紧凑版 Lean 证明已在本机全量重放，五个目标命题均匹配。293 页英文改写仍开放逐步审稿。欢迎用中文或英文提交节号、公式、推导或反例。[重放方法与固定输入](replay.md) · [校验器原始日志](con-ron.log) · [公众复核入口](https://github.com/lunarlwhite-ui/dirichlet-grh-293-review/issues)

**已知勘误 / Erratum（§11.11）**　[源码第 349 行](manuscript/sections/comparison-forms.tex#L349) 的 $\det(\delta_h^{-1}\delta_L)$ 把不同阶的矩阵写进了同一个乘积。此处应分别取行列式，再将两个标量相乘，即 $\det(\delta_h)^{-1}\det(\delta_L)$。该勘误针对文字稿的显示公式。[上游勘误与形式化核查](https://github.com/yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis/issues/4)

## English edition

The **293-page condensed proof of the Dirichlet generalized Riemann hypothesis** includes the classical Riemann hypothesis at modulus one. It reduces the 322-page exposition by 29 pages in the original layout. The release includes the PDF and all sources needed to rebuild it. For a correction, identify the section or equation, the inference at issue, and its effect on the conclusion. [PDF and source downloads](https://github.com/lunarlwhite-ui/dirichlet-grh-293-review/releases/tag/293p-v1) · [Build and attribution](manuscript/README.md)

**许可 / License**　293 页 PDF 及其 TeX 和 BibTeX 源码按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 发布，可在署名并标明改动后分享和改编。仓库根目录的独立审稿笔记和复算程序适用 [MIT 许可证](LICENSE)。[全文署名与许可](manuscript/README.md#license-and-attribution)
