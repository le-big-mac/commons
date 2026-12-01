# Referee: the changed numbers of the two remarks, on the least modulus, by going through ALL multisets:
# every multiset of m elements on Z_35 whose classes modulo 7 have the sizes of a given structure of case (C)
# (one full group with single elements, nothing outside).  "Bad at d" depends only on the table of the numbers of
# elements by (class modulo 5, class modulo 7), and is unchanged by permuting the classes modulo 5 (and those modulo
# 7): so the single elements' classes modulo 5 are taken as a partition, every other class of 7 as any vector.
# N' = bad at 5, 7 or 35 and not of sum 0 (exact, rlib); N_5 = bad at 5 and not of sum 0.
# usage: rexh.py STRUCTURE [SAMPLE SEED]      STRUCTURE like 8,1,1,1,1,1,1
import sys, time, random
from itertools import product
import numpy as np
import rlib

_cache = {}
_orig = rlib.sparse
def sparse_cached(r, fac):
    key = (r, tuple(fac))
    if key not in _cache:
        _cache[key] = _orig(r, fac)
    return _cache[key]
rlib.sparse = sparse_cached

def comps(total):
    return [v for v in product(range(total + 1), repeat=5) if sum(v) == total]

def cell(c5, c7):
    return (21 * c5 + 15 * c7) % 35          # = c5 modulo 5, c7 modulo 7

assert all(cell(a, b) % 5 == a and cell(a, b) % 7 == b for a in range(5) for b in range(7))

def measure(A):
    m = len(A)
    sm = rlib.sum_of(m)
    b5 = rlib.bad_at(A, 5)
    n5 = b5[sm[b5] != 0]
    b7 = rlib.bad_at(A, 7)
    b35 = rlib.bad_at(A, 35)
    allb = np.unique(np.concatenate([b5, b7, b35]))
    np_ = allb[sm[allb] != 0]
    return len(np_), len(n5)

if __name__ == "__main__":
    sizes = tuple(int(x) for x in sys.argv[1].split(","))
    sample = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    rng = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
    m = sum(sizes)
    assert len(sizes) == 7 and m in (14, 16)
    big = [s for s in sizes if s > 1]
    ns = sizes.count(1)
    single_parts = [v for v in comps(ns) if all(v[i] >= v[i + 1] for i in range(4))]
    lists = [comps(s) for s in big]
    total = len(single_parts)
    for l in lists:
        total *= len(l)
    t0 = time.time()
    best_empty = (-1, None)
    best_any = (-1, None)
    hist = {}
    done = 0
    def gen_all():
        for sp in single_parts:
            for combo in product(*lists):
                yield sp, combo
    def gen_sample():
        for _ in range(sample):
            yield rng.choice(single_parts), tuple(rng.choice(l) for l in lists)
    for sp, combo in (gen_sample() if sample else gen_all()):
        A = []
        j = 0
        for v in combo:
            for c in range(5):
                A += [cell(c, j)] * v[c]
            j += 1
        for c in range(5):
            for _ in range(sp[c]):
                A.append(cell(c, j))
                j += 1
        assert len(A) == m and j == 7
        k, k5 = measure(A)
        done += 1
        if k5 == 0:
            hist[k] = hist.get(k, 0) + 1
            if k > best_empty[0]:
                best_empty = (k, sorted(A))
        if k > best_any[0]:
            best_any = (k, sorted(A), k5)
    lim = 22 if m == 14 else 96
    print("structure of 7:", sizes, "on Z_35;", ("a sample of %d of" % sample if sample else "ALL"), total, "tables (single elements' classes modulo 5 as a partition); done", done, "seconds %.0f" % (time.time() - t0))
    print("   largest |N'| with N_5 empty:", best_empty, " (here N' = N_7x)")
    print("   values of |N'| with N_5 empty -> number of tables (the five largest):", sorted(hist.items(), reverse=True)[:5])
    print("   largest |N'| of all:", best_any)
    assert best_empty[0] <= lim
