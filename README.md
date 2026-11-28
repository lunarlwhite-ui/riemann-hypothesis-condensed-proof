# 黎曼猜想证明压缩版（322 页 → 299 页）

**[阅读 299 页英文 PDF](manuscript/dirichlet-grh.pdf)** · **[下载可编译的 TeX](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/releases/download/proof-v4/dirichlet-grh-v4-tex.zip)** · [逐页核验](audit-v4/pages.md) · [逐项推导](audit-v4/statements.md) · [提交勘误](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/issues/new)

这份英文稿从 Kaiwen Jin 的 322 页稿压缩而来，保留原 11 pt AMS 版式、Letter 纸张及附录 A–F。它讨论狄利克雷广义黎曼猜想，包括模数 1 的经典黎曼猜想。基础形式证明由 Levent Alpöge 与 Claude 完成，本版使用 OpenAI Codex 协助整理。[原始英文稿](https://github.com/yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis/tree/163ad1f1289299b14dad7f48aa292cd5f85c69ca) · [固定 Lean 源码](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207)

## 本版补了什么

第 7 节补入了两个原先需要对照形式中间定理的推导。第一处用分级矩阵说明全部主元如何消去，以及余下的稳定子为什么正好是 Bessel 群。第二处在每个剩余坐标上比较两次常数项积分，核准 Haar 测度、相位、缺少的双曲平面和终端秩。原 294 页版的局部对偶与 Gram 下降修订保留。秩一提升的三个平坦块、数论字符的局部条件和实位的范数现有更精确的说明。[英文正文](manuscript/sections/seesaw.tex) · [第 7 节独立推导](audit-v4/section-7.md) · [交叉审查](audit-v4/section-7-second-read.md)

上一轮核读了 294 个物理页、43 个编号陈述。本次追查剩余的 119 页、16 个编号陈述，并给出从旧页码到本版的定位。每项列有使用的数学前提和实际推理。上述英文核验与原 Lean 导出的内核重放各有证据。[核验说明](audit-v4/README.md) · [全页定位](audit-v4/all-pages.md) · [Lean 重放说明与资源](replay.md) · [原始日志](con-ron.log)

## 如何对读

| 比较对象 | 记录 |
|---|---|
| 322 页原稿与本版的 386 段源码差异 | [逐段行号与校验和](review-index.tsv) · [可复算方法](index-guide.md) |
| 294 页候选稿与原核验 | [固定版本及台账](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/tree/0caf71b78ab77ad85871efa640b6a6a35c9a2c29/audit-v3) |
| 已公开的 293 页稿 | [历史发布及附件](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/releases/tag/293p-v2) |
| 第 8 节旗标计数与第 11 节行列式修订 | [旗标推导](flag-count.md) · [行列式修正](section11-correction.md) |

## English edition

This 299-page condensed exposition of Dirichlet GRH includes the classical Riemann hypothesis. The review identifies the hypotheses of each inference. The revision expands the two Section 7 arguments and records the second reads of the sensitive normalizations. [Manuscript](manuscript/) · [English mathematical evidence](audit-v4/) · [Release](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/releases/tag/proof-v4)

修订 PDF 和 TeX/BibTeX 源码按 CC BY 4.0 公开。独立审稿材料和复算代码适用仓库 MIT 许可。[署名和许可](manuscript/README.md#license-and-attribution) · [MIT](LICENSE)
