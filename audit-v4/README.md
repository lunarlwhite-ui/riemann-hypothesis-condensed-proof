# 第四版英文推导复证 / Independent mathematical review

本版覆盖上一轮登记的全部 **119 个物理页和 16 条编号陈述**。参考基准为本地第三版 294 页稿，本版 PDF 为 299 页。逐项记录从英文的输入推导所需结论，写明量词、规范和调用的前提。底层 Lean 的结果另有固定版本与内核记录。[119 页及新页码](pages.md) · [16 条编号陈述](statements.md) · [新稿全部 299 页导航](all-pages.md) · [新版英文 PDF](../manuscript/dirichlet-grh.pdf)

| 上轮待复核范围 | 旧物理页数 | 编号陈述数 | 本次推导 |
|---|---:|---:|---|
| 主比较、第 7 节、原层级有限比较与秩一提升 | 26 | 5 | [主定理归约](main-comparison.md) · [§7](section-7.md) · [有限比较](definite-local-comparison.md) · [秩一提升](rank-one-heights.md) |
| 扭曲、原格分母、周期格及伽罗瓦附着 | 56 | 5 | [算术](arithmetic.md) · [临界端点](endpoint.md) · [附录 D](period-lattices.md) |
| 附录 A–C | 37 | 6 | [CM 曲线、实积分与稳定转移](local-estimates.md) |

这 16 条包括主定理 1.1、命题 3.1–3.3、8.4、9.1、9.2、10.1、A.1、A.2、B.1、B.6、B.7、B.9、E.1 和 F.1，编号类别以逐项表为准。正文中带假设的命题保持原来的条件；应用到主定理时，台账指明这些条件由哪一步提供。上轮另有 171 页与 27 条陈述在列明前提下重推，4 个物理页为目录等非证明材料。[294 页基准全表](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/blob/0caf71b78ab77ad85871efa640b6a6a35c9a2c29/audit-v3/pages.md)

## 两处第 7 节补证

- 利用所有正级列的 Gram 等式及最小非零级证明单射，再应用 Witt 延拓。按目标等级消元，逐个检验边界主元及零级字符串的稳定条件，保留 Bessel 群中连接中间空间与串的非对角项。检查包括空串、单元素串以及限制形式退化的情形。[正文 §7.3](../manuscript/sections/seesaw.tex) · [独立推导](section-7.md) · [交叉审查](section-7-second-read.md)
- 两次零项在每个剩余 Heisenberg 坐标上作向量比较。补上缺平面，逐个核 Haar 概率与纤维体积、末端额外单位线、三项行列式角色和有限处的 Gauss 相位。有限翻转单位的范数为 −1，无限处分量为 1。多项式延拓使用能控制 theta 取值的高斯系数 L¹ 范数。[正文 §7.5](../manuscript/sections/seesaw.tex) · [算子层级复核](section-7-second-read.md)

## 另外几处可能改变推导的细节

- 秩一极限的临界 Tate 积分分别从两种极化取端点。固定实向量后，秩零和等秩的两次匹配使用同一中间测试。使用两个有限素位及其共轭分量，区分精确支撑和未分歧插点。[临界端点](endpoint.md) · [独立反例检查](endpoint-second-read.md)
- 三个空权块的点核恒等式产生三级类数因子。未归一化的源类和带回一个类数，测试完整提升时剩二次因子。每个嵌入可以选不同字符，几何均值所给的非零乘数保持同一个。[秩一归一](rank-one-crosscheck.md)
- 周期格递归必须在正周期环的规定格内进行。在正指标处，除以相应因子保留的是 t-adic 滤过；通过全体指标的 level-zero 判别才返回原积分格。去掉正周期环的限制已有秩一反例。[周期格推导](period-lattices.md) · [压力测试](period-second-read.md)
- 局部 Selmer 条件区分指数零和正指数，环面 Frobenius 指数使用归一 Jacquet 算子；实峰值的显式系数取最低紧型的最高权向量。原层级的有限 Smith 成本和旗标体积另经独立审查。[算术推导](arithmetic.md) · [局部推导](local-estimates.md) · [有限矩阵复核](definite-second-read.md)

## 复核的边界

本轮完成的是英文论证的数学核查。一般性文献结果按其原定理及适用条件使用，包括 Witt 延拓、局部和整体对偶、Bloch–Kato、局部–整体相容、theta 对应及自守迹比较。独立推导来自本项目内的并行审阅和交叉检查，尚无外部同行审稿结论。这些记录不构成新增的英文到 Lean 形式化。读者可按英文台账逐项复核。原固定 Lean 导出的五个公开目标有单独的完整重放日志，本次英文编辑没有更改形式证明对象。[固定输入与重放](../replay.md)

本版源稿与 322 页原稿的 386 段差异在 29 个文件中，双向替换均还原归一换行后的完整源码。PDF 已逐页渲染，核查印刷页码、版心及 861 个内部链接。PDF SHA-256 为 6edaac658077ffe4a8a3be8377dbdf935d7922d6e9427f59b9fa02b882d73870。[源码差异索引](../review-index.tsv)

**English.** All 119 follow-up pages and all 16 previously bridged statements have written check records. Published mathematical inputs remain explicit. The supplemental reports trace the steps of the English exposition and give counterexamples to broader interpretations of several local assertions. The existing kernel checks concern the fixed formal proof. This edition is available for independent scholarly criticism.
