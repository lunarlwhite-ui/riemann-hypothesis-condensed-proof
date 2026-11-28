# 黎曼猜想证明压缩版 · Condensed Riemann Hypothesis Proof

**当前公开版为 299 页英文全文，版本 `proof-v4`，发布于 2026 年 11 月 28 日。** 本项目从 322 页英文稿压缩而来，保留原来的 11 pt 字号、Letter 纸型、AMS 版式和附录 A–F。全文讨论狄利克雷广义黎曼猜想。取模数 1，结论就给出经典黎曼猜想。

**[在线阅读 PDF](manuscript/dirichlet-grh.pdf)** · **[直接下载 PDF](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/releases/download/proof-v4/dirichlet-grh-v4.pdf)** · **[下载可编译 LaTeX](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/releases/download/proof-v4/dirichlet-grh-v4-tex.zip)** · **[下载审稿记录](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/releases/download/proof-v4/dirichlet-grh-v4-audit.zip)**

## 为什么从 293 页改到 299 页

| 版本 | 页数 | 这一版解决的问题 |
|---|---:|---|
| [Kaiwen Jin 的上游英文稿](https://github.com/yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis/tree/163ad1f1289299b14dad7f48aa292cd5f85c69ca) | 322 | 本项目逐段对读和压缩的基准 |
| [已公开的压缩版 v2](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/releases/tag/293p-v2) | 293 | 压缩重复论述，修正 §11.11 不同阶矩阵的行列式写法 |
| [审稿候选版 v3](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/tree/0caf71b78ab77ad85871efa640b6a6a35c9a2c29/audit-v3) | 294 | 补写原第 70 页的局部对偶，以及原第 155 页下降向量返回原子空间的证明 |
| [当前发布版 v4](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/releases/tag/proof-v4) | **299** | 把第 7 节两处关键推导写进正文，复证上轮依靠形式中间结果核对的 119 页和 16 条编号陈述 |

新增篇幅主要用于补全证明。与原稿相比，本版仍少 23 页。30 个 TeX/BibTeX 输入文件中，29 个有改动。386 段源码差异均可用索引双向还原。[原稿与本版逐段对照](index-guide.md) · [行号和文件哈希](review-index.tsv)

## 第 7 节从哪里读

- **§7.3 从第 28 页开始。** 正级列的 Gram 等式本身不足以给出单射。正文补出单射证明，逐个消去边界主元，并确定真正保留这些主元的 Bessel 群。[英文源码](manuscript/sections/seesaw.tex) · [独立推导](audit-v4/section-7.md)
- **§7.5 从第 33 页开始。** 两次常数项积分需要在所有剩余坐标上给出同一个向量。正文核对缺少的双曲平面、Haar 测度和相位，最后在第 38 页得到式 (26)。[交叉审查和边界情形](audit-v4/section-7-second-read.md)

## 核验覆盖了什么

英文稿的审阅由两轮组成。第三版为全部 294 个物理页和 43 条编号陈述建立记录；第四版对其中的 119 页和 16 条编号陈述逐步重推，注明每一步使用的数学前提。读者可以从新版页码回到先前段落，也可以按命题编号找到推导。英文审稿记录公开接受外部复核。[全部 299 页导航](audit-v4/all-pages.md) · [119 页补充复证](audit-v4/pages.md) · [16 条编号陈述](audit-v4/statements.md) · [核验范围与依赖](audit-v4/README.md)

底层 Lean 证明由 Levent Alpöge 与 Claude 完成，本项目使用的精简形式源码固定在 `72fead10`。本机完整重放核对了五个形式目标。英文改写另由上述数学记录核验。Kaiwen Jin 整理了上游英文稿，本项目使用 OpenAI Codex 协助压缩、修订和复算。[固定 Lean 源码](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207) · [本机重放方法和原始日志](replay.md) · [MIT 独立检查记录](https://math.mit.edu/~drew/shortgrh/)

## 复编、勘误与许可

从发布的 TeX 压缩包可重新编译出字节相同的 PDF。公开 PDF 的 SHA-256 为 `6edaac658077ffe4a8a3be8377dbdf935d7922d6e9427f59b9fa02b882d73870`。报告勘误时请注明版本、页码或公式编号、所用前提和受影响的下一步。[构建及署名](manuscript/README.md) · [各附件哈希](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/releases/download/proof-v4/SHA256SUMS.txt) · [提交勘误](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/issues/new)

PDF、TeX 和 BibTeX 源码按 **CC BY 4.0** 公开。独立审稿材料与复算代码采用 MIT 许可。[稿件许可](manuscript/LICENSE.txt) · [审稿材料许可](LICENSE)

## English edition

This project publishes a **299-page condensed English exposition of Dirichlet GRH**, including the classical Riemann hypothesis at modulus one. Revision 4 retains the layout of the 322-page source, expands the two Section 7 arguments, and records the mathematical inputs behind the 119-page follow-up review. The source archive rebuilds the published PDF. [Read the manuscript](manuscript/dirichlet-grh.pdf) · [Mathematical audit](audit-v4/) · [Download the release](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/releases/tag/proof-v4)
