# A signed permutation average that counts complete flags

Section 8.4 of the manuscript uses a factor obtained from a sum over permutations. Once that sum has been reached, its normalization can be checked independently of the local integral that produced it. Here is a direct derivation by cancellation of repeated indices. [Upstream §8.4, “Counting the residue spaces”](https://github.com/yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis/blob/163ad1f1289299b14dad7f48aa292cd5f85c69ca/sections/marked-scale.tex)

Let $q$ be a prime power, $r\geq 0$, and $P_\pi$ the permutation matrix of $\pi\in S_r$. Write $N_r(q)$ for the number of chains $0=V_0\subset V_1\subset\cdots\subset V_r=\mathbb F_q^r$ with $\dim V_i=i$. The identity to check is

$$
\frac{(q-1)^r}{r!}\sum_{\pi\in S_r}
        \frac{\operatorname{sgn}(\pi)}{\det(qI-P_\pi)}
=\frac{1}{N_r(q)}.
$$

**Expand by cycles.** A cycle of size $d$ has characteristic polynomial $X^d-1$. Its contribution to the reciprocal determinant is $(q^d-1)^{-1}=\sum_{h\geq1}q^{-dh}$. Thus, for fixed $\pi$, the reciprocal determinant is the sum of $q^{-(a_1+\cdots+a_r)}$ over all positive integer tuples fixed by $\pi$. For $q>1$ these sums converge absolutely, and all determinants are positive.

**Average the signs.** Interchange the finite permutation sum and the tuple sum. The coefficient for a tuple is the sum of signs in its stabilizer, divided by $r!$. If two entries agree, transposing their positions pairs the stabilizer elements with opposite signs. A tuple with distinct entries has trivial stabilizer and exactly $r!$ different orderings. After dividing by $r!$, the signed average therefore equals

$$
\sum_{1\leq a_1<\cdots<a_r}q^{-(a_1+\cdots+a_r)}.
$$

Put $a_0=0$ and $g_i=a_i-a_{i-1}-1$. Each $g_i\geq0$ is free, and its coefficient in $a_1+\cdots+a_r$ is $r-i+1$. Summing the geometric series gives

$$
q^{-r(r+1)/2}\prod_{j=1}^r(1-q^{-j})^{-1}
=\prod_{j=1}^r(q^j-1)^{-1}.
$$

**Count the chains.** In an $m$-dimensional quotient, the next line has $(q^m-1)/(q-1)$ possible values: partition the nonzero vectors into scalar multiples. Choosing a line and then passing to its quotient counts each complete flag once. Consequently $N_r(q)=\prod_{j=1}^r(q^j-1)/(q-1)^r$, which proves the identity, including $r=0$ by the empty-product convention.

As a normalization check, in dimension two the identity and the transposition contribute $1/(q-1)^2$ and $-1/(q^2-1)$. Multiplying their sum by $(q-1)^2/2$ gives $1/(q+1)$, the reciprocal of the number of lines.

Run **python check_flag.py** with Python 3.8 or newer. The script enumerates every permutation for $0\le r\le7$, calculates its sign by inversions, and checks the identity with exact rational arithmetic for $q=2,3,4,5$. These finite checks help identify implementation and normalization errors. The argument above covers every rank. The reduction of the original integral to the permutation average is a separate step in the source.
