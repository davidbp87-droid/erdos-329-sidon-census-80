#!/usr/bin/env python3
"""Adversarial verifier for census329_80.csv.

- Brute force over all subsets for n<=22, compare full rows.
- Totals for n<=41 compared with OEIS A143823 published terms.
- Internal consistency: totals = sum of by-size counts, monotone in n,
  max_size nondecreasing, count of size-0 =1, size-1 = n, size-2 = C(n,2).
- Negative controls: mutated copies must be rejected.
"""
import itertools, sys

OEIS_A143823 = [1,2,4,7,13,22,36,57,91,140,216,317,463,668,962,1359,1919,
 2666,3694,5035,6845,9188,12366,16417,21787,28708,37722,49083,63921,82640,
 106722,136675,174895,222558,283108,357727,451575,567536,712856,890405,
 1112081,1382416,1717540]  # n=0..41

def parse(path):
    rows = []
    for r in open(path).read().strip().splitlines()[1:]:
        rows.append([int(x) for x in r.split(",")])
    return rows

def brute(n):
    cnt = {}
    for mask in range(1 << n):
        S = [i + 1 for i in range(n) if mask >> i & 1]
        diffs = [S[j] - S[i] for i in range(len(S)) for j in range(i + 1, len(S))]
        if len(diffs) == len(set(diffs)):
            cnt[len(S)] = cnt.get(len(S), 0) + 1
    mx = max(cnt)
    return [n, sum(cnt.values()), mx] + [cnt.get(k, 0) for k in range(mx + 1)]

def check(path):
    rows = parse(path)
    assert [r[0] for r in rows] == list(range(81)), "n range 0..80"
    for r in rows:
        n, tot, mx, byk = r[0], r[1], r[2], r[3:]
        assert tot == sum(byk), (n, "total")
        assert len(byk) == mx + 1 and byk[-1] > 0, (n, "max")
        assert byk[0] == 1, (n, "empty")
        if n >= 1:
            assert byk[1] == n, (n, "singletons")
        if n >= 2:
            assert byk[2] == n * (n - 1) // 2, (n, "pairs")
    assert all(rows[i][1] < rows[i+1][1] for i in range(80)), "totals increase"
    assert all(rows[i][2] <= rows[i+1][2] for i in range(80)), "max monotone"
    for n, tot in enumerate(OEIS_A143823):
        assert rows[n][1] == tot, (n, rows[n][1], tot)
    for n in range(23):
        assert rows[n] == brute(n), (n, rows[n], brute(n))
    return True

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "census329_80.csv"
    check(path)
    print("verify329: PASS")
    import tempfile, os
    lines = open(path).read().splitlines()
    muts = []
    l = lines[:]; p = l[50].split(","); p[1] = str(int(p[1]) + 1); l[50] = ",".join(p)
    muts.append(("total+1", "\n".join(l)))
    l = lines[:]; p = l[80].split(","); p[-1] = str(int(p[-1]) + 1); l[80] = ",".join(p)
    muts.append(("lastcount+1", "\n".join(l)))
    l = lines[:]; p = l[10].split(","); p[1] = str(int(p[1]) + 1); l[10] = ",".join(p)
    muts.append(("oeis-row", "\n".join(l)))
    for name, mut in muts:
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write(mut); tmp = f.name
        try:
            check(tmp)
            print(f"verify329: NEGATIVE CONTROL FAILED ({name} accepted)")
            sys.exit(1)
        except AssertionError:
            print(f"verify329: negative control {name} correctly rejected")
        finally:
            os.unlink(tmp)
    print("verify329: ALL PASS")
