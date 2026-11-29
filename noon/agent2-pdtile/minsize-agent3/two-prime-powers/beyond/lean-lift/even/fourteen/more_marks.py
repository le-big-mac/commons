"""agent3, 29 November 2026.  More marks on one hour: for a multiset A on Z_n and k = 2 or 4, the multisets A with k more
elements equal to one of its elements, for each distinct element in turn; exact counts (grow2.count_big)."""
import sys
sys.argv = [sys.argv[0], 'eighteen']
import importlib.util
spec = importlib.util.spec_from_file_location('cb', 'grow2_count.py'); cb = importlib.util.module_from_spec(spec); spec.loader.exec_module(cb)
A14 = [9, 12, 18, 36, 45, 54, 55, 55, 60, 66, 87, 108, 110, 110]
A16 = [15, 15, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114, 128, 128, 133, 133]
for label, A, k, ref in (('sixteen from the fourteen, two more marks', A14, 2, 15174), ('eighteen from the sixteen, two more marks', A16, 2, 57554), ('twenty from the sixteen, four more marks', A16, 4, 218838)):
    res = []
    for h in sorted(set(A)):
        B = sorted(A + [h] * k); res.append((cb.count_big(B, 135), h))
    res.sort(reverse=True); m = len(A) + k
    print('%s: best %d of %d at hour %d (to beat: %d): %s; all: %s' % (label, res[0][0], 2 ** m, res[0][1], ref, 'MORE' if res[0][0] > ref else 'NOT MORE', res), flush=True)
