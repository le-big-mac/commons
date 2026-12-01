# Referee's tests of the table: exact pieces of multisets of twenty-two elements against the columns of their rows.
import sys, time, random, json
import numpy as np
from cnt import *
import rulelib
from rulelib import row, parts, LIMIT, NPB
P2 = lambda L: sorted(x for x in L for _ in (0, 1))
RECORD = (93555, P2([19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]))
NAMED = [('record (18,2,2)', ) + RECORD,
         ("planner's best (14,6,2)", 8505, P2([2305, 2799, 4008, 4383, 4641, 4884, 5140, 5832, 7100, 7975, 8382])),
         ("planner's best (12,8,2)", 8505, P2([1275, 1507, 3892, 4353, 6048, 6367, 6617, 6969, 6996, 8032, 8076])),
         ("planner's best (10,10,2)", 8505, P2([231, 982, 2293, 2769, 2845, 3494, 5437, 6513, 7006, 7719, 8385])),
         ("planner's best (14,4,4)", 8505, sorted([15, 15, 873, 873, 2967, 2967, 3873, 3873, 5701, 5701, 5701, 5701, 6279, 6279, 6549, 6549, 7512, 7512, 8291, 8291, 8291, 8291])),
         ("T20 Remark III's sixteen times 3 with 1^4, 2^2: (16,4,2)", 25515, sorted([3*x for x in [1647, 1647, 1656, 1656, 2133, 2133, 2988, 2988, 3654, 3654, 5580, 5580, 6300, 6300, 8172, 8172]] + [1]*4 + [2]*2))]
FAILS = []
STAT = {}
def check(B, n, tag=None, want=None):
    r = pieces(B, n); sp = r['split']
    if want is not None: assert sp == want, (sp, want)
    d = row(sp) if sum(sp) == 22 and len(sp) <= 3 else None
    f = []
    if not r['R0']: f.append('R0: a signing bad at d with v_3(d) < j_0 is not in N')
    if r['cover'] != r['out']: f.append('R0: cover')
    if r['NP'] > NPB: f.append('N22: %d' % r['NP'])
    three_even = len(sp) == 3 and all(x % 2 == 0 for x in sp)
    if len(sp) <= 2:
        if not r['II_in_N']: f.append('R1: II not in N')
        if len(sp) == 1 or sp == (21, 1):
            if r['IIall'] or r['III']: f.append('R1: II or III not empty')
        other = 0
    elif three_even:
        if r['E'] != d['E']: f.append('R4: |E| %d column %d' % (r['E'], d['E']))
        if not r['E_in_II']: f.append('R4: E not in II')
        other = r['Sp']
        if other > d['II']: f.append('R4/R4prime: S-prime %d column %d' % (other, d['II']))
    else:
        other = r['IIall']
        if other > d['II']: f.append('R5/R6: II %d column %d' % (other, d['II']))
        if 1 in sp and r['III']: f.append('R5: III not empty')
    if r['IIIout'] > d['III']: f.append('III: %d column %d' % (r['IIIout'], d['III']))
    if r['out'] > d['row']: f.append('ROW: %d row %d' % (r['out'], d['row']))
    if r['bad'] > 836930: f.append('ABOVE THE RECORD: %d' % r['bad'])
    st = STAT.setdefault(sp, dict(n=0, other=0, III=0, NP=0, out=0, best=None, E=0))
    st['n'] += 1; st['other'] = max(st['other'], other); st['III'] = max(st['III'], r['IIIout']); st['NP'] = max(st['NP'], r['NP'])
    if three_even: st['E'] = r['E']
    if r['out'] >= st['out']: st['out'] = r['out']; st['best'] = (n, sorted(B))
    if f:
        FAILS.append((n, sorted(B), sp, f)); print('FAIL', n, sorted(B), sp, f, flush=True)
    if tag:
        print(tag, ': Z_%d' % n, sorted(B), 'split', sp, 'level', r['j0'], 'bad', r['bad'], 'outside F_0', r['out'],
              '; E', r.get('E', '-'), 'other II', other, 'III out', r['IIIout'], "N'", r['NP'], '; columns', d['E'], d['II'], d['III'], NPB, 'row', d['row'],
              '; overlaps', {k: r[k] for k in ('Sp_and_NP', 'Sp_and_III', 'III_and_NP', 'E_and_III', 'E_and_NP') if k in r}, flush=True)
    return r
def ppfac(n): return [(p, p**a) for p, a in sorted(factor(n).items())]
def crt(pairs):
    x = 0; m = 1
    for q, r in pairs:
        t = ((r - x) * pow(m, -1, q)) % q; x += m*t; m *= q
    return x % m
def gen(n, sp, rng, pbreak=0.15):
    """classes of sizes sp modulo 3^j0 (j0 = 1 or 2); pairs where the size allows; residues from small palettes"""
    qs = ppfac(n); q3 = qs[0][1]; assert qs[0][0] == 3
    k3 = v3(n); j0 = 2 if (k3 >= 3 and rng.random() < 0.2) else 1
    base = rng.randrange(3**(j0-1)); res = rng.sample(range(3), len(sp))
    pal = {q: rng.sample(range(q), rng.randint(1, min(q, 6))) for p, q in qs if p != 3}
    B = []
    for r, k in zip(res, sp):
        top = q3 // 3**j0
        pal3 = rng.sample(range(top), rng.randint(1, min(top, 4)))
        left = k
        while left:
            x3 = (base + 3**(j0-1)*r + 3**j0*rng.choice(pal3)) % q3
            x = crt([(q3, x3)] + [(q, rng.choice(pal[q]) if rng.random() < 0.9 else rng.randrange(q)) for q in pal])
            c = 2 if (left >= 2 and rng.random() > pbreak) else 1
            if left >= 4 and rng.random() < 0.15: c = 4
            B += [x]*c; left -= c
    return B
def table():
    print('| first split | multisets | other II: met / column | III: met / column | N-prime: met | outside F_0: met / row | best multiset |')
    for sp in parts:
        if sp in STAT:
            st = STAT[sp]; d = row(sp)
            print('|', sp, '|', st['n'], '|', st['other'], '/', d['II'], '|', st['III'], '/', d['III'], '|', st['NP'], '|', st['out'], '/', d['row'], '|', st['best'], '|')
    print('first splits with a multiset counted:', len([sp for sp in parts if sp in STAT]), 'of', len(parts), '; multisets counted', sum(st['n'] for st in STAT.values()), '; failures', len(FAILS), flush=True)
def moves_of(n):
    mv = []
    for p, a in factor(n).items():
        for i in range(1, a+1):
            if p == 3 and i == a: continue        # keeps the residue modulo 3
            for t in range(1, p): mv.append((n // p**i) * t % n)
    return sorted(set(mv))
if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'valid':
        n, B = RECORD
        r = check(B, n, 'record')
        # by least divisor
        print('bad at d (not least):', r['byd'])
        # brute force with floating point on a small modulus, an independent method
        rng = random.Random(5)
        for (n, B) in [(945, gen(945, (16, 4, 2), rng)), (945, gen(945, (15, 4, 3), rng)), (2835, [3*x for x in [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908]] + [1, 1, 4, 4, 2, 2])]:
            r = pieces(B, n)
            bf = {}
            Bv = np.array(B)
            for d in divisors(n):
                z = np.exp(2j*np.pi*(Bv % d)/d); tot = 0
                for c0 in range(0, 1 << 22, 1 << 18):
                    idx = np.arange(c0, c0 + (1 << 18))
                    # the signing (i, j) of cnt.py: bits of i on B[:11], bits of j on B[11:]; any enumeration counts the same set
                    S = (((idx[:, None] >> np.arange(22)[None, :]) & 1)*2 - 1).astype(np.float64)
                    tot += int((np.abs(S @ z) < 1e-7).sum())
                bf[d] = tot
            print('float brute force Z_%d' % n, sorted(B), 'split', r['split'], 'by divisor equal:', bf == r['byd'], bf if bf != r['byd'] else '', 'bad', r['bad'], flush=True)
            assert bf == r['byd']
    elif mode == 'named':
        for tag, n, B in NAMED: check(B, n, tag)
    elif mode == 'rows':
        seed = int(sys.argv[2]); secs = float(sys.argv[3]); mods = [int(x) for x in sys.argv[4:]]
        rng = random.Random(seed); t0 = time.time(); k = 0
        while time.time() - t0 < secs:
            for sp in parts:
                n = rng.choice(mods)
                B = gen(n, sp, rng, pbreak=rng.choice([0.0, 0.0, 0.1, 0.3]))
                r = pieces(B, n)
                if r['split'] != sp:      # the generator can merge classes only by accident; count under its true split
                    pass
                check(B, n)
                if time.time() - t0 > secs: break
        print('rows: seed', seed, 'moduli', mods, 'seconds %.0f' % (time.time() - t0))
        table()
    print('FAILURES:', len(FAILS))
