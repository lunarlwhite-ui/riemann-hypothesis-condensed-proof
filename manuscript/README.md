# Dirichlet GRH — 293-page condensed edition

[Read the 293-page manuscript (PDF)](dirichlet-grh-293.pdf) · [LaTeX entry point](main.tex) · [Section sources](sections/)

This is an independently edited English exposition of the argument for the generalized Riemann hypothesis for Dirichlet L-functions. It treats characters of every modulus, including the Riemann zeta function at modulus one. The PDF retains the upstream 11-point AMS layout and Letter paper size.

## Attribution and scope

Levent Alpöge and Claude developed the underlying proof. Kaiwen Jin wrote the 322-page natural-language exposition. This edition was prepared with OpenAI Codex from Jin's manuscript at commit **163ad1f1289299b14dad7f48aa292cd5f85c69ca**. It shortens arguments throughout the body and appendices and is offered for mathematical review. [Original manuscript and authorship](https://github.com/yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis/tree/163ad1f1289299b14dad7f48aa292cd5f85c69ca)

Among the changes are a tighter intermediate bound in §3.2, a cycle-index computation of the full flag count in §8.4, and a local-duality argument in Appendix E.2. The source Lean development is pinned to **72fead102f663d5c7a407964a13dc0cf9d977207**. The published kernel checks cover the formal proof objects. The rewritten English arguments still require independent review. [Lean source](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207) · [Verification record](https://math.mit.edu/~drew/shortgrh/)

**Known erratum, §11.11.** In [comparison-forms.tex, line 349](sections/comparison-forms.tex#L349), the two transport matrices have different sizes. Take the determinant of each before multiplying the resulting scalars. The release preserves the fingerprinted edition so this issue can be cited at a stable line. [Upstream report and proposed correction](https://github.com/yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis/issues/4)

## License and attribution

The 293-page PDF and its editable LaTeX and BibTeX sources in this directory are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may share and adapt this edition, including commercially. Give appropriate credit, link to the license, and indicate changes. [Full license text](LICENSE.txt)

Suggested credit: *A Proof of the Generalized Riemann Hypothesis for Dirichlet L-Functions*, 293-page condensed edition. Underlying proof by Levent Alpöge and Claude; English exposition by Kaiwen Jin; independent revision prepared with OpenAI Codex. [Published edition](https://github.com/lunarlwhite-ui/dirichlet-grh-293-review/releases/tag/293p-v1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## Build

From the directory containing **main.tex**, with Tectonic 0.17.0 and its TeX resources available, run

~~~sh
tectonic --untrusted main.tex
pdfinfo main.pdf
~~~

The output is **main.pdf**, 293 pages. The SHA-256 of the distributed **dirichlet-grh-293.pdf** is **f23c93162130fbc8c0ad94be04de036234a5936304a93b0f4d57452c24251587**. Rebuilding with different PDF metadata can change the file hash.
