"""N24: random multisets of twenty-four elements by families, every clause of Lemmas C24, A24, N24 that has a number ASSERTED
on the exact counts of cnt24.analyse.   usage: test24.py SECONDS SEED FAMILY q1,q2,...
FAMILY = few | heavy | top | single | eleven | nh   (see `gen`)"""
import sys, time, random
from collections import Counter
import cnt24, tab24
from build24 import build
SEC = float(sys.argv[1]); SEED = int(sys.argv[2]); FAM = sys.argv[3]; MODS = [int(x) for x in sys.argv[4].split(',')]
rng = random.Random(SEED); n = 1
for q in MODS: n *= q
HL = sorted(tab24.HEAVYNUM, key=lambda s: -tab24.HEAVYNUM[s][0])
TOP7L = [(4, 4, 4, 4, 4, 2, 2), (6, 4, 4, 4, 2, 2, 2), (6, 6, 4, 2, 2, 2, 2), (8, 4, 4, 2, 2, 2, 2), (10, 4, 2, 2, 2, 2, 2), (8, 6, 2, 2, 2, 2, 2), (12, 2, 2, 2, 2, 2, 2), (7, 7, 2, 2, 2, 2, 2)]
L11 = (4,) + (2,) * 10
EL11 = [L11, (3, 3) + (2,) * 9, (14,) + (1,) * 10, (12, 3) + (1,) * 9, (6, 3, 3, 3, 3) + (1,) * 6, (9, 6) + (1,) * 9, (7, 8) + (1,) * 9, (10, 5) + (1,) * 9, (10, 3, 3) + (1,) * 8, (7, 6, 3) + (1,) * 8]
EL13 = [(12,) + (1,) * 12, (10, 3) + (1,) * 11, (6, 7) + (1,) * 11, (8, 3, 3) + (1,) * 10, (6, 5, 3) + (1,) * 10, (6, 3, 3, 3) + (1,) * 9]
def prime_of(q):
    for p in (5, 7, 11, 13, 17, 19, 23):
        if q % p == 0: return p
def by_sizes(sizes, p, shuffle):
    """residues modulo p with the class sizes given, largest classes first in the list unless shuffled"""
    sizes = [s for s in sizes if s > 0]; assert sum(sizes) == 24 and len(sizes) <= p, sizes
    cls = rng.sample(range(p), len(sizes)); out = []
    for c, s in zip(cls, sizes): out += [c] * s
    if shuffle: rng.shuffle(out)
    return out
def few(p):
    k = rng.randint(2, min(p, 9)); cl = rng.sample(range(p), k); l = [rng.choice(cl) for _ in range(24)]
    if rng.random() < 0.4: l = [l[t // 2 * 2] for t in range(24)]
    return l
def single(p):
    if p - 1 > 21 or rng.random() > 0.6: return few(p)
    sizes = [24 - (p - 1)] + [1] * (p - 1)
    for _ in range(rng.choice((0, 0, 1, 2, 3))):
        if sizes[0] > 2: sizes[0] -= 1; sizes[rng.randrange(1, p)] += 1
    return by_sizes(sorted(sizes, reverse=True), p, rng.random() < 0.5)
def base(p):
    sh = rng.random() < 0.5
    if FAM == 'few': return few(p)
    if FAM == 'single': return single(p)
    if FAM == 'heavy': return by_sizes(rng.choice(HL), 5, True) if p == 5 else few(p)
    if FAM == 'nh':
        if p == 5: return [0] * 24 if rng.random() < 0.7 else by_sizes(rng.choice([(20, 4), (22, 2), (20, 2, 2), (18, 6), (19, 5), (14, 10), (12, 12)]), 5, False)
        if p == 7: return by_sizes(rng.choice(TOP7L), 7, True) if rng.random() < 0.5 else single(p)
        return by_sizes(L11, 11, True) if p == 11 and rng.random() < 0.5 else single(p)
    if FAM == 'top':
        if p == 5: return by_sizes(rng.choice(HL[:6]), 5, True)
        if p == 7: return by_sizes(rng.choice(TOP7L), 7, True)
        if p == 11 and rng.random() < 0.5: return by_sizes(L11, 11, True)
        return few(p)
    if FAM == 'eleven':
        if p == 5: return by_sizes(rng.choice(HL[:4]), 5, True) if rng.random() < 0.5 else few(5)
        if p == 7: return by_sizes(rng.choice(TOP7L), 7, sh)
        if p == 11: return by_sizes(rng.choice(EL11), 11, sh) if rng.random() < 0.8 else single(11)
        if p == 13: return by_sizes(rng.choice(EL13), 13, sh) if rng.random() < 0.8 else single(13)
        return single(p)
    if FAM == 'aligned':
        if p == 5: return few(5)
        if p == 7: return by_sizes(rng.choice(TOP7L[:7]), 7, False)
        if p in (11, 13):
            k = rng.choice((6, 6, 7, 8)) if p == 11 else rng.choice((9, 10, 11, 12)); parts = [2] * (p - k)
            for _ in range(24 - k - 2 * (p - k)): parts[rng.randrange(p - k)] += 1
            cls = rng.sample(range(p), p); rest = []
            for c, u in zip(cls[k:], parts): rest += [c] * u
            rng.shuffle(rest); return cls[:k] + rest
        return few(p)
    raise SystemExit('family?')
def gen(q):
    p = prime_of(q); l = base(p); m = p
    while m < q:                         # the next digit: every class is split again, into few classes or into single elements
        mode = {}; new = []
        for r in l:
            if r not in mode:
                u = rng.random()
                mode[r] = [0] if u < 0.35 else (rng.sample(range(p), rng.randint(2, min(p, 5))) if u < 0.7 else 'all')
            if mode[r] == 'all':
                mode.setdefault(('used', r), rng.sample(range(p), p)); us = mode[('used', r)]
                d = us.pop() if us else rng.randrange(p)
            else: d = rng.choice(mode[r])
            new.append(r + m * d)
        if FAM in ('nh', 'heavy', 'top') and p == 5 and rng.random() < 0.6:      # even sizes at the next digit: pairs of elements go together
            cl = {}
            for t, r in enumerate(l): cl.setdefault(r, []).append(t)
            for r, ts in cl.items():
                ds = rng.sample(range(p), rng.choice((1, 5, 5)))
                for j, t in enumerate(ts): new[t] = r + m * ds[(j // 2) % len(ds)] if len(ds) == 5 else r + m * ds[0]
        l = new; m *= p
    return l
def one_full_group(B, p):
    """B is one full group at a level of p: its sizes (sorted, largest first); else None"""
    i = 1
    while n % p ** i == 0:
        c = Counter(b % p ** i for b in B)
        if len(c) > 1: return tuple(sorted(c.values(), reverse=True)) if len(c) == p else None
        i += 1
    return None
NHB = tab24.NHBOUND
def check(B, res):
    np_, a = res['Nprime'], res['a']; g = lambda k: res.get(k, 0)
    assert np_ <= 30928 and a <= 2056, ('top', B)
    s5 = one_full_group(B, 5) if n % 5 == 0 else None; s7 = one_full_group(B, 7) if n % 7 == 0 else None; s11 = one_full_group(B, 11) if n % 11 == 0 else None
    hv = s5 is not None and all(r % 2 == 0 for r in s5)
    if a > 2054: assert s7 == (4, 4, 4, 4, 4, 2, 2) and s11 == L11, ('2056', B)
    if np_ > 30926: assert s5 == (6, 6, 4, 4, 4) and s7 == (4, 4, 4, 4, 4, 2, 2) and s11 == L11, ('30928', B)
    assert g('N5') <= 28872 and (g('N5') <= tab24.SECOND5 or hv), ('N5', B)
    if hv:
        pu, T, T2 = tab24.HEAVYNUM[s5]
        assert pu <= res['pure5'] <= pu + T and np_ <= pu + T + T2 + 2056, ('heavy', s5, B)
        if T == 0: assert np_ == pu + a, ('heavy, no class of ten', s5, B)
    else: assert np_ <= NHB, ('not heavy', B)
    assert g('N7') <= tab24.M7 and g('N11') <= tab24.M11 and g('N13') <= tab24.M13 and g('N17') <= tab24.M17 and g('N19') <= tab24.M19 and g('N23') == 0, ('Nq', B)
    assert g('a7') <= 2048 and g('a11') <= tab24.AM11 and g('a13') <= tab24.AM13 and g('a17') <= tab24.AM17 and g('a19') <= tab24.AM19, ('aq', B)
    if s7 in TOP7L[:4]: assert a <= res['pure7'] + 8 and res['pure7'] == tab24.T7PURE[((s7,), 0)], ('top lists of 7', B)
    if FAM == 'aligned' and s7 in TOP7L[:4] and n % 11 == 0:
        st11 = cnt24.structure(B, 11, 1); assert len(st11[0]) == 1 and 1 in st11[0][0]
        assert g('a11') == 0 and g('a13') <= 6 and a <= res['pure7'] + 6, ('(E5) under the four full groups', B)
    if n % 7: assert a <= 8, ('prime to 7', B)
    if n % 11: assert a <= 2048, ('prime to 11', B)
    return hv, s5
t0 = time.time(); k = 0; nheavy = 0; mx = {}
def note(key, v):
    if v > mx.get(key, -1): mx[key] = v
while time.time() - t0 < SEC:
    B, _n = build([gen(q) for q in MODS], MODS)
    res, bs = cnt24.analyse(B, n); hv, s5 = check(B, res); k += 1; nheavy += hv
    for key in ('Nprime', 'a', 'pure5', 'pure7', 'N5', 'N7', 'N11', 'N13', 'N17', 'N19', 'a7', 'a11', 'a13', 'a17', 'a19'):
        if key in res: note(key, res[key])
    note(('heavy', s5) if hv else 'not heavy', res['Nprime'])
print('family %s, modulus %d, seed %d, %.0f s: %d multisets of twenty-four elements, %d of them heavy at 5; no assertion failed' % (FAM, n, SEED, time.time() - t0, k, nheavy))
if FAM == 'aligned': print('   in this family 11 is one full group with k = 6, 7 or 8 single elements, which lie in the largest class of 7 when it has room (13: 9 to 12 single elements); asserted in addition: under the four full groups of (A7) no signing of the kind 11, at most 6 of the kind 13, and (a) <= pure7 + 6')
print('largest values met:', {str(a): b for a, b in sorted(mx.items(), key=lambda kv: str(kv[0]))})
