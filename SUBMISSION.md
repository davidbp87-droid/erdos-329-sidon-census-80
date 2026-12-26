Subject: PARTIAL result on Erdős Problem #329 — exact Sidon-subset census by cardinality, n ≤ 80

> **Correction / citation update (2026-12-26).** The by-cardinality breakdown was already in OEIS A381476 through n=60, and the totals through n=80 in OEIS A143823 (submission t9fowf). Only the breakdown for 61≤n≤80 may be new. Any broader novelty wording below is withdrawn. This correction supersedes any contrary novelty, priority, sharpness or wording claim anywhere below in this package. Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes. AI disclosure: prepared with Muse Spark 1.3; David Balsa did not personally check this work. No peer review. Finite partial result only — not a complete solution and not prize-eligible.


Hello,

I am submitting a finite partial result on Erdős Problem #329 (limsup
density of Sidon sets, known to lie in [1/√2, 1]). The problem remains
open; this is not a solution and no prize is claimed.

Result: for every 0 ≤ n ≤ 80, the exact number of Sidon subsets of
{1,…,n} broken down by cardinality, with maximum size. At n = 80: total
1,698,507,703 subsets, maximum size 11 (first reached at n = 73), counts
by size k=0..11: 1, 80, 3160, 80600, 1424734, 17159352, 128782790,
505306836, 768188920, 269519068, 8040188, 1974. Totals reproduce OEIS
A143823 for n ≤ 41; the by-cardinality distribution was not found in OEIS
A143823/A143824 (b-files/Links checked 2026-12-25; A143823 totals are
stated to reach n = 100, so totals alone are not claimed as new).

Repository: https://github.com/davidbp87-droid/erdos-329-sidon-census-80

Method and verification: backtracking with difference-set bitmasks,
tallied by (maximum element, cardinality), nice -n 10; independent second
implementation (decreasing order, pairwise-sums bitmask) recounts n = 80
exactly; Python verifier brute-forces n ≤ 22, checks OEIS totals and
internal consistency, and rejects three mutated negative controls;
clean-copy run.sh passes.

Caveat on novelty/untouched status: searches on 2026-12-25 found no Erdős
Problem a Day submission, no December-2026 Zenodo/DataCite deposit and no
working report for #329. However, the classical 1/√2 lower bound and the
Erdős–Turán upper bound were formalised in Lean by others in December
2026, so the problem is not untouched in the broader sense; the limsup
constant remains open.

Result class: PARTIAL (finite census).

Consent to publish: yes.
AI disclosure: produced with Muse Spark 1.3 (Meta) under my direction; I did
not personally check the mathematics. Not peer reviewed.

David Balsa <davidbp87@gmail.com>
