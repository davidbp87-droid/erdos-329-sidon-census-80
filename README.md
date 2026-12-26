# Erdős Problem #329 — exact Sidon-subset census by cardinality, n ≤ 80 (PARTIAL, finite)

> **Correction / citation update (2026-12-26).** The by-cardinality breakdown was already in OEIS A381476 through n=60, and the totals through n=80 in OEIS A143823 (submission t9fowf). Only the breakdown for 61≤n≤80 may be new. Any broader novelty wording below is withdrawn. This correction supersedes any contrary novelty, priority, sharpness or wording claim anywhere below in this package. Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes. AI disclosure: prepared with Muse Spark 1.3; David Balsa did not personally check this work. No peer review. Finite partial result only — not a complete solution and not prize-eligible.


**Status: finite partial result only. Erdős Problem #329 remains open; nothing
here determines the limsup constant, and no prize is claimed (none is listed
for #329).**

## Problem

Let $A\subseteq\mathbb{N}$ be a Sidon set (all pairwise sums $a+b$, $a\le b$,
distinct; equivalently all positive differences distinct). How large can
$\limsup_{N\to\infty} |A\cap\{1,\dots,N\}|/N^{1/2}$ be?
(erdosproblems.com/329.) Erdős showed $1/2$ is attainable, Krückeberg (1961)
improved this to $1/\sqrt2$, and Erdős–Turán (1941) proved the limsup is
always $\le 1$. The value in $[1/\sqrt2,1]$ is open.

## Result (exact, finite)

`census329_80.csv` gives, for **every** $0\le n\le 80$, the exact number of
Sidon subsets of $\{1,\dots,n\}$ **broken down by cardinality**, plus the
maximum size. Headline row ($n=80$):

- total Sidon subsets: **1,698,507,703**
- maximum size: **11** (first reached at $n=73$; 1,974 subsets of size 11 at $n=80$)
- counts by size $k=0..11$: 1, 80, 3160, 80600, 1424734, 17159352,
  128782790, 505306836, 768188920, 269519068, 8040188, 1974

The totals reproduce OEIS A143823 for $n\le 41$ (checked in `verify329.py`);
the by-cardinality distribution and the rows $42\le n\le 80$ as a single
table were not found in OEIS A143823/A143824 (pages and b-file links checked
2026-12-25; A143823's b-file is stated to reach $n=100$ for totals only, so
totals in that range are not claimed as new — the distribution is the data
offered here, with the dated-search caveat below).

## Honest scope / "untouched" caveat

This front was chosen from #200–500 excluding problems already in our
`publish-*` set. Searches on 2026-12-25 found **no Erdős Problem a Day
submission, no December-2026 Zenodo/DataCite deposit, and no working report
for #329**. It is **not** untouched in a broader sense: in December 2026
others formalised the classical $1/\sqrt2$ lower bound (Krückeberg) and the
Erdős–Turán upper bound in Lean. Those are reproductions of known results;
the limsup constant itself remains open. This package therefore meets the
"no submission / no Zenodo Dec-2026 / no working report" criteria only
literally, and says so.

## Method

`census329.c`: backtracking in increasing order, difference set as two
64-bit masks, tallied by (maximum element, cardinality); cumulative sums
over the maximum give every $n\le80$ in one run. Run with `nice -n 10`
(user time 2m44s under heavy machine contention).

## Verification (adversarial)

- `verify329b.c` — independent second implementation (decreasing order,
  pairwise-sums bitmask) recounts $n=80$; see `verify329b_80.log`.
- `verify329.py` — brute force over all subsets for $n\le22$; totals vs
  OEIS A143823 ($n\le41$); internal consistency (empty/singleton/pair
  counts, monotonicity); three negative controls (mutated totals/counts
  must be rejected).
- Clean-copy test: `run.sh` rebuilds from source in a fresh directory,
  reruns $n=60$, and checks the row against the shipped CSV.

## Reproduce

```sh
gcc -O3 -march=native -o census329 census329.c
nice -n 10 ./census329 80 > census329_80.csv
gcc -O3 -march=native -o verify329b verify329b.c
nice -n 10 ./verify329b 80
python3 verify329.py census329_80.csv
```

## Disclosure

Produced with AI assistance (Muse Spark 1.3, Meta) under the direction of
David Balsa, who did not personally check the mathematics. Not peer
reviewed. Consent to publish: yes.
