# Referee t23a, second look: exact counts against T23's Propositions D', E', 3' (as revised) and K23's (X1'), (X5).
# The numbers of the statements are typed here from the statements; table2.py recomputes those of D' and (Z13).
import sys, time, random, itertools
from math import comb
import numpy as np
from ex23 import MS
from pred23 import compare3, single_structure
import gen23
from gen23 import build, p_spec, ALL, M, q_standard, FAMS

DPRIME = {frozenset([(3, 5)]): 943374, frozenset([(3, 7)]): 943612, frozenset([(5, 7)]): 943676,
          frozenset([(3, 5), (3, 7)]): 943284, frozenset([(3, 5), (5, 7)]): 943348, frozenset([(3, 7), (5, 7)]): 943586,
          frozenset([(3, 5), (3, 7), (5, 7)]): 943258}

def single_spec(big, level2=False):
    g = ('s', [list(big)] + [[b] for b in ALL if b not in big])
    return ('s', [g]) if level2 else g

def fam_p3(rng):
    """Proposition 3': (i) to (iv), a set Pi of the primes 11, 13, 17, 19 with their conditions (v) to (viii), 23 or not"""
    perm = rng.sample(ALL, M)
    S3 = perm[:2]; S5 = perm[2:6]; S7 = perm[6:12]; y = perm[12]; rest = perm[13:]
    S = {3: sorted(S3), 5: sorted(S5), 7: sorted(S7)}
    Pi = [q for q in (11, 13, 17, 19) if rng.random() < 0.6]
    t = 1 if rng.random() < 0.4 else 0
    sp = {p: p_spec(p, S[p], rng, 2 if rng.random() < 0.1 else 1) for p in (3, 5, 7)}
    T13 = T17 = T19 = None
    if 11 in Pi: sp[11] = single_spec(S3 + S5 + S7 + [y], rng.random() < 0.15)
    if 13 in Pi:
        na = rng.choice([0, 0, 1, 1, 2, 3, 4, 5]); nb = rng.choice([0, 0, 1])
        na = min(na, 5 - nb)
        T13 = S3 + S5 + rng.sample(S7, na) + ([y] if nb else []) + rng.sample(rest, 5 - na - nb)
        sp[13] = single_spec(T13, rng.random() < 0.15)
    if 17 in Pi:
        T17 = S3 + S5 + [rng.choice(S7 + [y] + rest)]
        sp[17] = single_spec(T17)
    if 19 in Pi:
        mode = rng.random()
        if mode < 0.3:
            T19 = S3 + rng.sample([b for b in ALL if b not in S3], 3)
        elif mode < 0.7:
            nh = rng.choice([1, 2, 2, 3, 4, 5])
            T19 = rng.sample(S7 + [y], nh) + rng.sample(S3 + S5 + rest, 5 - nh)
        else:
            T19 = rng.sample(ALL, 5)
        sp[19] = single_spec(T19)
    if t: sp[23] = ('s', [[b] for b in ALL])
    B = build(sp, rng)
    i11, i13, i17, i19 = (11 in Pi), (13 in Pi), (17 in Pi), (19 in Pi)
    a = len(set(T13) & set(S7)) if T13 else 0
    b = int(y in T13) if T13 else 0
    h = len(set(T19) & set(S7 + [y])) if T19 else 0
    s3 = int(set(S3) <= set(T19)) if T19 else 0
    want = (942240 + 3774*i11 + 994*i13 + 76*i17 + 20*i19
            - (i11 and i13)*(4 + 4*b + 2*comb(a+b, 3) + 2*comb(a+b, 2))
            - (i11 and i19)*2*comb(h, 2) - (i17 and i19)*2*s3 + 2*t*(not i11))
    return B, 'p3', dict(want=want, Pi=tuple(Pi), t=t, a=a, b=b, h=h, s3=s3)

def fam_ep(rng):
    """Proposition E': pairwise disjoint, (v) holds (|Z°_11| = 3774), (vi) does not"""
    perm = rng.sample(ALL, M)
    S3 = perm[:2]; S5 = perm[2:6]; S7 = perm[6:12]; y = perm[12]; rest = perm[13:]
    S = {3: sorted(S3), 5: sorted(S5), 7: sorted(S7)}
    sp = {p: p_spec(p, S[p], rng) for p in (3, 5, 7)}
    sp[11] = single_spec(S3 + S5 + S7 + [y])
    kind = rng.choice(['none', '3,7', '3,7', '3only', 'e2', 'e2', 'rand', '9+3', '3,5 short'])
    if kind == '3,7':
        sp[13] = single_spec(S3 + S7 + rng.sample(S5 + [y] + rest, 3))
    elif kind == '3only':
        sp[13] = single_spec(S3 + rng.sample(rest + [y] + S7[:3] + S5[:2], 9))
    elif kind == 'e2':
        # 13: ((10,2,1^11); 0), class of two S_3, class of ten = the ten single elements of 11
        sp[13] = ('s', [list(rest), list(S3)] + [[b] for b in S5 + S7 + [y]])
    elif kind == 'rand':
        sp[13] = q_standard(13, S, rng)
    elif kind == '9+3':
        big = S3 + S5 + rng.sample(S7 + [y] + rest, 3)           # nine elements with S_3, S_5; then (9,3,1^11)
        others = [b for b in ALL if b not in big]
        sp[13] = ('s', [big, others[:3]] + [[b] for b in others[3:]])
    elif kind == '3,5 short':
        big = S3 + S5 + rng.sample(S7 + [y] + rest, 4)          # ten elements with S_3, S_5; then (10,2,1^11)
        others = [b for b in ALL if b not in big]
        sp[13] = ('s', [big, others[:2]] + [[b] for b in others[2:]])
    if rng.random() < 0.8: sp[17] = single_spec(S3 + S5 + [rng.choice(S7 + [y] + rest)])
    if rng.random() < 0.8: sp[19] = single_spec(rng.sample(ALL, 5))
    if rng.random() < 0.3: sp[23] = ('s', [[b] for b in ALL])
    return build(sp, rng), 'ep:' + kind, {}

def fam_dp(rng):
    """Proposition D': S_3, S_5, S_7 not pairwise disjoint, large classes holding them"""
    perm = rng.sample(ALL, M)
    kind = rng.choice(['57', '57', '57', '37', '37', '35', '35', 'mix'])
    S3 = perm[:2]
    if kind == '57':
        s = rng.choice([1, 1, 1, 2, 3, 4]); S5 = perm[2:6]; S7 = S5[:s] + perm[6:12 - s]
    elif kind == '37':
        s = rng.choice([1, 1, 2]); S5 = perm[2:6]; S7 = S3[:s] + perm[6:12 - s]
    elif kind == '35':
        s = rng.choice([1, 1, 2]); S5 = S3[:s] + perm[2:6 - s]; S7 = perm[6:12]
    else:
        S5 = rng.sample(perm[:9], 4); S7 = rng.sample(perm[:12], 6)
    S = {3: sorted(S3), 5: sorted(S5), 7: sorted(S7)}
    meet = frozenset(pr for pr in ((3, 5), (3, 7), (5, 7)) if set(S[pr[0]]) & set(S[pr[1]]))
    if not meet: raise AssertionError('disjoint')
    U = sorted(set(S3) | set(S5) | set(S7))
    others = [b for b in ALL if b not in U]; rng.shuffle(others)
    sp = {p: p_spec(p, S[p], rng) for p in (3, 5, 7)}
    r = rng.random()
    if r < 0.85: sp[11] = single_spec(U + others[:13 - len(U)])
    elif r < 0.95: sp[11] = q_standard(11, S, rng)
    r = rng.random()
    if r < 0.6 and len(U) <= 11:
        o2 = rng.sample(others, 11 - len(U)); sp[13] = single_spec(U + o2)
    elif r < 0.8:
        U2 = sorted(set(S3) | set(S5)); o2 = rng.sample([b for b in ALL if b not in U2], 11 - len(U2)); sp[13] = single_spec(U2 + o2)
    elif r < 0.9:
        sp[13] = q_standard(13, S, rng)
    r = rng.random()
    cands = [sorted(set(S3) | set(S5)), sorted(set(S3) | set(S7)), sorted(set(S5) | set(S7))]
    cands = [c for c in cands if len(c) <= 7]
    if r < 0.8 and cands:
        c = rng.choice(cands); sp[17] = single_spec(c + rng.sample([b for b in ALL if b not in c], 7 - len(c)))
    if rng.random() < 0.8: sp[19] = single_spec(rng.sample(ALL, 5))
    if rng.random() < 0.35: sp[23] = ('s', [[b] for b in ALL])
    return build(sp, rng), 'dp:' + kind, dict(meet=meet)

NEW = {'p3': fam_p3, 'ep': fam_ep, 'dp': fam_dp}

def main():
    fam = sys.argv[1]; seed = int(sys.argv[2]); limit = float(sys.argv[3])
    rng = random.Random(seed*7919 + sum(map(ord, fam)))
    t0 = time.time(); n = 0; nf = 0; no = 0; nn = 0; kinds = {}; skipped = 0; exs = {}; best = {}; counts = {}; notes = {}
    old = fam in FAMS
    if fam == 'edeep': gen23.DEEP13 = True; fam = 'e'; old = True
    while time.time() - t0 < limit:
        try:
            if old:
                B, kind = FAMS[fam](rng); par = {}
            else:
                B, kind, par = NEW[fam](rng)
        except AssertionError:
            skipped += 1; continue
        if any(single_structure(B, p) is None for p in (3, 5, 7)): skipped += 1; continue
        D, X, fails, other, ex = compare3(B)
        n += 1; kinds[kind] = kinds.get(kind, 0) + 1
        nb = len(X['Bad'])
        for x in D['notes']: notes[x] = notes.get(x, 0) + 1
        for k, v in ex.items():
            if v: exs[k] = exs.get(k, 0) + 1
        new = []
        if fam == 'p3':
            if nb != par['want']: new.append("Proposition 3': exact %d, formula %d, %s" % (nb, par['want'], par))
            key = (len(par['Pi']), par['t']); counts[key] = counts.get(key, 0) + 1
            key2 = 'Pi=%s' % (par['Pi'],); best[key2] = best.get(key2, 0) + 1
            if par['a'] + par['b'] >= 2 and 11 in par['Pi'] and 13 in par['Pi']: exs['a+b >= 2 with 11, 13'] = exs.get('a+b >= 2 with 11, 13', 0) + 1
            if par['h'] >= 2 and 11 in par['Pi'] and 19 in par['Pi']: exs['h >= 2 with 11, 19'] = exs.get('h >= 2 with 11, 19', 0) + 1
            if par['s3'] and 17 in par['Pi'] and 19 in par['Pi']: exs['S_3 in T_19 with 17, 19'] = exs.get('S_3 in T_19 with 17, 19', 0) + 1
        if fam == 'ep':
            # (v) holds by construction; is (vi) false?  |Z°_13| = 994 exactly when (vi)
            z13 = len(D.get('Zo', {}).get(13, []))
            assert len(D['Zo'][11]) == 3774
            x13 = len(D.get('X', {}).get(13, []))
            if z13 != 994:
                if nb > 947054: new.append("Proposition E': %d > 947054" % nb)
                best['not (vi)'] = max(best.get('not (vi)', 0), nb)
                if x13:
                    if nb > 946112: new.append("Proposition E': X_13 not empty and %d > 946112" % nb)
                    if z13 != 0: new.append("Proposition E' proof: X_13 not empty with (v) and |Z°_13| = %d" % z13)
                    best['X_13 not empty'] = max(best.get('X_13 not empty', 0), nb)
                    exs['with X_13 not empty'] = exs.get('with X_13 not empty', 0) + 1
            else:
                exs['(vi) holds after all'] = exs.get('(vi) holds after all', 0) + 1
        if fam == 'dp':
            key = tuple(sorted(par['meet']))
            bound = DPRIME[par['meet']]
            if nb > bound: new.append("Proposition D': %d > %d at %s" % (nb, bound, key))
            if D['disj']: new.append('builder: sets disjoint')
            best[str(key)] = max(best.get(str(key), 0), nb)
            counts[str(key)] = counts.get(str(key), 0) + 1
        if nb > 947100: print('MORE THAN 947100:', nb, B.integers()); sys.stdout.flush()
        if fails: nf += 1; print('FAILURE (description)', kind, B.integers(), D['S'], fails); sys.stdout.flush()
        if other: no += 1; print('OTHER (K23)', kind, B.integers(), D['S'], other); sys.stdout.flush()
        if new: nn += 1; print('NEW STATEMENT FAILS', kind, B.integers(), D['S'], new); sys.stdout.flush()
    print('second look, family', sys.argv[1], 'seed', seed, ': multisets counted', n, '; not built', skipped,
          '; failures of the description (M1, M2)', nf, '; of K23 statements ((X3), (X4), (X1\'), (X5), Z^0)', no,
          '; of the new statement of this family', nn)
    print('  by kind', dict(sorted(kinds.items())))
    print('  situations predicted', notes, '; extras', dict(sorted(exs.items())))
    print('  by case', dict(sorted(counts.items(), key=str)), '; largest / numbers by case', dict(sorted(best.items())))
    print('  seconds %.0f' % (time.time() - t0))

if __name__ == '__main__':
    main()
