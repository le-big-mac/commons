# Exhaustive: every multiset of EIGHT PAIRS (each element twice) on Z_105 with 3-split (6,6,4) (three pairs in K,
# three in K', two in D), with all five classes modulo 5 occupied and all seven classes modulo 7 occupied.
# On Z_105 the numbers of bad signings do not change when the classes modulo 5 (or modulo 7) are permuted among
# themselves: for a divisor d with 5 | d, (F1) at the one level of 5 asks for five equal slices at a root of order d/5,
# and the slices depend on the residues modulo 21 only; likewise for 7.  So a multiset is given by the rows of the
# eight pairs, a partition of the pairs into five blocks and a partition into seven blocks (one block of two pairs).
# Exact counts by rfcore; assertions as in exh15all.py.
import sys, time, itertools
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t16b')
import rfcore as rc

t0 = time.time()
def partitions_into(k, items):
    """set partitions of range(items) into exactly k blocks, as restricted growth strings"""
    def rec(i, cur, used):
        if i == items:
            if used == k: yield tuple(cur)
            return
        if used + (items - i) < k: return
        for b in range(min(used + 1, k)):
            cur.append(b)
            yield from rec(i + 1, cur, max(used, b + 1))
            cur.pop()
    yield from rec(0, [], 0)
P5 = list(partitions_into(5, 8))
assert len(P5) == 1050
rows = [0, 0, 0, 1, 1, 1, 2, 2]
ROWRES = (1, 2, 0)
def crt3(a, b, c):
    return next(x for x in range(105) if x % 3 == a and x % 5 == b and x % 7 == c)
TAB = {(a, b, c): crt3(a, b, c) for a in range(3) for b in range(5) for c in range(7)}
# symmetries: permutations of the pairs inside K, inside K', inside D, and the exchange K <-> K'
perms = []
for a in itertools.permutations(range(3)):
    for b in itertools.permutations(range(3, 6)):
        for c in itertools.permutations(range(6, 8)):
            perms.append(list(a) + list(b) + list(c))
            perms.append(list(b) + list(a) + list(c))
def canon(p5, pair7):
    best = None
    for pm in perms:
        q = [p5[pm[i]] for i in range(8)]
        ren = {}; q = tuple(ren.setdefault(x, len(ren)) for x in q)
        inv = [0] * 8
        for i in range(8): inv[pm[i]] = i
        pr = tuple(sorted((inv[pair7[0]], inv[pair7[1]])))
        key = (q, pr)
        if best is None or key < best: best = key
    return best
seen = set(); todo = []
for p5 in P5:
    for pair7 in itertools.combinations(range(8), 2):
        key = canon(p5, pair7)
        if key not in seen:
            seen.add(key); todo.append((p5, pair7))
print('partitions into five blocks x pairs of pairs that share a class modulo 7:', len(P5) * 28, '; classes under the symmetries (multisets counted):', len(todo), flush=True)
fails = 0; hist = {}; big = dict(Sp=(-1,), SpNp=(-1,), beyond=(-1,), Np=(-1,))
stat = {}
for p5, pair7 in todo:
    c7 = [0] * 8; nxt = 1
    for i in range(8):
        if i == pair7[0] or i == pair7[1]: c7[i] = 0
        else: c7[i] = nxt; nxt += 1
    B = []
    for i in range(8):
        B += [TAB[(ROWRES[rows[i]], p5[i], c7[i])]] * 2
    R = rc.analyse(B, 105)
    assert R['split'] == (6, 6, 4)
    st = rc.first_live(B, 105, 5)[1]
    st7 = rc.first_live(B, 105, 7)[1]
    assert st7 == (((4, 2, 2, 2, 2, 2, 2),), 0)
    Sp, Np, eq3, bey = R['Sp'], R['Np'], R['eq3'], R['beyond']
    bad = []
    if R['lowT'] != 0: bad.append('Lemma T')
    if eq3 > 1872: bad.append('eq3 > 1872')
    if Sp > 18: bad.append('Sp > 18')
    if Sp + Np > 140: bad.append('Sp + Np > 140')
    if bey > 2348: bad.append('beyond > 2348')
    if st == (((4, 4, 4, 2, 2),), 0) and Sp > 4: bad.append('(2): Sp > 4')
    if st == (((6, 4, 2, 2, 2),), 0) and Sp > 8: bad.append('(3): Sp > 8')
    if Np > 136: bad.append('Np > 136')
    if Np > 128 and st != (((4, 4, 4, 2, 2),), 0): bad.append('Np > 128 elsewhere')
    if Np > 120 and st not in ((((4, 4, 4, 2, 2),), 0), (((6, 4, 2, 2, 2),), 0)): bad.append('Np > 120 elsewhere')
    if R['union4'] != bey: bad.append('cover')
    if bad:
        fails += 1; print('FAILURE', bad, B, R, st, flush=True)
    key = (st[0][0], Sp, Np)
    hist[key] = hist.get(key, 0) + 1
    for nm, val in (('Sp', Sp), ('SpNp', Sp + Np), ('beyond', bey), ('Np', Np)):
        if val > big[nm][0]: big[nm] = (val, list(B))
print('multisets counted:', len(todo), '; failures:', fails)
for nm in big: print('largest', nm, big[nm])
print('number of multisets by (sizes modulo 5, |S\'|, |N\'|):')
for k in sorted(hist): print('  ', k, hist[k])
print('seconds', round(time.time() - t0))
