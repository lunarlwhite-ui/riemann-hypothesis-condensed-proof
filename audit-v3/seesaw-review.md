# 第 7 节 seesaw 恒等式的独立核验边界

**结论。** 294 页定稿第 36 页式 (26) 的量词、向量空间、归一化方向和终端对偶均与固定源码对应。本次独立推出了其第 29 页 Eichler 变换的支撑条件与相位公式，给出了两种目标分级共同 Fourier 系数的独立证明，并复核了有理轨道上的消去。整条式 (26) 仍应保留形式桥接状态。本报告没有发现式 (26) 的反例。

审查基准为压缩稿的 `manuscript/sections/seesaw.tex` 和固定版本 `72fead10` 的 `grh-compact/src/`。下列行号属于该固定源码，不以文件中的简介冒充定理。暂取第 7.1–7.2 节的最高向量与投影构造为输入，向下追踪第 7.3 节的一次展开和它进入最终恒等式的方式。

## 端点与调用方向

原命题为 $\exists c_{\rm ss}\in\mathbb C^\times\,\forall\vartheta\,\exists\Psi\ {\rm good}\,\forall\phi\in C_N,\ \Theta_\vartheta\mathsf P(c_{\rm ss}\phi)=B_{\vartheta,\Psi}\phi$。把 $c_{\rm ss}$ 放在原 Poincaré 输入一侧至关重要。`New/Seesaw/SeesawTheorem.lean:135–145` 写的正是上述量词和方向；`New/Exchange/CrudeModularData.lean:62` 将右边定义为有限张量组合后复合最后的限制映射。

| 英文步骤 | 中间 Lean 调用 | 本次核实的作用 |
|---|---|---|
| 第 28–30 页，一次 Bessel 展开与下一阶段的 generic 性 | `Lib/Weil/Periods/UnfoldingStep.lean:277–290,292–296,353–390` | 两串长相差 1。常数相同用于传递 generic 性；实际展开要求连续的自守、快速递减目标测试及带源幺幂特征的连续 $P$，并同时给出绝对可积与积分等式。 |
| 第 31–32 页，有限支撑的位置与重数 | `New/Seesaw/UnfoldingStages.lean:69–82`、`New/Seesaw/SeesawTheorem.lean:35–76` | 归纳需要非零积分给非零被积点、首处 $y_0\in K(g)$ 和 ramified 输入。有限代表集随 twist 选；其重数整除该 twist 导子的某个幂。 |
| 第 32–33 页，两箭头合并 | `New/Seesaw/DoubleLiftValue.lean:55–74,91–118`、`New/Seesaw/UnfoldingStages.lean:34–59` | 对偶第一箭头后叠放 $(T^*,T')$；先选成对积分的常量，再遍历字符、输入、有限位置及 generic $P$。`unfoldStage_even` 也先选实线性泛函，再遍历 twist、列和有限元。此处仍以两零项的识别为模型输入。 |
| 第 35–36 页，清分母、构造好数据、从所有配对得到向量 | `New/Seesaw/AdmissibleComb.lean:79–83`、`New/Seesaw/GoodDatumExists.lean:43`、`New/Seesaw/SeesawTheorem.lean:137–154` | 若原配对为 $A_\infty C_f$ 倍的有限和，清分母后输入须乘 $d_{\rm cut}/(A_\infty C_f)$；乘积为零时，原配对全零，可取 $c_{\rm ss}=1,\Psi=0$。同一标量先于 twist；不变性用于张量和；末步由所有共轭测试的配对相等和非退化性得到向量相等。 |

## 已独立推出的坐标式

令 $d$ 为目标分级，$g$ 为源分级，$g(q^\vee)=-g(q)$。源、目标 Gram 矩阵分别为 $J,J'$，$M^*=J^{-1}M^\dagger J'$，$\dagger$ 表示共轭转置。对固定 $k$ 令 $a=g(k)$。英文第 279–294 行的三个支撑条件是

$$
v_p=0\ (g(p)<\max(1,2+a)),\quad
(Mv)_p=0\ (d(p)\le\max(a,-1)),\quad
M_{p,k^\vee}v_q=0\ (d(p)+g(q)\le0).
$$

取 $x$ 仅支撑在 $k^\vee$ 上，$\sigma=x^\dagger Jx/2$。Eichler 变换为 $u-I=vx^\dagger J-xv^\dagger J-\sigma vv^\dagger J$。由分级 $v^\dagger Jv=x^\dagger Jv=0$，且 $\sigma+\bar\sigma=x^\dagger Jx$，展开即得 $u^\dagger Ju=J$。计算它能否代入“存活”条件时要同时检验两个不同的次数。

- $vx^\dagger J$ 的输入级为 $a$、输出至少 $a+2$。$xv^\dagger J$ 的输出级为 $-a$，输入至多 $-(2+a)$。最后一项的输入至多 $-1$，输出至少 $1$。所以 $u-I$ 的源次数至少为 2。
- 左乘 $M$ 后，第一项的非零输出满足 $d(p)>a$。第二项若输入级为 $g(q)$，则 $v_{q^\vee}$ 和 $M_{p,k^\vee}$ 同时非零，由第三个支撑条件有 $d(p)-g(q)>0$。最后一项输出至少为 0、输入至多为 $-1$。故 $M(u-I)$ 对目标分级的次数至少为 1。

再令 $R=M^\dagger J'M$，$z=x^\dagger Rv$。矩阵迹的循环性给出

$$
\operatorname{tr}\bigl(J^{-1}R(u-I)\bigr)
=z-\bar z-\sigma\,v^\dagger Rv .
$$

$\sigma$ 与 $v^\dagger Rv$ 均被共轭固定。模型使用的 $j$ 满足 $\bar j=-j$；标准加性特征经迹定义，因而在反共轭部分上平凡。将上式乘 $j/2$ 后，其特征值与 $jz$ 的相同。恒等矩阵所给的迹 $\operatorname{tr}(J^{-1}R)$ 也被共轭固定，其 $j/2$ 相位同样平凡。这解释了实质性的二次项为何可以消去。选 $\overline{x_{k^\vee}}=j^{-1}(J^{-1})_{k,k^\vee}t$。$J^{-1}$ 的第 $k$ 行只在 $k^\vee$ 处非零，故 $jz=t(M^*Mv)_k$。对 $T$ 作同一计算，存活给出对所有阿代尔 $t$ 均有 $\psi(t[(M^*M-T^*T)v]_k)=1$。加性配对的非退化性即得英文展示式。

固定源码可对照 `Lib/DiscreteSeries/Bruhat/EichlerMaps.lean:18–32`、`Lib/Weil/Periods/FiniteBesselGroup.lean:76–93`、`Lib/Weil/Periods/BesselIntegral.lean:33–35,88–97`、`Lib/Weil/Periods/UnfoldingStep.lean:33–59` 和 `Lib/Adelic/Adeles/AdditiveCharBasic.lean:79`。

## 两个目标分级的同一 Fourier 系数

原文第 263–274 行所指的等式可从常数项的定义给出独立证明。它对固定源码的整个 $L^1$ 重现模型成立。以下用 $\Theta_0$ 表示 Hom 空间的有理 theta 泛函，以区别于式 (26) 中的提升算子。记 $\rho(s)$ 为以有理坐标表示的 Heisenberg 平移。基本规范是 $\Theta_0\rho(r)=\Theta_0$ 对每个有理矩阵 $r$ 成立，且 $f(s)=\Theta_0(\rho(s)f)$。在这些规范下，证明给出确切的符号与归一常数。

**1. 常数项就是紧群上的普通 Fourier 系数。** 对 $D=0$ 或 $D=g'$，令 $J_D=\{(b,a):D(b)<g(a)\}$，$P_D$ 为所有正 $D$ 次数的正向 Hom 矩阵所形成的加性子空间。让反向矩阵 $y$ 只在转置的 $J_D$ 上有条目。由于两侧 Gram 矩阵把等级配对到相反等级、$D(b^\vee)=-D(b)$，取伴随后 $s=y^*$ 正好遍历 $P_D$。此变换在阿代尔及有理矩阵上同时是可逆加性变换，所以在两个紧商间推前**归一化 Haar 概率**仍为归一化 Haar 概率。频率类 $\mathrm{Mat}(E)/\mathrm{nonnegMaps}(D)$ 由正向矩阵 $w$ 的 $J_D$ 条目唯一决定。记反向矩阵的相应紧商为 $K_D$，并记 $H_D(y)=\Theta_0(\rho(y^*)f)$。$P_D$ 全迷向：非零配对要求两等级差互为相反数，不可能同时为正。故 $H_D$ 对该子空间的有理晶格是周期函数。

$C_w={\rm CT}_D(w;f)$ 的定义为在 $s\in[P_D]$ 上取 $(\rho(w)f)(s)$ 的平均。使用 Heisenberg 交换律一次，得到
$$
\Theta_0(\rho(s)\rho(w)f)
=\psi(j\,\operatorname{tr}(w^*s))\,\Theta_0(\rho(w)\rho(s)f)
=\psi(-j\,\operatorname{tr}(yw))\,H_D(y).
$$
第一步的相位是半相位的平方。第二步用 $w$ 为有理矩阵、$\operatorname{tr}(w^*y^*)=\overline{\operatorname{tr}(yw)}$、$\bar j=-j$ 和 $\psi(\bar a)=\psi(a)$。所以 $C_w$ 是普通系数 $\int_{K_D}H_D(y)\psi(-j\,\operatorname{tr}(yw))\,dy$。有理频率代表的选择随即消失。固定定义见 `Lib/Weil/Periods/UnfoldingStep.lean:138–145`、`Lib/Weil/Periods/BesselIntegral.lean:26–35`、`Lib/Weil/Construction/Projections.lean:40`、`Lib/Weil/Construction/PairDefs.lean:111–132,218`。

**2. 在此模型中这些系数确实绝对可和。** 下面给出标量系数所需的界，不必先将零项构造为另一个 Weil 空间中的向量。令 $e$ 为模型真空、$z$ 为完整正向 Hom 空间的阿代尔坐标。因有理矩阵晶格余紧，可写 $z=r+z_0$，$r$ 有理，$z_0$ 属于固定紧集 $L$。由 Heisenberg 乘法律，
$|C_w(\rho(z)e)|=|C_{w+r}(\rho(z_0)e)|$。加 $r$ 只置换有理频率类。因此只需对 $z_0\in L$ 证明统一的绝对和界。

对于这族真空，$H_{D,z_0}(y)=\Theta_0(\rho(y^*)\rho(z_0)e)$ 共同固定 $K_D$ 有限部分的一个开子群 $U$。有限真空是格子的示性函数乘局部常数相位，充分小的平移固定该真空；还可缩小 $U$，使其与 $L$ 的有限部分之间的交换子均为一。这一缩小对整体紧集有效，因为连续的阿代尔加性配对在有限处有开核，有限部分的紧集含于某个统一分母的格子。故这些函数降到同一个有限维紧阿贝尔李群 $K_D/U$，可按有限多个环面处理。也可用加性强逼近把有限坐标模 $U$ 移入零类，此时实坐标只需模一个完全晶格。

设环面的实维数为 $d_0$。对任何给定阶数，$H_{D,z_0}$ 的实导数在全部 $z_0\in L$ 和紧环面上有一致上界。取实坐标紧基本域，在模型的 $L^1$ 范数下微分真空平移：每阶导数是有界参数下的多项式乘一平移高斯与单位相位，其 $L^1$ 范数一致有界。有限处只贡献固定质量；外层 $\Theta_0$ 是有界线性泛函。对 $(1-\Delta)^m$ 分部积分，取整数 $2m>d_0$，得环面上第 $\nu$ 个 Fourier 系数绝对值至多 $A_m(1+\|\nu\|^2)^{-m}$。其他不平凡作用在 $U$ 上的字符系数均为零。由于 $j\ne0$，自对偶配对和有理频率的投影给出的 $\nu$ 无重复。这给出 $\sup_z\sum_{[w]}|C_w(\rho(z)e)|<\infty$。

最后用模型自身的重现关系 $f=\int a_f(z)\rho(z)e\,dz$，其中 $a_f$ 是原始 $L^1$ 重现坐标，$\|a_f\|_1=\|f\|$，它与 $\Theta_0(\rho(z)f)$ 的自守坐标须区分。每个 $C_w$ 是有界线性泛函：其定义为有界的 $\Theta_0$ 在等距平移后对紧商作概率平均。对任意有限频率集 $S$，先将 $C_w$ 移入积分，再求和，便得
$$
 \sum_{[w]\in S}|C_w(f)|
 \le \|f\|\ \sup_z\sum_{[w]}|C_w(\rho(z)e)|.
$$
取上确界得到全部测试的绝对可和性及一致算子界。模型的 $L^1$ 范数见 `Lib/Weil/Construction/PairDefs.lean:21–24`，重现关系直接来自 `Lib/Weil/Construction/Model.lean:195–204`，真空因子可对照 `Lib/Weil/Construction/AdelicHeisenberg.lean:14`、`Lib/Weil/Construction/FiniteHeisenberg.lean:74` 及 `Lib/Weil/Construction/FiniteVacuum.lean:49–60`。有理晶格余紧和矩阵对偶分别见 `Lib/Adelic/Adeles/RationalPoints.lean:111`、`Lib/Adelic/Adeles/AdeleSelfDual.lean:26–40`。源码 `UnfoldingStep.lean:191–206` 通过混合模型得到相同的标量界。

**3. 限制变量即筛选频率。** 令 $I=\{(b,a):\max(0,g'(b))<g(a)\}$，则 $I$ 同时包含于两者的 $J_D$。绝对可和给出 $H_D$ 的一致收敛 Fourier 展开；其和等于原连续函数，是因为它们有相同 Fourier 系数，而紧阿贝尔群的字符张成稠密子空间。令不在 $I$ 的反向坐标为零，在公共子群 $K_I$ 上对 $\psi(-j\operatorname{tr}(yT))$ 加权积分。概率 Haar 下，非平凡字符积分为零、平凡字符积分为一。因此
$$
 \sum_{\substack{[w]\in\mathrm{Mat}(E)/\mathrm{nonnegMaps}(D)\\w|_I=T|_I}}
       {\rm CT}_D(w;f)
 =\int_{K_I}\Theta_0(\rho(y^*)f)\,
           \psi(-j\operatorname{tr}(yT))\,dy .
$$
右边只依赖 $I,T,f$。这也与先在全部矩阵上投影到 $I$ 然后取归一化平均完全相同。已经独立确定的有伴随方向、完整 $j$ 相位、逆特征、常数一及 $L^1$ 模型上的收敛。形式来源是 `Lib/Weil/Periods/UnfoldingStep.lean:208–224` 和 `Lib/General/Analysis/FundamentalDomain.lean:42–53`。

**有限算术核对。** 取坐标群 $(\mathbb Z/4)^3$，在 $\mathbb F_{17}$ 用四阶单位根 $4$，并取 $h(a,b,c)=1+a^2+2b+3c+ab+bc+2ca$。分别对 $h(a,b,0)$、$h(a,0,c)$ 做二维归一 Fourier 变换，固定第一频率为 1、对第二频率求和。采用负指数，两种和均为 $7\bmod17$，亦等于 $4^{-1}\sum_a h(a,0,0)4^{-a}$。改为正指数时三者均为 8。已枚举全部二维输入复算。这一小例检验投影与相位符号的区分；阿代尔命题由前述证明给出。

**更深的模型输入与剩余边界。** 标量短证从既定 theta 泛函的有界性及对有理 Heisenberg 平移不变性出发；本次未从零构造这个泛函。固定源码 `Lib/Weil/Construction/ThetaFunctional.lean:253` 证明其存在，`Lib/Weil/Construction/PairDefs.lean:66–72,111–129` 选择并输运到指定有理框架。该选择可能带的总体标量在两边出现一次，不影响本恒等式。本文证法无需假设两个较小空间上的零项本来已经归一相等；它也不推出这些向量值零项的全部等变公式。

从这里继续朝式 (26)，本次没有独自完成的下一项是第 29 页在零目标分级下，由抽出的 Gram 等式对所有正级列建立单射，并对实际目标分级的所有边界枢轴证明其稳定子恰为 Bessel 群（`UnfoldingStep.lean:62–114`）。更后面的**向量值**两步合并还须证明，对所有有限测试和幺幂位移，同时取两次正级平均确实对应堆叠频率 $(T^*,T')$ 的同一个零项算子，且能下降到最后限制映射（`New/Seesaw/DoubleLiftValue.lean:58–118`）。第一节的标量 Fourier 筛选只给一个泛函取值，不能替代这个算子等式。


**后一处容易误读的过渡。** 第 276 行之后，非存活项的消失发生在有理 Bessel 轨道的贡献上。若 $\Gamma=B(E^+)$、$S_w$ 为频率类的有理稳定子，正确的组合为
$\int_{\Gamma\backslash B}\sum_{z\in\Gamma w}K_z
=\int_{S_w\backslash B}K_w$。$K_w$ 仅需对 $S_w$ 不变，在 $\Gamma$ 下其指标会被置换。然后才在稳定子商上利用非平凡单位相位消去积分。固定证明给出有理协变和相位比 `UnfoldingStep.lean:230–261`、轨道重组 `:313–349`，并调用 `Lib/Adelic/QuotientMeasure/CocompactIntegrable.lean:128–136,167–177`。后一条不假设展示相位的幺幂元正规化 $S_w$；不能直接将其左乘写成 $S_w\backslash B$ 上的保测变换。

这个区别可用普通积分核验。取 $B=\mathbb R,\ \Gamma=\mathbb Z,\ S=2\mathbb Z$，核为 $K_0(r)=e^{\pi i r}$、$K_1(r)=K_0(r+1)=-K_0(r)$。在 $[0,1]$ 上，第一项的积分为 $2i/\pi$，第二项与之相反。两项和的积分，以及 $[0,2]$ 上代表项的积分都为零。故即使最终轨道消失，任一固定截断下的单个代表项也未必消失。此例限定英文一句话的读法，不反驳其下游恒等式。

Wang 的原论文命题 3.2 和定理 4.5 给出与幂零轨道有关的 theta 周期展开，论文处理的尖自守输入与周期测试有自己的记号和归一。上面的 Fourier 系数通过本模型的坐标等式核实。外部论文可供对比两侧周期和几何轨道。[Wang 的论文原文](https://arxiv.org/pdf/2311.14234)

**状态。** 式 (26) 的形式来源、量词、共同 Fourier 系数及列明的 Eichler 坐标式已核实。全套枢轴轨道、成对零项的算子等式与有限切割各处的局部计算仍需独立推导。本次未重跑固定 Lean 内核，也未改定稿页表。
