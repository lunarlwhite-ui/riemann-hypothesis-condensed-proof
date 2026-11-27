# §11.11: determinant factor in the line gauge

**Corrected in the 293-page edition, release 293p-v2, p. 135.** The previous display put two matrices of different orders inside a single determinant. We thank RayzorYv for reporting the dimension mismatch and the author of the focused upstream erratum for providing a reproducible formal check. [Original report](https://github.com/yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis/issues/1#issuecomment-7220191515) · [Upstream erratum](https://github.com/yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis/issues/4) · [Corrected source](manuscript/sections/comparison-forms.tex#L332-L367)

## The scalar identity

At an embedding $v\in\Phi$, write $H=\delta_{h,v}$ on $V''$ and $G=\delta_{L,v}$ on $L^+$. Their orders are $n''=r+9m+1$ and $12m-j+1$. The change of variables $X\mapsto H^{-\mathsf t}XG^{\mathsf t}$ is well-defined on the rectangular block. It does not require $H$ and $G$ to have the same order.

For a full stacked matrix $S$, adjoining the carrier rows and the first variable columns gives
$$
2m+n''=p_j+\dim L^+=r+11m+1,
\qquad p_j=r-m+j .
$$
The left and right changes on this square matrix are $A=\operatorname{diag}(I_{2m},H^{-\mathsf t})$ and $B=\operatorname{diag}(I_{p_j},G^{\mathsf t})$ in their respective bases. Under the fixed column matching the right matrix may be conjugated by a permutation matrix, which preserves its determinant. Therefore
$$
\det(ASB)=\det(H)^{-1}\det(G)\,\det(S).
$$
This equality holds for singular $S$ as well. Invertibility is required of the transports. Multiplying over the $s_v$ stacked factors at each $v$ gives the scalar printed on page 135:
$$
\prod_{v\in\Phi}\bigl(\det(\delta_{h,v})^{-1}\det(\delta_{L,v})\bigr)^{s_v}.
$$

## Consequence for the proof

The finite Weil character contributes the reciprocal scalar, with weight $-s_v$ at each embedding. Their product is one before estimating any norm, even if a factor on its own has nonzero finite valuation. Expanding in the first columns still gives the Schur coordinate action at $\delta_h^{-1}$. The coefficient embedding for the unconjugated kernels is still $\phi\circ\mathrm{conj}$. Hence this correction introduces no multiplier, denominator, or new hypothesis in the line-gauge inequality (84); its other integrality inputs remain those stated in the manuscript.

The pinned Lean source already uses the two scalar determinants. The general lemma uses $c=H^{-1}$ and $g$ equal to the right transport enlarged by an identity block. The line-multiplier integrality proof calls both the determinant-substitution lemma and the first-column coordinate lemma, then cancels the weight. [General determinant and coordinate lemmas](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Rows/StackedDeterminants.lean#L327-L351) · [Application in the line-multiplier proof](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Rows/LineArithmetic.lean#L77-L105)

Run **python check_section11.py** for an exact rational-arithmetic cross-check using unequal transport ranks, non-diagonal matrices, fixed column permutations, singular stacks and exponents including zero. The determinant identity above proves the general case; the script exercises its implementation. The local audit concerns the corrected formula and its use in (84). The natural-language manuscript as a whole remains open for independent review.

## Matching the corrected step to the checked export

The corresponding proof terms were located in the same uncompressed compact solution checked in the earlier full con-ron replay. The SHA-256 of all 5,172,274,528 bytes was recomputed during this correction: **ab7b4223b9bd748a1aa68bdb63afb6d6264121fc834aadba7ba3d3796c32115b**. These are byte offsets from zero in that exact file. Each record is a theorem with a proof value.

| Declaration | Byte offset | Name ID | Type ID | Proof value ID |
|---|---:|---:|---:|---:|
| twoSidedSubst_stackedDetProd | 4,858,678,731 | 1337487 | 87603732 | 87608770 |
| twoSidedSubst_firstColsCoord | 5,078,383,932 | 1349934 | 91585256 | 91594730 |
| Data.lineMultiplier_integral_and_small | 5,085,115,370 | 1349835 | 91642723 | 91717279 |

The occurrence of these records connects the source-level argument to the previously checked export. The mathematical identification of the English notation with its two transports is given above. [Replay instructions and input hashes](replay.md) · [Full checker transcript](con-ron.log)

The [JSON evidence](evidence/compact-determinant-records.json) includes the original theorem records. To reproduce their positions and recompute the whole-file hash, use Node.js 24 and the compact solution download:

~~~sh
node evidence/locate-determinant-records.cjs compact-solution.ndjson.zst
~~~

The rational-arithmetic check passed 48 stacked identities (including four singular stacks), 24 first-column coefficient checks, 64 three-place weight checks and 192 valuation cancellations. An independent build from the release source ZIP also reproduced the exact 293-page PDF hash using Tectonic 0.17.0, with SOURCE_DATE_EPOCH=1795734000 and FORCE_SOURCE_DATE=1.
