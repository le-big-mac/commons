"""Referee r20ha, second look: counts for the two clauses added to Statements 1 and 2 (the sentence on S' with tau = +-2;
Statement 2 (d): eta one-to-one on S \\ S_5 into A(A) whatever the placement), through refcount.check as extended.
The named multisets, then the kind-17 variations with P' crosswise (B not heavy, values taken twice), then families through
every list and placement, both pairs split in the same two classes and B not heavy among them.
usage: refd2.py SECONDS SEED"""
import sys, time, itertools
import numpy as np
from refcount import check, crt
from reffam import build
from refnum import HEAVY24
from refnamed import REF_C, REF_P, REF_PP

def one(tag, C, P, Pp, n, st):
    try:
        r = check(C, P, Pp, n, tag)
    except AssertionError as e:
        print('SKIP %s: %s' % (tag, e), flush=True); return
    st['n'] += 1; st['fails'] += len(r['fails']); st['d2'] += r.get('d2', 0); st['q2'] += r.get('Q2pairs', 0)
    if r['heavyB'] is None: st['nh'] += 1
    if r['I'] is None and r['II'] is None: st['other'] += 1
    if r.get('d2s5', 0) > 0: st['withS5'] += 1
    if r['A']['twice'] or r["A'"]['twice']: st['twice'] += 1
    st['max'] = max(st['max'], r.get('d2max', 0))
    print('D %s | n %d | B %s | I %s | II %s | S %d | largest |S \\ S_5| %d, largest |S_5| %d | twice %d %d | Q2pairs %d | fails %d' % (
        tag, n, str(r['heavyB']).replace(' ', ''), r['I'], str(r['II']).replace(' ', ''), r['S'], r.get('d2max', 0), r.get('d2s5', 0),
        r['A']['twice'], r["A'"]['twice'], r.get('Q2pairs', 0), len(r['fails'])), flush=True)

if __name__ == '__main__':
    seconds = float(sys.argv[1]); seed = int(sys.argv[2]); rng = np.random.default_rng(seed); t0 = time.time()
    st = dict(n=0, fails=0, d2=0, q2=0, nh=0, other=0, withS5=0, twice=0, max=0)
    one('s5check first multiset', [453, 228, 183, 183, 138, 138, 18, 168, 474, 174, 504, 354, 426, 501, 231, 381, 57, 57, 465, 315], [373, 373], [23, 23], 525, st)
    one('ten17-126', [105, 210, 6579, 3654, 840, 945, 4200, 4305, 7752, 7803, 1953, 4935, 4977, 8001, 5040, 5406, 8400, 5457, 5607, 5670], [4726, 5656], [6251, 7106], 8925, st)
    one('ref-u22a', REF_C, REF_P, REF_PP, 1785, st)
    # kind 17, P' crosswise modulo 119 and straight modulo 5: pairs of two classes (B not heavy)
    A = [x % 595 for x in REF_C + REF_P]; m = 595; pairs = list(itertools.combinations(range(22), 2)); rng.shuffle(pairs); k = 0
    for (ix, iy) in pairs:
        if k >= 30 or time.time() - t0 > seconds * 0.25: break
        x, y = A[ix], A[iy]
        if (x - y) % 5 == 0: continue
        rest = [A[j] for j in range(22) if j not in (ix, iy)]
        C = [crt([0, a], [3, m]) for a in rest]; P = [crt([1, x], [3, m]), crt([1, y], [3, m])]
        q1 = crt([x % 5, y % 119], [5, 119]); q2 = crt([y % 5, x % 119], [5, 119])
        one('kind 17 pair %d,%d straight 5 cross 119' % (ix, iy), C, P, [crt([2, q1], [3, m]), crt([2, q2], [3, m])], 3 * m, st); k += 1
    variants = [dict(seven='rec'), dict(seven='rec', eleven='pairs'), dict(five='25ten', seven='rec'), dict(seven='eq', eleven='eq'),
                dict(five='25lev2', seven='rec'), dict(seven='cross'), dict(n3='9deep', seven='rec'), dict(five='25rand', seven='eq'),
                dict(seven='rec', nh='move'), dict(seven='eq', nh='rand'), dict(five='25ten', seven='eqq')]
    kinds = ['same', 'same', 'in', 'in', 'two', 'split1', 'splitdiff', 'whole2']
    while time.time() - t0 < seconds:
        s = HEAVY24[int(rng.integers(len(HEAVY24)))]; kind = kinds[int(rng.integers(len(kinds)))]; var = variants[int(rng.integers(len(variants)))]
        sa = None
        if kind == 'in':
            c = [x for x in set(s) if x >= 4]; sa = int(c[int(rng.integers(len(c)))])
        b = build(rng, s, kind, sa, **var)
        if b is None: continue
        C, P, Pp, n = b
        one('%s %s %s %s' % (str(s).replace(' ', ''), kind, sa, ','.join('%s=%s' % kv for kv in var.items())), C, P, Pp, n, st)
    print('END refd2 seed %d: multisets counted %d (each over all 16777216 signings, every divisor); failed assertions %d; Statement 2 (d) asserted %d times (a multiset, a level i and A or A\'); the largest |S \\ S_5| %d; multisets with S_5 not empty %d; not heavy %d; outside Statements 2 and 3 %d; with a value taken twice %d; pairs of a multiset and a divisor for the sentence on S\' %d; %.0f s' % (
        seed, st['n'], st['fails'], st['d2'], st['max'], st['withS5'], st['nh'], st['other'], st['twice'], st['q2'], time.time() - t0))
