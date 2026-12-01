"""agent3, 1 December 2026.  The best multisets for twenty-six and twenty-eight elements on Z_280665, carried to
Z_3648645 = 13 * 280665 by hand: for twenty-six the thirteen pairs take the thirteen classes modulo 13, one each; for
twenty-eight the two small pairs (those outside the large class modulo 3) share one class modulo 13 and the twelve
others take the twelve other classes.  Each multiset is counted exactly (exactpairs.count_exact).  usage: thirteen26.py"""
import collections, random
from exactpairs import count_exact
n = 280665; N = n * 13; e_n = 13 * pow(13, -1, n) % N; e_q = n * pow(n, -1, 13) % N
def build(P, R): return sorted((p * e_n + r * e_q) % N for p, r in zip(P, R))
P26 = [35730, 62055, 63424, 77778, 81702, 101331, 138537, 138771, 147990, 167112, 188088, 220889, 231111]
P28 = [13124, 13140, 62055, 70767, 80190, 105003, 123207, 136324, 177318, 195876, 211671, 231102, 247131, 269733]
rng = random.Random(5)
for name, P in (('twenty-six', P26), ('twenty-eight', P28)):
    base, _ = count_exact(P, n); big = collections.Counter(p % 3 for p in P).most_common(1)[0][0]; small = [i for i, p in enumerate(P) if p % 3 != big]
    for trial in range(3):
        perm = list(range(len(P))); rng.shuffle(perm) if trial else None
        if len(P) == 13: R = perm
        else:
            others = [i for i in perm if i not in small]; R = [0] * len(P)
            for k, i in enumerate(others): R[i] = k + 1
        B = build(P, R); ex, first = count_exact(B, N)
        print('%s, trial %d: %d on Z_%d (%d more than the %d on Z_%d); first bad at multiples of 13: %s; pairs at %s' % (name, trial, ex, N, ex - base, base, n, ', '.join('%d: %d' % (d, v) for d, v in sorted(first.items()) if d % 13 == 0), B), flush=True)
