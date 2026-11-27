# How much does a missing dimension cost?

This note checks one scalar implication needed in the Dirichlet GRH exposition. Its inputs are the simultaneous upper and lower bounds for the same family in the two covolume propositions. Whether the geometric construction actually supplies those bounds is a separate question for reviewers. [Pinned source, Propositions 3.1–3.3](https://github.com/yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis/blob/163ad1f1289299b14dad7f48aa292cd5f85c69ca/sections/opening.tex#L325-L372)

## An inequality that retains the sign

Let $D>0$ and $0<n\le D$. Let $C,\delta\ge0$, $m>0$, and let $H$ and $R$ be real. Suppose

$$
D(H-3C)\le n(H-mR+C)+2\delta .
$$

Write $u=(D-n)/D$ and $I=\delta/D$. Divide by $D$, collect the coefficient of $mR$, and retain the coefficient of $H$ with its sign. This gives exactly

$$
(1-u)mR\le -uH+(4-u)C+2I.
$$

Thus only the negative part $H^-=\max(0,-H)$ can increase the cost of the missing dimensions. In particular,

$$
mR\le\frac{uH^-+(4-u)C+2I}{1-u}.
$$

Division requires $u<1$. If $n=D$, the exact bound reduces to $mR\le4C+2I$. The sign matters even in dimension two: with $D=2,n=1,H=-10,C=\delta=0,m=1$, the initial inequality allows $R=10$. A conclusion $R\le0$ obtained by discarding the entire $H$ term would fail.

## Substitution at the manuscript's scales

Fix the modulus $Q$, the auxiliary prime $d$, and $0<\epsilon<1/100$ while the real argument $x$ grows. Write $L=\log b=x^\epsilon$ and take $C=faL^4$. In the cited comparison, $u\le4/b^2$, $H^-\le b^2x^{99}$, and $I\le5\log(1+b^2)faL^3$, with $f\ge1$ and $a\ge xb$. The first term in the numerator is at most $4x^{99}=o(C)$, the last term is $O(C)$, and the denominator tends to one. Consequently $m\mathcal R\le KfaL^4$ for a fixed positive constant $K$ and all sufficiently large $x$. No absolute-value estimate on $\mathcal R$ follows from this calculation.

For clarity, the smoothed error $R_j(y)$ here uses the weights $\lambda_j(n)=\mathbf1_{n\equiv1\bmod j}\Lambda(n)(1-(n/d))$, the kernel $1/n-1/y$ on $n\le y$, and the logarithmic and constant centering in the upstream definition. To check how the power of $L$ propagates, write $r=|A|/|B|$. Dividing the exact distribution identity by $a|B|$ and using $f=\varphi(Q)|A|$ gives

$$
R_Q(x)\le K\varphi(Q)\,rL^4/m+|R_Q(x_1)|+r|R_1(x_1)|.
$$

The fixed-modulus prime number theorem gives $|R_j(y)|\ll_{j,d,k}(\log y)^{-k}$ for $j=1,Q$ and every fixed $k>0$. At $\log x_1=x^{\epsilon/6}$ take $k\ge18/\epsilon$. The two terms at $x_1$ together are $O(x^{-2})$, since $r\le L=x^\epsilon$. Using $m\ge\sqrt{x}$ yields an eventual one-sided bound by a constant times $x^{-1/2+5\epsilon}+x^{-2}$. The constant and threshold may depend on the fixed data. [Distribution formula](https://github.com/yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis/blob/163ad1f1289299b14dad7f48aa292cd5f85c69ca/sections/opening.tex#L142-L172) · [Fixed-modulus step](https://github.com/yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis/blob/163ad1f1289299b14dad7f48aa292cd5f85c69ca/sections/opening.tex#L436-L491)

Reviewers can test the most consequential dependency by tracing whether the same $H$, $D$, and family enter both inequalities at every required $x$. A mismatch there would invalidate the substitution even if every scalar calculation above is correct.
