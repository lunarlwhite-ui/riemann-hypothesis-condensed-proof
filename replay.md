# Replaying the five Lean targets

On 27 November 2026, a two-worker Windows build of con-ron checked the compact proof export and matched all five targets in the challenge export. It accepted 204,583 solution declarations and 52,173 challenge declarations, with process exit code 0. This establishes a result about the formal objects identified below. Equivalence of an English proof step to its formal counterpart requires separate mathematical review. [Local checker transcript](con-ron.log) · [Pinned Lean source](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207)

## Inputs

Download each compressed file and decompress it with Zstandard. Check the SHA-256 of each **uncompressed** file before running the comparison. [MIT verification page](https://math.mit.edu/~drew/shortgrh/) · [Publisher's checksums](https://math.mit.edu/~drew/shortgrh/exports.sha256)

| Download | Uncompressed bytes | SHA-256 after decompression |
|---|---:|---|
| [challenge.ndjson.zst](https://math.mit.edu/~drew/shortgrh/challenge.ndjson.zst) | 354,827,875 | 20eb99a04b40f6afe1b44931e7ee82b15208542517dc588ace9634acffc41694 |
| [compact-solution.ndjson.zst](https://math.mit.edu/~drew/shortgrh/compact-solution.ndjson.zst) | 5,172,274,528 | ab7b4223b9bd748a1aa68bdb63afb6d6264121fc834aadba7ba3d3796c32115b |

## Run the comparison

Build con-ron at commit **3f22699b8fd370f97fa9a784f7df7c5decf8e100**. From that checkout, use the command below. The recorded Windows build used Rust/Cargo 1.100.0, MSVC and a populated dependency cache, which allowed the additional Cargo flag **--offline**. [Checker source at the tested commit](https://github.com/leanprover/con-ron/tree/3f22699b8fd370f97fa9a784f7df7c5decf8e100)

~~~sh
cargo build --locked --release -j 1 -p con-ron --bin con-ron
~~~

On Windows, put the resulting executable alongside the two decompressed files and run in PowerShell:

~~~powershell
Get-FileHash -Algorithm SHA256 -LiteralPath 'challenge.ndjson','compact-solution.ndjson'
.\con-ron.exe --verified --jobs=2 --progress=30s --compare challenge.ndjson compact-solution.ndjson
$LASTEXITCODE
~~~

Look for an exit code of 0 and an individual confirmation for each target in the transcript:

- **riemannHypothesis** — Mathlib's Riemann hypothesis.
- **riemannZeta_eq_zero_re** — the real part of each nontrivial zeta zero.
- **LFunction_ne_zero_of_half_lt_re** — Dirichlet L-function nonvanishing in the open half-plane to the right of the critical line, with the principal pole excluded.
- **LFunction_eq_zero_re** — the real part of a Dirichlet L-function zero in the open critical strip.
- **LFunction_eq_zero_re_of_isPrimitive** — the corresponding statement for primitive characters.

## Observed resources

The checker ran for **501.7 seconds**, excluding decompression and hashing. Its peak Windows working set was **3.646 GiB** and its peak process commit was **4.927 GiB**. System-wide available commit started at 8.49 GiB and reached an observed minimum of 1.14 GiB. Other processes contribute to that system-wide figure. [Independent MIT comparison on the same exports](https://math.mit.edu/~drew/shortgrh/compact-standalone-con-ron-compare.log)
