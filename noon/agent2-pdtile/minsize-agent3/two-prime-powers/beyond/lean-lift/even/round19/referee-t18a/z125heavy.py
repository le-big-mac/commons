# ALL 5-trees of three levels whose first level is one of the five heavy structures (all multisets of Z_125 with that
# first level, up to the symmetries that keep the counts).  Exact counts from the definition.  Asserts Lemma C18 (5).
# Usage: z125heavy.py SECONDS
import sys, time, itertools
import numpy as np
from rc import bad_at, signs

def parts_atmost(total, k, largest=None):
    if largest is None: largest = total
    if total == 0: yield (); return
    if k == 0: return
    for first in range(min(largest, total), 0, -1):
        for rest in parts_atmost(total-first, k-1, first): yield (first,)+rest

def trees2(m):
    # all 5-trees of two levels with m leaves: tuple of sub-partitions
    sub = {r: list(parts_atmost(r, 5)) for r in range(1, m+1)}
    out = []
    for top in parts_atmost(m, 5):
        groups = [(r, len(list(g))) for r, g in itertools.groupby(top)]
        choices = [list(itertools.combinations_with_replacement(sub[r], c)) for r, c in groups]
        for ch in itertools.product(*choices): out.append(tuple(sp for c in ch for sp in c))
    return out

HEAVY = {(10, 2, 2, 2, 2): 420, (8, 4, 2, 2, 2): 448, (6, 6, 2, 2, 2): 450, (4, 4, 4, 4, 2): 512, (6, 4, 4, 2, 2): 480}
limit = float(sys.argv[1]); t0 = time.time(); S, zero = signs(18); nz = ~zero
T2 = {m: trees2(m) for m in (2, 4, 6, 8, 10)}
print('5-trees of two levels with 2, 4, 6, 8, 10 leaves:', [len(T2[m]) for m in (2, 4, 6, 8, 10)])
for s, exact in HEAVY.items():
    groups = [(r, len(list(g))) for r, g in itertools.groupby(s)]
    choices = [list(itertools.combinations_with_replacement(T2[r], c)) for r, c in groups]
    total = 1
    for ch in choices: total *= len(ch)
    done = 0; two = 0; mx = 0; stopped = False; vals = {}
    for ch in itertools.product(*choices):
        if time.time()-t0 > limit: stopped = True; break
        B = []; idx_ten = None
        cls = [t for c in ch for t in c]
        for a, tree in enumerate(cls):
            for b, sp in enumerate(tree):
                for c2, r in enumerate(sp): B += [a+5*b+25*c2]*r
        assert len(B) == 18
        b1 = bad_at(B, 5) & nz; b2 = bad_at(B, 25) & nz; b3 = bad_at(B, 125) & nz
        u = 2*int((b1 | b2 | b3).sum()); done += 1; mx = max(mx, u); vals[u] = vals.get(u, 0)+1
        assert 2*int(b1.sum()) == exact, (s, ch)
        if b2.any() or b3.any():
            two += 1
            assert s == (10, 2, 2, 2, 2), (s, ch)
            assert u <= 452, (s, ch, u)
            assert not (b2.any() and b3.any()), (s, ch)
            ten = [k for k in range(18) if B[k] % 5 == 0]; assert len(ten) == 10
            T = np.abs(S[:, ten].sum(axis=1)) == 10
            for a in range(1, 5):
                pr = [k for k in range(18) if B[k] % 5 == a]; assert len(pr) == 2
                T &= S[:, pr].sum(axis=1) == 0
            assert not ((b2 | b3) & ~T).any(), (s, ch)
        else:
            assert u == exact
    print('first level', s, ':', done, 'of', total, 'trees', '(STOPPED by the time limit)' if stopped else '(all)', '; with signings outside sum 0 at a deeper level:', two,
          '; values of the number at the powers of 5 outside sum 0:', sorted(vals.items()))
    if stopped: break
print('asserted for every tree: the first level has exactly its number; a deeper level has signings outside sum 0 only under (10,2,2,2,2), only one deeper level, inside T, at most 452 in all')
print('seconds', round(time.time()-t0))
