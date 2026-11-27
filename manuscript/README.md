# Dirichlet GRH — 294-page condensed edition

The repository PDF is **dirichlet-grh.pdf** · [LaTeX entry point](main.tex) · [Section sources](sections/)

This is an independently edited English exposition of the argument for the generalized Riemann hypothesis for Dirichlet L-functions. It treats characters of every modulus, including the Riemann zeta function at modulus one. The PDF retains the upstream 11-point AMS layout and Letter paper size.

## Attribution and scope

Levent Alpöge and Claude developed the underlying proof. Kaiwen Jin wrote the 322-page natural-language exposition. This edition was prepared with OpenAI Codex from Jin's manuscript at commit **163ad1f1289299b14dad7f48aa292cd5f85c69ca**. It shortens arguments throughout the body and appendices and is offered for mathematical review. [Original manuscript and authorship](https://github.com/yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis/tree/163ad1f1289299b14dad7f48aa292cd5f85c69ca)

Among the changes are a tighter intermediate bound in §3.2, a cycle-index computation of the full flag count in §8.4, and a local-duality argument in Appendix E.2. The source Lean development is pinned to **72fead102f663d5c7a407964a13dc0cf9d977207**. The published kernel checks cover the formal proof objects. The rewritten English arguments still require independent review. [Lean source](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207) · [Verification record](https://math.mit.edu/~drew/shortgrh/)

**Revision 3, November 28, 2026.** Sections 9.2 and 11.15 now spell out the split-prime relation and the ambient-adjoint descent. The audit also documents corrections to integral bounds and local hypotheses. Every page and numbered statement has an individual review record. Some alternate English derivations remain dependent on a formal bridge. [Public project](https://github.com/lunarlwhite-ui/dirichlet-grh-293-review)

## License and attribution

The 294-page PDF and its editable LaTeX and BibTeX sources in this directory are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may share and adapt this edition, including commercially. Give appropriate credit, link to the license, and indicate changes. [Full license text](LICENSE.txt)

Suggested credit: *A Proof of the Generalized Riemann Hypothesis for Dirichlet L-Functions*, 294-page condensed edition. Underlying proof by Levent Alpöge and Claude; English exposition by Kaiwen Jin; independent revision prepared with OpenAI Codex. [Project page](https://github.com/lunarlwhite-ui/dirichlet-grh-293-review) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## Build

From the directory containing **main.tex**, with Tectonic 0.17.0 and its TeX resources available, run

~~~sh
SOURCE_DATE_EPOCH=1795820400 FORCE_SOURCE_DATE=1 tectonic --untrusted main.tex
pdfinfo main.pdf
~~~

The output is **main.pdf**, 294 pages. The SHA-256 of the distributed **dirichlet-grh.pdf** is **0f47b71ae08bbcd85296b91970053bc0fa11bab1670ee50685eefc629d2d5faf**. Rebuilding with different PDF metadata can change the file hash.

For a deterministic PowerShell build, set the environment before running Tectonic.

~~~powershell
$env:SOURCE_DATE_EPOCH='1795820400'
$env:FORCE_SOURCE_DATE='1'
tectonic --untrusted main.tex
~~~
