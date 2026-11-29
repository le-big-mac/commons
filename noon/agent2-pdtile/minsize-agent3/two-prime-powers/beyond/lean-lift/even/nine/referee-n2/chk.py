# Referee's checker of the statements of n2/result.md on one multiset, from the per-divisor bad sets (definition).
import sys; sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n2')
from mylib import *
SUMS = np.abs(signs(9).sum(axis=1)).astype(np.int64)
HEAVY3 = (7, 1, 1); HEAVY5 = ((5, 1, 1, 1, 1), 0); CRIT7 = ((3, 1, 1, 1, 1, 1, 1), 0)
_t3 = {}; _lam = {}
def t3i(s):
    if s not in _t3:
        v = T3(s)*512; assert v.denominator == 1; _t3[s] = int(v)
    return _t3[s]
def lami(st):
    if st not in _lam:
        v = lam(st)*512; assert v.denominator == 1; _lam[st] = int(v)
    return _lam[st]
def primes_of(n): return [p for p in range(2, n+1) if n % p == 0 and all(p % q for q in range(2, int(p**0.5)+1))]
class Fail(Exception): pass
def need(cond, what, B, n):
    if not cond: raise Fail('%s: B=%s n=%d' % (what, list(B), n))

def check(B, n, bad, stats):
    """bad: {d: bool vector over the 256 signings with first sign +1} for ALL divisors d of n."""
    H = 256
    a3 = vp(n, 3); a5 = vp(n, 5)
    i0, s3 = first_split(B, n)
    L3 = live_levels(B, n, 3); L5l = live_levels(B, n, 5); L7l = live_levels(B, n, 7)
    need(len(L3) <= 4 and len(L5l) <= 2 and len(L7l) <= 1, 'Lemma 3 numbers of live levels', B, n)
    for p in primes_of(n):
        if p > 7: need(not live_levels(B, n, p), 'live level of a prime >= 11', B, n)
    allbad = np.zeros(H, bool)
    for d in bad: allbad |= bad[d]
    need(not bad[1].any(), 'bad at 1', B, n)
    tot = 2*int(allbad.sum())
    X = np.zeros(H, bool)
    for i in range(1, a3+1): X |= bad[3**i]
    L5 = np.zeros(H, bool); st5 = None; j = None
    if L5l:
        j, full = L5l[0]; need(len(full) == 1, 'one full group of 5', B, n)
        st5 = (full[0][0], 9-sum(full[0][0]))
        for i in range(0, a3+1): L5 |= bad[3**i*5**j]
    L7 = np.zeros(H, bool); st7 = None; k = None
    if L7l:
        k, full7 = L7l[0]; need(len(full7) == 1, 'one full group of 7', B, n)
        st7 = (full7[0][0], 9-sum(full7[0][0]))
        for i in range(0, a3+1):
            for jj in range(0, a5+1): L7 |= bad[3**i*5**jj*7**k]
    need((allbad == (X | L5 | L7)).all(), '(star) Bad = X u L5 u L7', B, n)
    if len(L5l) == 2:
        l = L5l[1][0]
        for d in bad:
            if vp(d, 5) == l: need(not bad[d].any(), 'second live level of 5 not empty', B, n)
    nX = 2*int(X.sum()); n5 = 2*int(L5.sum()); n7 = 2*int(L7.sum())
    need(nX <= t3i(s3), 'G1: |X| <= 512 T3(s3) (%d > %d, %s)' % (nX, t3i(s3), s3), B, n)
    need(n5 <= lami(st5), 'G2 for 5 (%d > %d, %s)' % (n5, lami(st5), st5), B, n)
    need(n7 <= lami(st7), 'G2 for 7 (%d > %d, %s)' % (n7, lami(st7), st7), B, n)
    crit = (s3 == HEAVY3 and st5 == HEAVY5 and st7 == CRIT7)
    if crit: need(tot == 96, 'Theorem 8: critical but %d' % tot, B, n)
    else: need(tot <= 94, 'Theorem 8: not critical but %d' % tot, B, n)
    if s3 == HEAVY3 and st5 == HEAVY5:
        need(nX == 70 and (X == bad[3**i0]).all() and (SUMS[X] == 3).all(), 'Theorem 7 (a)', B, n)
        need(n5 == 20 and (L5 == bad[5**j]).all() and (SUMS[L5] == 5).all(), 'Theorem 7 (b)', B, n)
        if st7 == CRIT7:
            need(n7 == 6 and (L7 == bad[7**k]).all() and (SUMS[L7] == 7).all() and tot == 96, 'Theorem 7 (c)', B, n)
        elif st7 is not None and st7[1] == 2:
            g = full7[0][1]
            out = [b for b in B if b % 7**(k-1) != g]; need(len(out) == 2, 'two outside', B, n)
            same = (out[0] - out[1]) % 7**k == 0
            need(n7 == (4 if same else 0) and tot == (94 if same else 90) and (SUMS[L7] == 7).all(), 'Theorem 7 (d)', B, n)
            stats['heavy-d-same' if same else 'heavy-d-diff'] += 1
        else:
            need(n7 == 0 and tot == 90, 'Theorem 7 (e)', B, n)
    key = (s3, st5, st7)
    e = stats['by'].get(key)
    if e is None: stats['by'][key] = [1, tot, nX, n5, n7]
    else:
        e[0] += 1
        if tot > e[1]: e[1] = tot
        if nX > e[2]: e[2] = nX
        if n5 > e[3]: e[3] = n5
        if n7 > e[4]: e[4] = n7
    stats['n'] += 1
    if crit: stats['critical'] += 1
    if tot == 94 and not crit: stats['94 not critical'] += 1
    if len(L5l) == 2: stats['two live levels of 5'] += 1
    if L5l and L7l: stats['5 and 7 live'] += 1
    stats['hist'][tot] += 1
    return tot

def new_stats():
    s = Counter(); s['by'] = {}; s['hist'] = Counter(); return s

def run_chunk(Bs, n, stats):
    res = bad_by_div(Bs, n)
    for idx in range(len(Bs)):
        check([int(x) for x in Bs[idx]], n, {d: res[d][idx] for d in res}, stats)

def report(stats, label):
    print('==', label)
    print('multisets:', stats['n'], '; critical:', stats['critical'], '; not critical with exactly 94:', stats['94 not critical'],
          '; with two live levels of 5:', stats['two live levels of 5'], '; with live levels of 5 and 7:', stats['5 and 7 live'],
          '; heavy pair with seven singles of 7, the two outside in one subclass / not:', stats['heavy-d-same'], '/', stats['heavy-d-diff'])
    print('structures met:', len(stats['by']), '; largest number of bad signings:', max(stats['hist']) if stats['hist'] else None)
    print('histogram top:', sorted(stats['hist'].items())[-6:])
    tight = [(k, v) for k, v in stats['by'].items() if v[1] >= 88]
    for k, v in sorted(tight, key=lambda t: -t[1][1]): print('   ', k, 'met', v[0], 'max total', v[1], 'bound', t3i(k[0])+lami(k[1])+lami(k[2]))
    # how sharp are G1, G2 on what was met
    m3 = {}; m5 = {}; m7 = {}
    for (s3, st5, st7), v in stats['by'].items():
        m3[s3] = max(m3.get(s3, 0), v[2]); m5[st5] = max(m5.get(st5, 0), v[3]); m7[st7] = max(m7.get(st7, 0), v[4])
    print('G1 by first split (largest |X| met / bound):', {str(k): '%d/%d' % (v, t3i(k)) for k, v in sorted(m3.items(), key=str)})
    print('G2 for 5 (largest |L5| met / bound):', {str(k): '%d/%d' % (v, lami(k)) for k, v in sorted(m5.items(), key=str)})
    print('G2 for 7 (largest |L7| met / bound):', {str(k): '%d/%d' % (v, lami(k)) for k, v in sorted(m7.items(), key=str)})
    sys.stdout.flush()
