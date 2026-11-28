# 修订和核验说明 / Mathematical audit of revision 3

**审稿结论。** 两处重点补证已在英文正文交叉重推。294 个物理页均有审稿记录，43 条编号陈述均检查了论证或相应的已核形式结果。主定理 1.1 有直接的形式对应；其英文证明链还依赖若干采用不同推导路线的中间命题。下表与未闭合清单标出这些界限。

- [逐页核验：最终 PDF 的 294 个物理页](pages.md)
- [逐项核验：24 个引理、12 个命题、4 个定理、3 个推论](statements.md)
- [尚未逐步独立复证的英文论证](open-points.md)
- [本次定稿 PDF](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/blob/0caf71b78ab77ad85871efa640b6a6a35c9a2c29/manuscript/dirichlet-grh.pdf) · [TeX 源码](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/blob/0caf71b78ab77ad85871efa640b6a6a35c9a2c29/manuscript/main.tex) · [英文与形式命题对应](proof-bridges.md)

## 如何读状态

**重推（有前提）** 表示从列明的假设或前序结果独立导出了该页的核心步骤或该条陈述。一个依赖前序引理的正确演算，不会把前序引理自动升级为已证。
**部分核验** 说明具体检查了什么，同时列出未独立重建的推理、或只对照了部分适用条件的外部输入。**目录 / 书目** 只计入逐页覆盖。书目开始所在的倒数第二页还含定理 F.1 的结尾，按数学页记录。
未编号的长推导，包括整个附录 D，随实际页码逐页列账；“43 项”指 LaTeX 中明确编号的定理类环境。

| 核验对象 | 由已列前提独立重推 | 对照已核形式中间命题 | 目录或书目 |
|---|---:|---:|---:|
| 294 个物理页 | 171 | 119 | 4 |
| 43 条编号陈述 | 27 | 16 | 0 |

**形式桥接**表示核对了固定 Lean 命题的声明、假设、参数、应用和与本稿所需结论的关系。英文另外采取的路线可能还有未逐步独立复证的推导。这 119 页和 16 条都是同一篇稿子的交叠计数。具体前提和范围见[未独立复证清单](open-points.md)。

## 第一轮的七项修订

| 上版问题 | 新版页 / 位置 | 改动和验算 |
|---|---|---|
| §9.2 指向已删掉的幂剩余论证 | pp. 70–71 · [英文正文](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/blob/0caf71b78ab77ad85871efa640b6a6a35c9a2c29/manuscript/sections/fit-twists.tex#L604-L672) | 改为直接对一般有限模推导，保留测试素位的定向及新增素位的限制。 |
| §11.15 只在子空间上测试配对 | pp. 155–156 · [英文正文](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/blob/0caf71b78ab77ad85871efa640b6a6a35c9a2c29/manuscript/sections/volumes.tex#L420-L453) | 先在环境空间建立伴随，再证返回层级和标记投影的像，最后使用子空间的非退化配对。 |
| §11.14 六处下标的排印 | p. 155 · [正式公式](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/blob/0caf71b78ab77ad85871efa640b6a6a35c9a2c29/manuscript/sections/volumes.tex#L379-L389) | 恢复 s、l、e 的字体命令。再次展开平方后指数，得到 −t(2s+t)−s(s+t)+(s+t)(s+2t)=t²。 |
| §11.16 恒等陪集末列的合并长度与逆矩 | p. 161 · [范数和壳求和](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/blob/0caf71b78ab77ad85871efa640b6a6a35c9a2c29/manuscript/sections/completion-rows.tex#L185-L225) | f 处局部长度均为 1，合并为 √f。非恒等列长至少 d*²/2，逆矩至多 (√f/λ)^A。壳和 ≤16/(3d*²)<10/d*。 |
| 附录 B.1 的 Heisenberg 中间坐标 | p. 187 · [逆群元](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/blob/0caf71b78ab77ad85871efa640b6a6a35c9a2c29/manuscript/sections/sieve.tex#L52-L73) | 由 n(v,β)⁻¹=n(−v,−β) 得 −cv。Jacobian 的绝对值与枢轴 c 保持原值。 |
| 附录 B 加权频率不等式的乘积范围 | pp. 190–191、200 · [不等式](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/blob/0caf71b78ab77ad85871efa640b6a6a35c9a2c29/manuscript/sections/sieve.tex#L262-L278) · [下游代入](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/blob/0caf71b78ab77ad85871efa640b6a6a35c9a2c29/manuscript/sections/sieve.tex#L934-L951) | 明写 (bB₀²)^{3f}。i 个 head sums 的两项指数至多 180fmi² 与 30fmi²K_h；用 m=2n、i≤n、K_h=n⁶ 都落入 O(fn⁹)。 |
| 附录 E.2 的二次符号在模 2 消失 | p. 274 · [两个分量的目标群](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/blob/0caf71b78ab77ad85871efa640b6a6a35c9a2c29/manuscript/sections/first-order-return.tex#L379-L390) | 只把 εη 约化模 ℓ^ν，第二分量保留在 {±1}。核恰固定 E 和 μ_m；即使 ℓ=2, ν=1，复共轭仍可检测。 |

此外，§11 的互补矩阵用竖叠明确维数；交换和等秩论证的陈述明确携带实际使用的非空、精确 tame 支撑及相应的角权条件。前版 §11.11 的行列式修正继续有效。[上一版该项的完整验算](../section11-correction.md)


第二轮还补清了局部 p-adic place 与选取同构的量词、双模共用的剩余斜率、全局比较中各幂的精确 tame 导子、Fock 多项式的源侧卷积，以及原始长度下界与截断第一极小值的区别。附录 B 的混合积分在正楼层需要支撑满足近性。正文补入此条件，正楼层调用取相同核，唯一不同核的误差项位于零楼层，其近性条件自动成立。[扭曲选择](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/blob/0caf71b78ab77ad85871efa640b6a6a35c9a2c29/manuscript/sections/fit-twists.tex) · [比较形式](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/blob/0caf71b78ab77ad85871efa640b6a6a35c9a2c29/manuscript/sections/comparison-forms.tex) · [混合核与应用](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/blob/0caf71b78ab77ad85871efa640b6a6a35c9a2c29/manuscript/sections/real-cell.tex#L1185)

逐名索引以同一解压哈希为依据，从 165,589 条带证明值的定理记录中摘出 **163** 条供定位。偏移从未压缩流零基计数；按名取得记录只证明它在导出中的位置，数学适用性另见桥接表。[声明和证明项编号](reviewed-formal-records.tsv) · [全流索引程序](index_declarations.cjs) · [算术页补充](ar-page-bridges.tsv) · [局部页补充](lo-page-bridges.tsv)

## 两处补证如何核对

**§9.2。** 先核对 A 被 m 消掉、U 同时平凡作用于 A 与 μ_m、旧局部条件含余边界，而 y(γ_i)=0 暂不施加。在 D 处放宽 primal 的局部结构，与原来的不分歧结构比较。局部 Tate 对偶把 tame 商配到对偶的不分歧 Frobenius 评价；Poitou–Tate 因而给出旧 dual Selmer 中映到 w 的类。在 U 上限制该类所得同态满足所需的等变性。将完整有限对偶模在 K 上分解成阶数 r′|m 的循环分量，借 Kummer 理论及局部化类群为零，把每一分量表示为局部化单位的根。这样才有 x(g)=w_{π(g)}。最后对新 cocycle 使用全局杯积互反：在 D 上仍不分歧，旧处正交，故只剩新素位的配对。E 为 CM 域，没有实位贡献。固定 Lean 中的分裂素位引理与其在非循环模上的实际调用均已对照。[一般引理](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/ClassField/GreenbergWiles/SelmerRelations.lean#L48-L71) · [实际调用](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/TiltingLemma.lean#L109-L140) · [Poitou–Tate，Milne I.4.10](https://www.jmilne.org/math/Books/ADTnot.pdf)

**§11.15。** 在 W 上取 x，把下降向量拉回环境空间得 v。对每个环境测试 t，伴随关系给出 ⟨v,t⟩=⟨Ax,At⟩。主层的余数作用在接收方以单位块延拓，行列式相位抵消，故 v 固定于原层级；离开标记素位的卷积与 e₀ 交换，极限亦然，故 v∈W。此时 W 的非退化配对和 S_i 的自伴性才给出 w₀v=S_ix。测试范围、层级不变性、投影交换三项分别回查，两次共轭以及归纳权重 w₀w₁^m/w_m 也已复算。[紧凑 Lean 的环境内积](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Exchange/TriangleArrows.lean#L74-L105) · [可读版显式 h_base](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/ChainNorms.lean#L625-L649) · [上游提出的测试空间问题](https://github.com/yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis/issues/1#issuecomment-7220191515)

最近一轮也明确了 §7.3 的消失发生在有理 Bessel 轨道整体。不同频率代表的贡献可能各自非零。两种分级的 Fourier 系数及后续积分的独立复核见[第 7 节专项核验](seesaw-review.md)。

## 形式证据与成品检查

上轮完整 con-ron 重放已接受紧凑版 204,583 个证明声明，并验证五个顶层目标。本次改动的是英文 TeX。这次重新流式读取相同导出的 **5,172,274,528 字节**，复算 SHA-256 并定位 **8 个带证明项的声明**，包括一般模分裂关系、实际 Selmer 调用、环境空间 Gram 公式、下降归纳以及短/长终端命题。记录提供零基字节偏移、名称 ID、类型 ID 和证明项 ID。这项扫描没有再次运行完整内核，也不把英文等价性自动计为已证。[8 条机器记录](formal-records.json) · [全量重放日志](../con-ron.log)

~~~sh
# Node.js 24; use the compact-solution.ndjson.zst linked in the replay notes.
node locate-core.cjs compact-solution.ndjson.zst formal-records-local.json
python check_repairs.py
~~~

对最终 PDF 已渲染全部 294 页、检查文本和印刷页码、各页版心边界及 858 个内部链接，并视觉检查补证页和前后页。有限例复算涵盖非循环模的双湮灭子、逆元负号、受限配对的反例、模 2 保留符号、乘积对全部嵌入的作用以及壳和常数。有限例用于捕获回归；一般证明以正文推导为准。


**English.** All 294 pages and 43 numbered statements have individual records. The review rederived 27 numbered statements under their listed inputs and matched 16 to checked formal intermediate results. Some alternate English derivations remain open to step-by-step independent review. The pinned formal export and the English manuscript have distinct verification records.
