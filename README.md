# 黎曼猜想证明压缩版（322 页 → 294 页）

**[阅读 294 页英文 PDF](manuscript/dirichlet-grh.pdf)** · [TeX 源码](manuscript/main.tex) · [逐页核验](audit-v3/pages.md) · [43 条编号陈述](audit-v3/statements.md) · [提交勘误](https://github.com/lunarlwhite-ui/dirichlet-grh-293-review/issues/new)

本稿压缩 Kaiwen Jin 整理的英文论证，保留原稿的 11 pt AMS 版式、Letter 纸张和附录 A–F。它讨论所有狄利克雷特征的广义黎曼猜想，模数取 1 即为经典黎曼猜想。首轮压缩到 293 页，本次补全两处证明后为 294 页，比原稿少 28 页。底层证明由 Levent Alpöge 与 Claude 完成，本版使用 OpenAI Codex 协助改写。[322 页固定原稿](https://github.com/yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis/tree/163ad1f1289299b14dad7f48aa292cd5f85c69ca) · [底层 Lean 源码](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207)

本版逐页检查了英文全文。171 页的关键推理在列明前提下独立重推，119 页核对了对应的形式中间结果，另有 4 页目录或书目。43 条编号陈述中，27 条重推，16 条依赖形式桥接。部分英文另证仍有步骤待独立复证。[修正详情](audit-v3/) · [逐项范围](audit-v3/open-points.md)

## 压缩了什么

| 从哪里读 | 可复核的问题 |
|---|---|
| [§3.2–3.3 协体积上下界相消](covolume-bound.md) | 向量族缺少若干维数时，怎样控制误差，并在素数幂余项估计中少损失一个对数因子？ |
| [§8.4 有限域旗标计数](flag-count.md) | 怎样用置换的带符号求和得到完整旗标数的倒数？附 [32 组精确算术复算](check_flag.py)。 |
| [附录 E.2 单位坐标的保留](primitive-coordinate.md) | 在完整素数幂模数上，增加指定点取零的条件后，何时仍能选到一个可逆坐标？ |

§9.2（第 70–71 页）补入一般有限模的局部对偶及新旧素位的论证。§11.15（第 155–156 页）在环境空间建立伴随关系，再证明下降向量落回原子空间。上一版 §11.11 的行列式修正保留。原稿和本版之间有 367 段源码差异，均可双向重建。[改动索引](index-guide.md) · [逐段行号与哈希](review-index.tsv) · [293 页历史版本](https://github.com/lunarlwhite-ui/dirichlet-grh-293-review/releases/tag/293p-v2)

底层紧凑 Lean 导出的五个目标已由本机完整重放。英文改写另有逐页、逐项的数学审稿记录。欢迎提交涉及页码、具体前提和下游结论的勘误。[重放方法](replay.md) · [原始日志](con-ron.log) · [勘误入口](https://github.com/lunarlwhite-ui/dirichlet-grh-293-review/issues)

## English edition

The 294-page English exposition treats Dirichlet GRH and includes classical RH at modulus one. It preserves the layout of the 322-page source. The review records which inferences were independently rederived and which use a checked formal intermediate theorem. [Manuscript and build](manuscript/README.md) · [Audit](audit-v3/README.md)

**许可 / License**　修订 PDF、TeX 和 BibTeX 源码按 CC BY 4.0 发布。独立审稿笔记和复算代码沿用仓库的 MIT 许可。[署名与作品许可](manuscript/README.md#license-and-attribution) · [MIT](LICENSE)
