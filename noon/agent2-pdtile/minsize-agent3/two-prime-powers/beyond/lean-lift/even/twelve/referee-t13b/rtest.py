"""Referee (part b): the statements against exact counts.  usage: rtest.py MODE SEED SECONDS
MODE: cross | brief | rand | struct5 | two | glob | globall
Every multiset evaluated (also inside the searches) goes through check(): all signings, every divisor of the modulus."""
import sys, time, random, json
import numpy as np
from rlib import *

H = 4096
_mods = {}
def getmod(n):
    if n not in _mods: _mods[n] = Mod(n)
    return _mods[n]

stats = {'n': 0, 'fail': 0, 'by_split': {}, 'by_struct': {}, 'second5': [0, 0, 0], 'third5': [0, 0], 'second7': [0, 0],
         'max_total': 0, 'max_other': 0, 'arg_total': None, 'arg_other': None, 'sum5max': 0, 'sigma_checked': 0, 'sigma5': 0,
         'sharp_fail': {}}
fails = []
def fail(msg, B, n):
    stats['fail'] += 1
    if len(fails) < 50: fails.append((msg, list(B), n))
    print('FAILURE', msg, list(B), n, flush=True)

SHARP = {((5, 2, 2, 2, 2), 0): 160, ((4, 3, 2, 2, 2), 0): 352, ((3, 3, 3, 2, 2), 0): 86, ((3, 2, 2, 2, 2), 2): 76}

def check(B, n, want=None):
    """all assertions of part b on one multiset of thirteen elements; returns (total, split, L-sizes dict)"""
    M = getmod(n); E = signs(13)
    bad = M.bad(B)
    tot = np.zeros(H, bool)
    for d in bad: tot |= bad[d]
    total = 2 * int(tot.sum())
    stats['n'] += 1
    if bad[1].any(): fail('a signing adds up to 0', B, n)
    X = np.zeros(H, bool)
    d = 3
    while n % d == 0: X |= bad[d]; d *= 3
    sp = split3(B, n)
    xs = 2 * int(X.sum())
    if xs > term(sp) * 8192: fail('Lemma 1: |X| = %d above the term of %s' % (xs, sp), B, n)
    if sp == (11, 1, 1) and xs != 924: fail('(11,1,1): |X| = %d' % xs, B, n)
    cover = X.copy(); Ls = {}
    for q in M.primes:
        if q < 5: continue
        fg = fullgroups(B, n, q); lv = sorted(fg)
        sizes_at = {}
        for i in range(1, vp(n, q) + 1):
            S = np.zeros(H, bool)
            for d in M.Ldivs[(q, i)]: S |= bad[d]
            if i in fg:
                cover |= S; sizes_at[i] = (2 * int(S.sum()), S)
        for pos, i in enumerate(lv):
            cnt, S = sizes_at[i]
            Ls[(q, i)] = cnt
            # Proposition 5 / Lemma F for ANY full group of the level: the least number
            best = min(fg[i], key=lambda g: lamF(g[0], g[1]))
            bound = lamF(best[0], best[1])
            key = '%d:%s;%d' % (q, best[0], best[1])
            if pos == 0:
                st = stats['by_struct'].setdefault(key, [0, 0, str(bound)])
                st[0] += 1; st[1] = max(st[1], cnt)
            if cnt > bound: fail('level %d of %d (live level number %d): |L| = %d above %s for %s' % (i, q, pos + 1, cnt, bound, key), B, n)
            if q == 5 and 1 not in best[0] and cnt:
                # the sums of signs on the subclasses, for every signing of the event
                rows = E[np.nonzero(S)[0]]
                sg = [rows[:, T].sum(1) for T in best[2]]
                szs = best[0]
                for a in range(5):
                    for b in range(5):
                        if szs[a] == 2 and szs[b] == 2 and np.any(sg[a] != sg[b]): fail('(f1) fails', B, n)
                        if szs[a] == 3 and szs[b] == 2:
                            df = np.abs(sg[a] - sg[b])
                            if np.any((df != 3) & (df != 5)): fail('(f2) fails', B, n)
                            stats['sigma_checked'] += len(df); stats['sigma5'] += int((df == 5).sum())
                k2 = (best[0], best[1])
                if k2 in SHARP and cnt > SHARP[k2]:
                    stats['sharp_fail'][str(k2)] = max(stats['sharp_fail'].get(str(k2), 0), cnt)
        if q == 5 and lv:
            tot5 = sum(Ls[(5, i)] for i in lv)
            stats['sum5max'] = max(stats['sum5max'], tot5)
            if tot5 > 384: fail('the levels of 5 together: %d' % tot5, B, n)
            if len(lv) >= 2:
                stats['second5'][0] += 1
                c2 = Ls[(5, lv[1])]
                if c2:
                    stats['second5'][1] += 1; stats['second5'][2] = max(stats['second5'][2], c2)
                    if [(g[0], g[1]) for g in fg[lv[0]]] != [((5, 2, 2, 2, 2), 0)]: fail('(Fc): second level of 5 nonempty, first level %s' % [(g[0], g[1]) for g in fg[lv[0]]], B, n)
                    if c2 > 32: fail('(Fc): second level of 5 has %d' % c2, B, n)
                    if Ls[(5, lv[0])] + c2 > 256: fail('(Fc): two levels of 5 have %d' % (Ls[(5, lv[0])] + c2), B, n)
            if len(lv) >= 3:
                stats['third5'][0] += 1
                if any(Ls[(5, i)] for i in lv[2:]): stats['third5'][1] += 1; fail('(Fc): third level of 5 nonempty', B, n)
        if q == 7 and len(lv) >= 2:
            stats['second7'][0] += 1
            if any(Ls[(7, i)] for i in lv[1:]): stats['second7'][1] += 1; fail('(Fa): second level of 7 nonempty', B, n)
        if q >= 11 and len(lv) >= 2: fail('(F3): two live levels of %d' % q, B, n)
    if not np.array_equal(cover, tot): fail('Lemma P: cover is not all bad signings', B, n)
    if total > 1260: fail('MORE THAN 1260: %d' % total, B, n)
    if sp != (11, 1, 1) and total > 1226: fail('more than 1226 for split %s: %d' % (sp, total), B, n)
    bs = stats['by_split'].setdefault(str(sp), [0, 0, None])
    bs[0] += 1
    if total > bs[1]: bs[1] = total; bs[2] = [list(map(int, B)), n]
    if total > stats['max_total']: stats['max_total'] = total; stats['arg_total'] = [list(map(int, B)), n]
    if sp != (11, 1, 1) and total > stats['max_other']: stats['max_other'] = total; stats['arg_other'] = [list(map(int, B)), n]
    return total, sp, Ls

# ---------------- generators: residues per prime power, then the Chinese remainder theorem
def rand_tree(rng, idx, p, a, heavy=0.35):
    res = {i: 0 for i in idx}
    def rec(group, lev):
        if lev >= a or len(group) <= 1: return
        k = len(group); u = rng.random()
        if u < 0.25: sizes = [k]
        elif u < 0.25 + heavy and k >= p: sizes = [k - p + 1] + [1] * (p - 1)
        else:
            nc = rng.randint(2, min(p, k)); cuts = sorted(rng.sample(range(1, k), nc - 1))
            sizes = [b - a_ for a_, b in zip([0] + cuts, cuts + [k])]
        g = group[:]; rng.shuffle(g); digs = rng.sample(range(p), len(sizes)); pos = 0
        for s, dg in zip(sizes, digs):
            part = g[pos:pos + s]; pos += s
            for i in part: res[i] += dg * p ** lev
            rec(part, lev + 1)
    rec(list(idx), 0)
    return res
def struct_cols(rng, p, a, sizes, R, level, order=None, deep=None):
    """residues mod p^a: a full group with the given sizes at `level` (1-based), R elements in another group, mostly in one subclass"""
    m = sum(sizes) + R; idx = order[:] if order else rng.sample(range(m), m)
    res = {}; pos = 0; digs = rng.sample(range(p), len(sizes))
    for s, dg in zip(sizes, digs):
        part = idx[pos:pos + s]; pos += s
        sub = rand_tree(rng, part, p, a - level, 0.5) if (a > level and (deep is None or rng.random() < deep)) else {i: 0 for i in part}
        for i in part: res[i] = dg * p ** (level - 1) + sub[i] * p ** level
    out = idx[pos:]
    if out:
        assert level >= 2
        dg = rng.randrange(p)
        for i in out:
            dd = dg if rng.random() < 0.85 else rng.randrange(p)
            res[i] = 1 * p ** (level - 2) + dd * p ** (level - 1) + (rng.randrange(p ** (a - level)) * p ** level if a > level and rng.random() < 0.2 else 0)
    return res
def build(cols, mods):
    m = len(cols[0]); return [crt([cl[i] for cl in cols], mods) for i in range(m)]

def splitcols3(rng, a, sizes):
    """residues mod 3^a with the given 3-split at level 1, the classes tree-shaped below"""
    idx = rng.sample(range(13), 13); res = {}; pos = 0; digs = rng.sample(range(3), len(sizes))
    for s, dg in zip(sizes, digs):
        part = idx[pos:pos + s]; pos += s
        sub = rand_tree(rng, part, 3, a - 1, 0.4) if a > 1 else {i: 0 for i in part}
        for i in part: res[i] = dg + 3 * sub[i]
    return res

def climb(rng, n, cols, mods, movable, objective, steps, keep=None):
    """hill climbing on the residues of the movable prime powers; objective(total, split, Ls) -> number or None (not allowed)"""
    B = build(cols, mods); t = check(B, n); cur = objective(*t)
    if cur is None: return None, B
    for _ in range(steps):
        if time.time() > T_END: break
        k = rng.choice(movable); i = rng.randrange(13); old = dict(cols[k]); u = rng.random(); mo = mods[k]
        if u < 0.4: cols[k][i] = cols[k][rng.randrange(13)]
        elif u < 0.75:
            p = min(factor(mo)); a = vp(mo, p); cols[k][i] = (cols[k][i] + rng.randrange(1, p) * p ** rng.randrange(a)) % mo
        elif u < 0.9:
            j = rng.randrange(13); cols[k][i], cols[k][j] = cols[k][j], cols[k][i]
        else: cols[k][i] = rng.randrange(mo)
        if cols[k] == old: continue
        B2 = build(cols, mods); t = check(B2, n); val = objective(*t)
        if val is None or val < cur: cols[k] = old
        else: cur = val; B = B2
    return cur, B

if __name__ == '__main__':
    mode = sys.argv[1]; seed = int(sys.argv[2]); secs = float(sys.argv[3]) if len(sys.argv) > 3 else 60
    rng = random.Random(seed); T0 = time.time(); T_END = T0 + secs
    extra = {}
    if mode == 'brief':
        B = [0, 11935, 8855, 13146, 12432, 11718, 11004, 6000, 10005, 14010, 3000, 7005, 11010]; n = 15015
        M = getmod(n); bad = M.bad(B); tot = np.zeros(H, bool)
        for d in M.divs:
            if bad[d].any(): print(d, 2 * int(bad[d].sum()))
            tot |= bad[d]
        print('total (method A)', 2 * int(tot.sum()))
        tot2 = np.zeros(H, bool); diff = 0
        for d in M.divs:
            b2 = bad_slow(B, n, d); tot2 |= b2
            if not np.array_equal(b2, bad[d]): diff += 1
        print('total (method B, reduction modulo the cyclotomic polynomial)', 2 * int(tot2.sum()), ' divisors where the two methods differ:', diff, 'of', len(M.divs))
        print(check(B, n))
    elif mode == 'cross':
        cnt = 0; diff = 0; bym = {}
        mods_list = [15, 45, 75, 105, 135, 225, 315, 375, 525, 735, 1155, 1575, 3465]
        while time.time() < T_END:
            n = rng.choice(mods_list); f = factor(n); m = rng.choice([13, 13, 12, 7, 5])
            if rng.random() < 0.7:
                mods = [p ** a for p, a in f.items()]; cols = [rand_tree(rng, range(m), p, a) for p, a in f.items()]
                B = build(cols, mods)
            else: B = [rng.randrange(n) for _ in range(m)]
            M = getmod(n); bad = M.bad(B)
            for d in M.divs:
                if not np.array_equal(bad[d], bad_slow(B, n, d)): diff += 1; print('DIFFERENT', B, n, d)
            cnt += 1; bym[n] = bym.get(n, 0) + 1
        print('compared', cnt, 'multisets, every divisor; pairs (multiset, divisor) that differ:', diff, '; by modulus:', sorted(bym.items()))
    elif mode == 'rand':
        mods_list = [15, 45, 75, 105, 135, 225, 315, 375, 525, 675, 1155, 1575, 2205, 3465, 5005, 15015, 15015, 45045, 75075]
        while time.time() < T_END:
            n = rng.choice(mods_list); f = factor(n); mods = [p ** a for p, a in f.items()]
            if rng.random() < 0.85: cols = [rand_tree(rng, range(13), p, a, rng.choice([0.2, 0.5, 0.8])) for p, a in f.items()]
            else: cols = [{i: rng.randrange(p ** a) for i in range(13)} for p, a in f.items()]
            check(build(cols, mods), n)
    elif mode == 'struct5':
        # each structure of 5 without a single element at the first live level; hill climbing on the residues modulo 3^a
        best = {}
        structs = [((5, 2, 2, 2, 2), 0), ((4, 3, 2, 2, 2), 0), ((3, 3, 3, 2, 2), 0), ((3, 2, 2, 2, 2), 2), ((2, 2, 2, 2, 2), 3),
                   ((4, 2, 2, 2, 2), 1), ((3, 3, 2, 2, 2), 1)]
        rounds = 0
        while time.time() < T_END:
            sizes, R = structs[rounds % len(structs)] if rng.random() < 0.9 else rng.choice(structs[:5]); rounds += 1
            a3 = rng.choice([1, 2, 2, 3]); lev = 1 if (R == 0 and rng.random() < 0.6) else 2; a5 = lev if rng.random() < 0.7 else min(lev + 1, 3)
            n = 3 ** a3 * 5 ** a5; mods = [3 ** a3, 5 ** a5]
            c5 = struct_cols(rng, 5, a5, sizes, R, lev, deep=0.0)
            c3 = rand_tree(rng, range(13), 3, a3, 0.3) if rng.random() < 0.5 else {i: rng.randrange(3 ** a3) for i in range(13)}
            key = (sizes, R)
            def obj(total, sp, Ls, lev=lev): return Ls.get((5, lev), 0) * 10000 + total
            val, B = climb(rng, n, [c3, c5], mods, [0], obj, 400)
            if val is not None and val // 10000 > best.get(key, (0,))[0]: best[key] = (val // 10000, val % 10000, B, n)
        extra['largest |L_(5,i_1)| found by structure (|L|, total, multiset, modulus)'] = {str(k): v for k, v in best.items()}
    elif mode == 'two':
        # ((5,2,2,2,2);0) at level 1 of 5 and a second live level inside the class of five; climbing on 3^a and on the deeper digits of 5
        best = (0, 0, 0); arg = None
        while time.time() < T_END:
            a3 = rng.choice([1, 2, 2, 3]); a5 = rng.choice([2, 2, 3]); n = 3 ** a3 * 5 ** a5; mods = [3 ** a3, 5 ** a5]
            order = rng.sample(range(13), 13); c5 = {}
            digs = rng.sample(range(5), 5); d2 = rng.sample(range(5), 5)
            for t, i in enumerate(order[:5]): c5[i] = digs[0] + 5 * d2[t]
            for pr in range(4):
                e = rng.randrange(5)
                for i in order[5 + 2 * pr: 7 + 2 * pr]: c5[i] = digs[1 + pr] + 5 * (e if rng.random() < 0.9 else rng.randrange(5))
            c3 = rand_tree(rng, range(13), 3, a3, 0.3) if rng.random() < 0.5 else {i: rng.randrange(3 ** a3) for i in range(13)}
            which = rng.choice(['sum', 'second'])
            def obj(total, sp, Ls, which=which):
                l1 = Ls.get((5, 1), 0); l2 = Ls.get((5, 2), 0)
                return (l1 + l2) * 10000 + total if which == 'sum' else l2 * 100000 + l1
            val, B = climb(rng, n, [c3, c5], mods, [0], obj, 300)
            t = check(B, n); l1 = t[2].get((5, 1), 0); l2 = t[2].get((5, 2), 0)
            if (l1 + l2, l2, l1) > best: best = (l1 + l2, l2, l1); arg = (B, n)
        extra['two levels of 5: largest (sum, second level, first level) found'] = [best, arg]
    elif mode in ('glob', 'globall'):
        # hill climbing on the number of bad signings; glob: only multisets whose 3-split is not (11,1,1)
        splits = [s for k in (1, 2, 3) for s in parts(13, k) if s != (11, 1, 1)] + [(9, 3, 1), (7, 3, 3), (5, 5, 3), (7, 5, 1)] * 4
        s5 = [((9, 1, 1, 1, 1), 0), ((4, 3, 2, 2, 2), 0), ((5, 2, 2, 2, 2), 0), ((7, 3, 1, 1, 1), 0), ((5, 5, 1, 1, 1), 0), ((3, 3, 3, 2, 2), 0), ((9, 1, 1, 1, 1), 0)]
        best = {}
        while time.time() < T_END:
            n = rng.choice([15015, 15015, 45045, 75075, 1155, 3465, 5775, 105, 315, 525, 1575])
            f = factor(n); mods = []; cols = []
            sp0 = rng.choice(splits) if (mode == 'glob' or rng.random() < 0.3) else (11, 1, 1)
            for p, a in f.items():
                mods.append(p ** a)
                if p == 3: cols.append(splitcols3(rng, a, sp0))
                elif p == 5:
                    sz, R = rng.choice(s5); cols.append(struct_cols(rng, 5, a, sz, R, 1, deep=0.5))
                elif p == 7: cols.append(struct_cols(rng, 7, a, (7, 1, 1, 1, 1, 1, 1), 0, 1) if rng.random() < 0.8 else rand_tree(rng, range(13), 7, a))
                elif p == 11: cols.append(struct_cols(rng, 11, a, (3,) + (1,) * 10, 0, 1) if rng.random() < 0.8 else rand_tree(rng, range(13), 11, a))
                else: cols.append({i: i for i in range(13)})
            if mode == 'glob':
                def obj(total, sp, Ls): return None if sp == (11, 1, 1) else total
            else:
                def obj(total, sp, Ls): return total
            val, B = climb(rng, n, cols, mods, list(range(len(mods))), obj, 500)
            if val is not None:
                sp = split3(B, n)
                if val > best.get(sp, (0,))[0]: best[sp] = (val, B, n)
        extra['largest count reached by 3-split of the end point (count, multiset, modulus)'] = {str(k): v for k, v in sorted(best.items(), key=lambda kv: -kv[1][0])}
    elif mode == 'deep':
        # three live levels of 5 (the one tree: (9,1,1,1,1) -> (5,1,1,1,1) -> (1,1,1,1,1)) and two live levels of 7 ((7,1^6) -> (1^7)),
        # at consecutive levels or with gaps; two live levels of 5 with a first level other than (5,2,2,2,2)
        kinds = {'three5': 0, 'two7': 0, 'two5other': 0}
        while time.time() < T_END:
            kind = rng.choice(['three5', 'two7', 'two5other'])
            if kind == 'three5':
                a5 = rng.choice([3, 3, 4]); n = rng.choice([3, 9, 27, 21, 63]) * 5 ** a5
                lv = sorted(rng.sample(range(a5), 3)); order = rng.sample(range(13), 13); c5 = {}
                d1 = rng.sample(range(5), 5); d2 = rng.sample(range(5), 5); d3 = rng.sample(range(5), 5)
                for t, i in enumerate(order[:4]): c5[i] = d1[t + 1] * 5 ** lv[0]
                for t, i in enumerate(order[4:8]): c5[i] = d1[0] * 5 ** lv[0] + d2[t + 1] * 5 ** lv[1]
                for t, i in enumerate(order[8:]): c5[i] = d1[0] * 5 ** lv[0] + d2[0] * 5 ** lv[1] + d3[t] * 5 ** lv[2]
                pcols = {5: c5}
            elif kind == 'two7':
                a7 = rng.choice([2, 2, 3]); n = rng.choice([3, 9, 27, 15, 45, 75]) * 7 ** a7
                lv = sorted(rng.sample(range(a7), 2)); order = rng.sample(range(13), 13); c7 = {}
                d1 = rng.sample(range(7), 7); d2 = rng.sample(range(7), 7)
                for t, i in enumerate(order[:6]): c7[i] = d1[t + 1] * 7 ** lv[0]
                for t, i in enumerate(order[6:]): c7[i] = d1[0] * 7 ** lv[0] + d2[t] * 7 ** lv[1]
                pcols = {7: c7}
            else:
                a5 = rng.choice([2, 2, 3]); n = rng.choice([3, 9, 27]) * 5 ** a5; order = rng.sample(range(13), 13); c5 = {}
                sz = rng.choice([(9, 1, 1, 1, 1), (8, 2, 1, 1, 1), (7, 3, 1, 1, 1), (7, 2, 2, 1, 1), (6, 2, 2, 2, 1), (5, 5, 1, 1, 1), (5, 3, 2, 2, 1), (5, 4, 2, 1, 1), (6, 4, 1, 1, 1), (5, 2, 2, 2, 2)])
                d1 = rng.sample(range(5), 5); pos = 0
                for s, dg in zip(sz, d1):
                    part = order[pos:pos + s]; pos += s
                    if s >= 5:
                        d2 = rng.sample(range(5), 5)
                        for t, i in enumerate(part): c5[i] = dg + 5 * d2[min(t, 4)]
                    else:
                        e = rng.randrange(5)
                        for i in part: c5[i] = dg + 5 * (e if rng.random() < 0.8 else rng.randrange(5))
                pcols = {5: c5}
            f = factor(n); mods = []; cols = []
            for p, a in f.items():
                mods.append(p ** a)
                if p in pcols: cols.append(pcols[p])
                elif rng.random() < 0.6: cols.append(rand_tree(rng, range(13), p, a, 0.3))
                else: cols.append({i: rng.randrange(p ** a) for i in range(13)})
            kinds[kind] += 1
            check(build(cols, mods), n)
        extra['multisets built, by kind'] = kinds
    elif mode == 'structq':
        # every structure of 5, 7, 11 at the first live level: hill climbing on |L_(q,i_1)| over the residues of the smaller primes
        best = {}
        allst = []
        for q in (5, 7, 11):
            for R in range(0, 13 - q + 1):
                for s in parts(13 - R, q):
                    if lamF(s, R) > 0: allst.append((q, s, R))
        k = 0
        while time.time() < T_END:
            q, sizes, R = allst[k % len(allst)]; k += 1
            lev = 1 if R == 0 else 2
            small = {5: [3], 7: [3, 5], 11: [3, 5, 7]}[q]
            mods = []
            for p in small:
                a = rng.choice([1, 2, 2, 3]) if p == 3 else rng.choice([1, 1, 2]) if p == 5 else 1
                mods.append(p ** a)
            if q >= 7 and rng.random() < 0.3: mods = [mo for mo in mods if mo % 5 or rng.random() < 0.5]
            mods.append(q ** lev)
            n = 1
            for mo in mods: n *= mo
            cols = []
            for mo in mods[:-1]:
                p = min(factor(mo)); a = vp(mo, p)
                cols.append(rand_tree(rng, range(13), p, a, 0.4) if rng.random() < 0.6 else {i: rng.randrange(mo) for i in range(13)})
            cols.append(struct_cols(rng, q, lev, sizes, R, lev, deep=0.0))
            def obj(total, sp, Ls, q=q, lev=lev): return Ls.get((q, lev), 0) * 10000 + total
            val, B = climb(rng, n, cols, mods, list(range(len(mods) - 1)), obj, 250)
            key = (q, sizes, R)
            if val is not None and val // 10000 > best.get(key, (-1,))[0]: best[key] = (val // 10000, str(lamF(sizes, R)), B, n)
        extra['structures tried'] = len(allst)
        att = [(k, v) for k, v in best.items()]
        extra['largest |L_(q,i_1)| reached by climbing, by structure (q, sizes, R): reached, Lemma F allows'] = '\n' + '\n'.join('   %s %s %s %s' % (k, v[0], v[1], (v[2], v[3]) if v[0] and F(v[1]) - v[0] <= 0 else '') for k, v in sorted(att, key=lambda kv: (kv[0][0], -kv[1][0])))
    if mode not in ('brief', 'cross'):
        print('mode', mode, 'seed', seed, 'seconds', round(time.time() - T0, 1))
        print('multisets checked:', stats['n'], ' failures:', stats['fail'])
        print('largest count met:', stats['max_total'], stats['arg_total'])
        print('largest count met for a 3-split other than (11,1,1):', stats['max_other'], stats['arg_other'])
        print('by 3-split (multisets, largest count, where):')
        for k, v in sorted(stats['by_split'].items(), key=lambda kv: -kv[1][1]): print('  ', k, v[0], v[1], v[2])
        print('first live levels by structure of the full group with the least number (multisets, largest |L| met, Lemma F allows):')
        for k, v in sorted(stats['by_struct'].items(), key=lambda kv: (int(kv[0].split(':')[0]), -kv[1][1])): print('  ', k, v[0], v[1], v[2])
        print('second live level of 5: multisets, with nonempty event, largest event:', stats['second5'], ' third: multisets, nonempty:', stats['third5'], ' second of 7:', stats['second7'])
        print('largest sum over the live levels of 5:', stats['sum5max'])
        print('pairs (signing of L_5, triple, pair) with |sigma(T) - sigma(P)| checked:', stats['sigma_checked'], ' of them with 5:', stats['sigma5'])
        print('structures of 5 without a single element where the SHARPER number', SHARP, 'was exceeded:', stats['sharp_fail'])
        for k, v in extra.items(): print(k, ':', v)
        for fl in fails[:20]: print('FAIL', fl)
