# Exhaustive runs: every multiset of r residues on Z_L (zero allowed or not), all the checks of checks.py.
# usage: run_exh.py L rmin rmax [zero]      (residues 1..L-1, or 0..L-1 with "zero")
import sys, time
from itertools import combinations_with_replacement
from checks import check, Stats

L = int(sys.argv[1])
rmin = int(sys.argv[2])
rmax = int(sys.argv[3])
zero = len(sys.argv) > 4 and sys.argv[4] == "zero"
budget = float(sys.argv[5]) if len(sys.argv) > 5 else 540.0
t0 = time.time()
st = Stats()
res = list(range(0 if zero else 1, L))
done = []
stopped = None
for r in range(rmin, rmax + 1):
    n_r = 0
    for D in combinations_with_replacement(res, r):
        check(L, list(D), st)
        n_r += 1
        if n_r % 2000 == 0 and time.time() - t0 > budget:
            stopped = (r, n_r)
            break
    if stopped:
        break
    done.append((r, n_r))
print("Z_%d, residues %s, sizes complete: %s%s; %.0f s" % (
    L, "0..L-1" if zero else "1..L-1", done, ("; STOPPED in size %d after %d decorations (time)" % stopped) if stopped else "", time.time() - t0))
st.report(sys.stdout)
