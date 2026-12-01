"""Lemma 10, Theorem 9 and Theorem 11 against counts from the definition.
usage: t_t11.py MODE SEED SECONDS
MODE u : Lemma 10 alone: sub-multisets U of 12, 14, 16 elements on Z_(125*49) [levels i = 1, 2 of 5 with a deeper level inside
         the classes] that meet at most four of the five classes at level i, at most one class above four elements and that
         one at most six: asserted 5-free (every signing of N'(U) is bad at some e > 1 prime to 15); a control without the
         hypothesis (five classes met) is printed.
MODE c : eighteen elements on Z_(81*25*7) with classes (6,4,4,4) modulo 5 (a second level of 5 inside the classes), first
         splits (6,6,6), (10,4,4), (8,6,4), (14,2,2): asserted every union of two classes 5-free, and by the split
         |Z(C)| <= 8432, 8330, 8304, 8334, s_C = 0, <= 2, = 0, <= 8 (Theorem 9's proof), Lemma 1.
MODE n : eighteen elements on Z_(81*49) (no 5: every union is 5-free): the same assertions (Theorem 9).
"""
import sys, time, random
import numpy as np
import rf

MODE, SEED, SECS = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rnd = random.Random(SEED)
stats = {}
def add(key, v=1):
    stats[key] = stats.get(key, 0) + v
t0 = time.time(); count = 0

def digits5(sizes, deep):
    """residues modulo 5^deep-levels: for each class a list of residues (class index at level i, deeper digit)"""
    out = []
    for t, s in enumerate(sizes):
        if s >= 5:
            u = rnd.random()
            if u < .4:
                dg = [0, 1, 2, 3, 4] + [rnd.randrange(5) for _ in range(s - 5)]
            elif u < .6:
                dg = [0, 1, 2, 3, 4][:s] + [0] * (s - 5)
            else:
                pl = [rnd.randrange(5) for _ in range(rnd.choice([1, 2, 5]))]
                dg = [rnd.choice(pl) for _ in range(s)]
        else:
            pl = [rnd.randrange(5) for _ in range(rnd.choice([1, 1, 2, 4]))]
            dg = [rnd.choice(pl) for _ in range(s)]
        rnd.shuffle(dg)
        out.append(dg)
    return out

if MODE == 'u':
    m0 = 125 * 49
    BOUNDS = (9, 4, 4, 4)   # the referee's extension of Lemma 10: the one large class has at most nine elements
    def make(hyp=True):
        r = rnd.choice([12, 12, 14, 16])
        while True:
            if hyp:
                sizes = [rnd.randrange(0, b + 1) for b in BOUNDS] + [0]
            else:
                sizes = [rnd.randrange(1, b + 1) for b in BOUNDS] + [rnd.randrange(1, 5)]
            if sum(sizes) == r:
                break
        i = rnd.choice([1, 2])
        perm = list(range(5)); rnd.shuffle(perm)
        base = rnd.randrange(5)
        dg = digits5(sizes, 1)
        el5 = []
        for t, s in enumerate(sizes):
            for k in range(s):
                if i == 1:
                    el5.append(perm[t] + 5 * dg[t][k] + 25 * rnd.randrange(5))
                else:
                    el5.append(base + 5 * perm[t] + 25 * dg[t][k])
        # the residues modulo 49: pools, or a function of the class and digit, or the shapes (2^7), (4,2^6), (6,1^10)-like
        u = rnd.random()
        if u < .3:
            pl = [rnd.randrange(49) for _ in range(rnd.choice([1, 2, 3, 7]))]
            el7 = [rnd.choice(pl) for _ in range(r)]
        elif u < .6:
            f = {}
            el7 = [f.setdefault((x % 5 if rnd.random() < .5 else x % 25), rnd.choice([rnd.randrange(7), rnd.randrange(49)])) for x in el5]
        else:
            sh = list(range(7)) * 2 + [0, 0, 1, 1][:r - 14] if r >= 14 else [0] * 6 + [1, 2, 3, 4, 5, 6]
            sh = sh[:r]; rnd.shuffle(sh)
            el7 = [x + 7 * rnd.randrange(7) if rnd.random() < .8 else rnd.randrange(49) for x in sh]
        return [rf.crt([a, b], [125, 49]) for a, b in zip(el5, el7)], tuple(sizes)
    # control: without the hypothesis the instrument does report unions that are not 5-free
    ctrl = [rf.crt([a, 0], [125, 49]) for a in [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4]]
    print('control, twelve elements (4,2,2,2,2) modulo 5:', rf.five_free(ctrl, m0), '(expected: (False, 8))')
    nf = 0
    for _ in range(300):
        U, sizes = make(False)
        ff, k = rf.five_free(U, m0)
        nf += (not ff)
    print('control, 300 multisets that meet five classes: not 5-free', nf)
    while time.time() - t0 < SECS:
        U, sizes = make(True)
        count += 1
        ff, k = rf.five_free(U, m0)
        assert ff, ('Lemma 10', U, m0, sizes)
        add('%d elements' % len(U))
        if k:
            add("%d elements with N'(U) not empty (all bad at some e > 1 prime to 15)" % len(U))
        if len(U) == 12:
            assert k == 0, ('Fact E with Lemma 10', U, m0)
else:
    if MODE == 'c':
        n = 81 * 25 * 7; mods = [81, 25, 7]
    else:
        n = 81 * 49; mods = [81, 49]
    named81 = {
        (6, 6, 6): [[558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381],
                    [16, 86, 93, 97, 113, 140, 140, 141, 160, 160, 167, 174, 194, 222, 223, 304, 315, 315]],
        (14, 2, 2): [[244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691]],
        (10, 4, 4): [[66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468]],
        (8, 6, 4): [[1701, 1701, 3402, 3402, 2703, 2703, 3354, 3354, 1675, 1675, 955, 955, 235, 235, 3890, 3890, 1595, 1595]],
    }
    ROW = {(6, 6, 6): (8432, 0), (10, 4, 4): (8330, 2), (8, 6, 4): (8304, 0), (14, 2, 2): (8334, 8)}
    def tree3():
        split = rnd.choice(list(ROW))
        if rnd.random() < .6:
            src = rnd.choice(named81[split])
            q = 27 if split == (8, 6, 4) else 81
            res = [c % q + (q * rnd.randrange(3) if q == 27 else 0) for c in src]
            # keep the tree, sometimes move one element inside its class modulo 3
            if rnd.random() < .3:
                k = rnd.randrange(18)
                res[k] = res[k] % 3 + 3 * rnd.randrange(27)
            return split, res
        res = []
        for c, s in enumerate(split):
            pl = [c + 3 * rnd.randrange(27) for _ in range(rnd.choice([1, 2, 3, 3, 4]))]
            if rnd.random() < .5:   # pairs
                half = [rnd.choice(pl) for _ in range(s // 2)]
                res += half + half
            else:
                res += [rnd.choice(pl) for _ in range(s)]
        return split, res
    while time.time() - t0 < SECS:
        split, r3 = tree3()
        # pairs of equal residues modulo 81 keep one residue elsewhere with probability .7
        order = list(range(18))
        if MODE == 'c':
            sizes = [6, 4, 4, 4]
            perm = list(range(5)); rnd.shuffle(perm)
            dg = digits5(sizes, 1)
            lab = [perm[t] + 5 * dg[t][k] for t, s in enumerate(sizes) for k in range(s)]
            u = rnd.random()
            if u < .5:
                rnd.shuffle(lab)
            elif u < .8:   # pairs of equal 3-residues get neighbouring labels (often one class)
                order.sort(key=lambda k: (r3[k], rnd.random()))
                blocks = [lab[i:i + 2] for i in range(0, 18, 2)]; rnd.shuffle(blocks)
                lab = [x for b in blocks for x in b]
            pl = [rnd.randrange(7) for _ in range(rnd.choice([1, 2, 3, 7]))]
            l7 = [rnd.choice(pl) for _ in range(18)]
            if rnd.random() < .5:
                f = {}
                l7 = [f.setdefault(r3[k], rnd.randrange(7)) for k in range(18)]
            C = [0] * 18
            for pos, k in enumerate(order):
                C[k] = rf.crt([r3[k], lab[pos], l7[k]], mods)
        else:
            u = rnd.random()
            f = {}
            if u < .4:
                pl = [rnd.randrange(49) for _ in range(rnd.choice([1, 2, 3, 7]))]
                l7 = [rnd.choice(pl) for _ in range(18)]
            elif u < .7:
                l7 = [f.setdefault(r3[k], rnd.choice([rnd.randrange(7), rnd.randrange(49)])) for k in range(18)]
            else:
                sh = (list(range(7)) * 3)[:18]; rnd.shuffle(sh)
                l7 = [x + 7 * rnd.randrange(7) for x in sh]
            C = [rf.crt([r3[k], l7[k]], mods) for k in range(18)]
        j1, classes = rf.split3(C, n)
        sp = tuple(len(c) for c in classes)
        if sp not in ROW:
            add('other first split (not counted)')
            continue
        count += 1
        if MODE == 'c':
            sz = tuple(sorted([sum(1 for c in C if c % 5 == a) for a in range(5)], reverse=True))
            assert sz == (6, 4, 4, 4, 0), sz
        for a in range(3):
            for b in range(a + 1, 3):
                U = [C[k] for k in classes[a] + classes[b]]
                ff, k = rf.five_free(U, n)
                assert ff, ('Lemma 10 for a union', C, n, sp, a, b)
                if k:
                    add("unions with N' not empty (5-free: asserted)")
        r = rf.analyse(C, n)
        lim, slim = ROW[sp]
        assert r['L1a'] and r['L1b'] and r['L1c'], ('Lemma 1', C, n)
        assert r['Z'] <= lim, ('Theorem 9/11', C, n, sp, r)
        assert r['s'] <= slim and (sp == (14, 2, 2) or r['Sp'] <= slim), ('Theorem 9, S\'', C, n, sp, r)
        add('split %s: multisets' % (sp,))
        key = 'split %s: largest |Z(C)| met (bound %d)' % (sp, lim)
        stats[key] = max(stats.get(key, 0), r['Z'])
        key = 'split %s: largest s_C met (bound %d)' % (sp, slim)
        stats[key] = max(stats.get(key, 0), r['s'])
print('mode', MODE, 'seed', SEED, 'seconds', int(time.time() - t0), '; multisets', count, '; no assertion failed')
for key in sorted(stats):
    print('  ', key, ':', stats[key])
