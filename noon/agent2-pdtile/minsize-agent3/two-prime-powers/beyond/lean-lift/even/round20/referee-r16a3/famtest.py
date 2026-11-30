# famtest.py -- families of multisets of twenty elements with first split (16,2,2), built by residues (CRT); every clause
# of row20.pieces is checked on each; a summary by the structure of 5.   usage: famtest.py SEED SECONDS MODE
import sys, time, random
from collections import Counter, defaultdict
import rc20 as rc, row20

REC81 = [36, 36, 60, 60, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598, 59, 59, 94, 94]

def crt(res, mods):
    x, M = 0, 1
    for r, mo in zip(res, mods):
        inv = pow(M, -1, mo)
        x = x + M * (((r - x) * inv) % mo)
        M *= mo
    return x % M

def deal(rnd, sizes, pairprob, force=None):
    """class index for each of the 20 positions; pairs are the positions (2t, 2t+1); 16,17 = P; 18,19 = P'"""
    sizes = list(sizes)
    assert sum(sizes) == 20, sizes
    if all(s % 2 == 0 for s in sizes) and rnd.random() < pairprob:
        units = [[2 * t, 2 * t + 1] for t in range(10)]
        rnd.shuffle(units)
        if force == 'fill' and 4 in sizes:
            units.remove([16, 17]); units.remove([18, 19])
            slots = []
            for ci, s in enumerate(sizes):
                slots += [ci] * (s // 2)
            ci4 = rnd.choice([ci for ci, s in enumerate(sizes) if s == 4])
            out = {16: ci4, 17: ci4, 18: ci4, 19: ci4}
            slots.remove(ci4); slots.remove(ci4)
            rnd.shuffle(slots)
            for u, ci in zip(units, slots):
                for t in u: out[t] = ci
            return [out[t] for t in range(20)]
        slots = []
        for ci, s in enumerate(sizes):
            slots += [ci] * (s // 2)
        out = {}
        for u, ci in zip(units, slots):
            for t in u: out[t] = ci
        return [out[t] for t in range(20)]
    pos = list(range(20)); rnd.shuffle(pos)
    slots = []
    for ci, s in enumerate(sizes):
        slots += [ci] * s
    out = dict(zip(pos, slots))
    return [out[t] for t in range(20)]

def subdeal(rnd, members, sizes, pairprob):
    """digit for each member (a list of positions) with the class sizes given; pairs kept with probability pairprob"""
    sizes = list(sizes)
    prs = [m for m in members if m % 2 == 0 and m + 1 in members]
    if all(s % 2 == 0 for s in sizes) and len(prs) * 2 == len(members) and rnd.random() < pairprob:
        rnd.shuffle(prs)
        slots = []
        for ci, s in enumerate(sizes): slots += [ci] * (s // 2)
        out = {}
        for u, ci in zip(prs, slots):
            out[u] = ci; out[u + 1] = ci
        return out
    mem = list(members); rnd.shuffle(mem)
    slots = []
    for ci, s in enumerate(sizes): slots += [ci] * s
    return dict(zip(mem, slots))

def tree3(rnd, K, j0):
    """residues modulo 3^K: first split (16,2,2) at level j0; C = positions 0..15 as a random 3-tree of pairs (some split)"""
    dig = [[0] * K for _ in range(20)]        # dig[t][l-1] = digit at level l
    for t in range(16, 18): dig[t][j0 - 1] = 1
    for t in range(18, 20): dig[t][j0 - 1] = 2
    for pr in ([16, 17], [18, 19]):
        same = rnd.random() < 0.85
        for l in range(j0 + 1, K + 1):
            d = rnd.randrange(3)
            dig[pr[0]][l - 1] = d
            dig[pr[1]][l - 1] = d if same or l < K else (d + 1) % 3
    units = [[2 * t, 2 * t + 1] for t in range(8)]
    for u in list(units):
        if rnd.random() < 0.06:
            units.remove(u); units += [[u[0]], [u[1]]]
    def rec(us, l, top):
        if l > K or not us: return
        if top and rnd.random() < 0.85:
            shape = rnd.choice([(3, 3, 2), (3, 3, 2), (3, 3, 2), (5, 2, 1), (5, 2, 1), (6, 1, 1), (4, 2, 2), (4, 3, 1)])
            us = list(us); rnd.shuffle(us)
            parts = [us[:shape[0]], us[shape[0]:shape[0] + shape[1]], us[shape[0] + shape[1]:]]
        elif len(us) == 1 or rnd.random() < 0.3:
            parts = [list(us), [], []]
        else:
            parts = [[], [], []]
            k = 3 if rnd.random() < 0.8 else 2
            for u in us: parts[rnd.randrange(k)].append(u)
        ds = [0, 1, 2]; rnd.shuffle(ds)
        for part, d in zip(parts, ds):
            for u in part:
                for t in u: dig[t][l - 1] = d
            rec(part, l + 1, False)
    rec(units, j0 + 1, True)
    return [sum(dig[t][l] * 3 ** l for l in range(K)) for t in range(20)]

H20 = [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2)]
L1_OTHER = [(10, 4, 2, 2, 2), (12, 2, 2, 2, 2), (5, 5, 4, 4, 2), (5, 4, 4, 4, 3), (6, 5, 4, 3, 2), (8, 8, 2, 1, 1), (10, 6, 2, 1, 1),
            (8, 4, 4, 4), (10, 10), (6, 6, 4, 4), (7, 4, 4, 4, 1), (4, 4, 4, 4, 3, 1)[:4] + (4,), (14, 2, 2, 1, 1), (10, 4, 4, 1, 1)]
TWO = [((10, 4, 2, 2, 2), {0: (2, 2, 2, 2, 2)}), ((10, 4, 2, 2, 2), {0: (6, 1, 1, 1, 1)}), ((10, 4, 2, 2, 2), {0: (4, 2, 2, 1, 1)}),
       ((10, 4, 2, 2, 2), {0: (10,)}), ((10, 4, 2, 2, 2), {0: (5, 5)}),
       ((12, 2, 2, 2, 2), {0: (4, 2, 2, 2, 2)}), ((12, 2, 2, 2, 2), {0: (8, 1, 1, 1, 1)}), ((12, 2, 2, 2, 2), {0: (6, 2, 2, 1, 1)}),
       ((12, 2, 2, 2, 2), {0: (12,)}), ((12, 2, 2, 2, 2), {0: (10, 2)}), ((12, 2, 2, 2, 2), {0: (3, 3, 2, 2, 2)}),
       ((18, 2), {0: (4, 4, 4, 4, 2)}), ((18, 2), {0: (6, 4, 4, 2, 2)}), ((18, 2), {0: (6, 6, 2, 2, 2)}), ((18, 2), {0: (8, 4, 2, 2, 2)}),
       ((18, 2), {0: (10, 2, 2, 2, 2)}), ((18, 1, 1), {0: (4, 4, 4, 4, 2)}), ((16, 4), {0: (4, 4, 4, 2, 2)}), ((16, 2, 2), {0: (4, 4, 4, 2, 2)}),
       ((10, 10), {0: (2, 2, 2, 2, 2), 1: (2, 2, 2, 2, 2)}), ((10, 6, 2, 2), {0: (2, 2, 2, 2, 2)}), ((14, 6), {0: (4, 4, 2, 2, 2)}),
       ((20,), {0: (4, 4, 4, 4, 4)}), ((20,), {0: (6, 4, 4, 4, 2)}), ((20,), {0: (8, 6, 2, 2, 2)}), ((20,), {0: (6, 6, 4, 2, 2)}), ((20,), {0: (8, 4, 4, 2, 2)}),
       ((20,), {0: (10, 4, 2, 2, 2)}), ((20,), {0: (12, 2, 2, 2, 2)}), ((8, 4, 4, 2, 2), {0: (4, 1, 1, 1, 1)}), ((8, 6, 2, 2, 2), {0: (2, 2, 2, 1, 1)})]
SEVEN = [(4, 4, 4, 2, 2, 2, 2)] * 6 + [(6, 4, 2, 2, 2, 2, 2), (8, 2, 2, 2, 2, 2, 2), (4, 4, 4, 4, 2, 2), (6, 6, 2, 2, 2, 2), (20,), (7, 7, 2, 2, 2),
         (5, 5, 2, 2, 2, 2, 2), (8, 3, 3, 2, 2, 1, 1), (4, 4, 4, 3, 3, 1, 1), (10, 10), (14, 1, 1, 1, 1, 1, 1), (6, 4, 4, 2, 2, 2)]

def res5(rnd, spec, pairprob, force=None):
    """residues modulo 5 (spec a list of sizes) or modulo 25 (spec = (level-1 sizes, {class: level-2 sizes}))"""
    if isinstance(spec[0], int):
        cls = deal(rnd, spec, pairprob, force)
        perm = list(range(5)); rnd.shuffle(perm)
        return [perm[c] for c in cls], 5
    l1, l2 = spec
    cls = deal(rnd, l1, pairprob, None)
    perm = list(range(5)); rnd.shuffle(perm)
    out = []
    second = {}
    for ci, sz in l2.items():
        members = [t for t in range(20) if cls[t] == ci]
        dg = subdeal(rnd, members, sz, pairprob)
        p2 = list(range(5)); rnd.shuffle(p2)
        for t in members: second[t] = p2[dg[t]]
    for t in range(20):
        out.append(perm[cls[t]] + 5 * second.get(t, rnd.randrange(5) if rnd.random() < 0.15 else 0))
    return out, 25

def build(rnd, mode):
    if mode == 'rec':                      # the record's residues modulo 81; 5 and 7 dealt again
        r3 = [b % 81 for b in REC81]; m3 = 81
        s5 = rnd.choice(H20 + [(4, 4, 4, 4, 4)] * 5)
        force = 'fill' if rnd.random() < 0.5 else None
        r5, m5 = res5(rnd, s5, 0.9, force)
        s7 = rnd.choice(SEVEN[:8])
        r7 = deal(rnd, s7, 0.9); m7 = 7
    elif mode == 'tree':                   # random 3-trees; structures of 5 at level 1
        m3 = 81; r3 = tree3(rnd, 4, 1)
        s5 = rnd.choice(H20 * 3 + L1_OTHER)
        force = 'fill' if rnd.random() < 0.3 else None
        r5, m5 = res5(rnd, s5, 0.8, force)
        r7 = deal(rnd, rnd.choice(SEVEN), 0.8); m7 = 7
    elif mode == 'two':                    # two levels of 5 (modulus with 25); the record's 3-tree or a random one
        m3 = 81
        r3 = [b % 81 for b in REC81] if rnd.random() < 0.5 else tree3(rnd, 4, 1)
        r5, m5 = res5(rnd, rnd.choice(TWO), 0.85)
        r7 = deal(rnd, rnd.choice(SEVEN[:9]), 0.85); m7 = 7
    elif mode == 'lev2':                   # split level 2 of 3 (modulus with 243)
        m3 = 243; r3 = tree3(rnd, 5, 2)
        r5, m5 = res5(rnd, rnd.choice(H20 * 2 + L1_OTHER[:4]), 0.85, 'fill' if rnd.random() < 0.4 else None)
        r7 = deal(rnd, rnd.choice(SEVEN[:8]), 0.85); m7 = 7
    else:
        raise SystemExit("mode?")
    n = m3 * m5 * m7
    B = [crt([r3[t], r5[t], r7[t]], [m3, m5, m7]) for t in range(20)]
    return B, n

if __name__ == "__main__":
    seed, secs, mode = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    rnd = random.Random(seed)
    t0 = time.time()
    fails = []
    seen = set()
    cnt = Counter(); mx = defaultdict(lambda: defaultdict(int)); note = Counter()
    best = (0, None, None)
    while time.time() - t0 < secs:
        B, n = build(rnd, mode)
        key = (n, tuple(sorted(B)))
        if key in seen: continue
        seen.add(key)
        o = row20.pieces(B, n, fails, mode)
        k = o['kind']
        cnt[k] += 1
        for q in ('S', 'W', 'NP', 'BAD', 'XW', 'sC', 'S1C', 'nA', 'S1', 'TandNP'):
            mx[k][q] = max(mx[k][q], o[q])
        mx[k]['4sC+S'] = max(mx[k]['4sC+S'], 4 * o['sC'] + o['S'])
        mx[k]['4sC+S+NP'] = max(mx[k]['4sC+S+NP'], 4 * o['sC'] + o['S'] + o['NP'])
        mx[k]['slack(i)'] = max(mx[k]['slack(i)'], -(22880 + 8832 + 4 * o['sC'] + o['S'] + o['NP'] - o['BAD']) + 10 ** 6)
        if o['sumpieces'] != o['BAD']: note['pieces overlap (sum of the four sets above the union)'] += 1
        if o['etaS'][0] < o['S'] or o['etaS'][1] < o['S']: note['eta or eta\' not injective on S'] += 1
        if o['S'] > min(o['nA'], o['nA2']): note["|S| > min(N'(A), N'(A'))"] += 1
        if k == (4, 4, 4, 4, 4):
            if o['Cmeets5']:
                note['(4,4,4,4,4): C meets all five'] += 1
                mx[k]['S when C meets all five, bound ' + o['Hb'][0]] = max(mx[k]['S when C meets all five, bound ' + o['Hb'][0]], o['S'])
                if o['sC'] > 0: note['(4,4,4,4,4): s_C > 0'] += 1
                if o['S1C'] > 0: note["(4,4,4,4,4): S'(C) not empty"] += 1
            if o['BAD'] == 34434: note['34434 met'] += 1
        if o['splitC'] == (6, 6, 4) and o['sC'] > 0: note['s_C > 0 (any structure)'] += 1
        mx[('X_W by 3-split of C',)][o['splitC']] = max(mx[('X_W by 3-split of C',)][o['splitC']], o['XW'])
        if o['BAD'] > best[0]: best = (o['BAD'], n, sorted(B))
        if 'XW1042nolive' in o:
            note['C (10,4,2) without a live level of 5: multisets'] += 1
            note['C (10,4,2) without a live level of 5: largest X_W'] = max(note['C (10,4,2) without a live level of 5: largest X_W'], o['XW1042nolive'])
        if o['splitC'] == (10, 4, 2):
            note['C (10,4,2): largest X_W'] = max(note['C (10,4,2): largest X_W'], o['XW'])
    print("seed %d mode %s: %d multisets of the row, %.0f seconds; FAILURES: %d" % (seed, mode, sum(cnt.values()), time.time() - t0, len(fails)))
    for k in sorted(cnt, key=str):
        d = dict(mx[k]); d['slack(i)'] = 10 ** 6 - d['slack(i)']
        print("  structure of 5 %s: %d multisets; largest values: %s" % (k, cnt[k], d))
    print("  X_W by the 3-split of C (largest met):", dict(mx[('X_W by 3-split of C',)]))
    print("  notes:", dict(note))
    print("  largest Bad outside F_0:", best)
    for f in fails[:20]: print("  FAIL", f)
