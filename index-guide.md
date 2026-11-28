# Reading the revision index

[review-index.tsv](review-index.tsv) identifies the source of the 299-page edition and maps the edited locations onto Kaiwen Jin's public 322-page text. The index covers the 28 files under `sections/`, the entry point `main.tex`, and `references.bib`. There are 367 changed blocks across 29 files. The bibliography has identical contents in both editions. The upstream reference is commit [163ad1f1289299b14dad7f48aa292cd5f85c69ca](https://github.com/yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis/tree/163ad1f1289299b14dad7f48aa292cd5f85c69ca).

Each row contains one repository-relative path, the two whole-file SHA-256 hashes, and a pair of line intervals for each edition. Intervals are **zero-based and half-open**. For example, `[19, 22)` covers lines 20 through 22 as numbered by GitHub. An interval `[19, 19)` is empty at the boundary after line 19. An insertion has an empty upstream interval, a deletion an empty revision interval. All four interval cells contain a dash on the single row for the unchanged bibliography.

## Reproducing the comparison

Use the exact source bytes. Convert CRLF and lone CR to LF, preserve every other byte and retain the presence or absence of a final newline. The following Python standard-library functions produce the whole-file hashes and the changed ranges in table order. Supply the upstream file as `a` and the corresponding revision file as `b`.

~~~python
from difflib import SequenceMatcher
from hashlib import sha256

def normalize(raw):
    return raw.replace(b"\r\n", b"\n").replace(b"\r", b"\n")

def compare(a, b):
    a, b = normalize(a), normalize(b)
    x, y = a.splitlines(keepends=True), b.splitlines(keepends=True)
    blocks = [(i, j, k, l) for tag, i, j, k, l
              in SequenceMatcher(None, x, y, autojunk=False).get_opcodes()
              if tag != "equal"]
    return sha256(a).hexdigest(), sha256(b).hexdigest(), blocks
~~~

The upstream normalized inputs were checked against the Git blobs at the pinned commit. For both local source sets, substituting the recorded ranges in each direction reproduced every normalized file byte for byte. Use the [299-page source files](manuscript/) to verify the revised hashes and compare the wording at each listed interval.

## PDF fingerprints

These SHA-256 hashes cover the complete PDF bytes without normalization. A typesetting run with different metadata can produce a different PDF hash.

| PDF | Pages | SHA-256 |
|---|---:|---|
| [Upstream manuscript](https://github.com/yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis/blob/163ad1f1289299b14dad7f48aa292cd5f85c69ca/proof-of-GRH.pdf) | 322 | `f9e9f3aba9486d1ace2c5a073c4abe9d47f443ac36bf74e55f26ef986ba7b546` |
| [293-page revision, corrected §11.11](manuscript/dirichlet-grh-293.pdf) | 293 | `0d2c392e0d8b5ca3685e2c38ae552f14afca1c737df177c901322fd6fe49965a` |
| [294-page candidate](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/blob/0caf71b78ab77ad85871efa640b6a6a35c9a2c29/manuscript/dirichlet-grh.pdf) | 294 | 0f47b71ae08bbcd85296b91970053bc0fa11bab1670ee50685eefc629d2d5faf |
| [299-page English revision](manuscript/dirichlet-grh.pdf) | 299 | 6edaac658077ffe4a8a3be8377dbdf935d7922d6e9427f59b9fa02b882d73870 |

The [pre-correction PDF](https://github.com/lunarlwhite-ui/riemann-hypothesis-condensed-proof/blob/e1bcb4b322f5c32f56410faa51454d2e5b6eae36/manuscript/dirichlet-grh-293.pdf) at commit e1bcb4b has SHA-256 f23c93162130fbc8c0ad94be04de036234a5936304a93b0f4d57452c24251587. Only the section source for §11.11 changed between these two manuscript versions. [Correction and proof check](section11-correction.md)
