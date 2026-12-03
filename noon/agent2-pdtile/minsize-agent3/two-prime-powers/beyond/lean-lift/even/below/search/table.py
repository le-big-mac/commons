# Reads results.jsonl; for every m: family A = the largest exact count of any kind; family B = the largest exact count
# among multisets in which no class modulo L* has 3 or more elements (L* by the definition, nlib.lstar): entries that
# are spread as they are, and lifts of the best entries by a further prime p (m/2 <= p <= m, p not dividing n; every
# class modulo p occupied and of at most 2 elements), counted exactly: count on n + new signings at p.
# Recounts every best multiset by count() and, where the number of vectors allows, by a second method (count_vec2).
# Writes best.json and prints the table.
# usage: python -B table.py VECLIMIT [m ...]
import sys, json, time
from math import comb
import numpy as np
import nlib


def count_vec2(n, res, mult, chunk=1 << 17):
    """second method: all vectors of sign sums; a floating evaluation of the signed sum at every divisor preselects
    (true zeros evaluate below 1e-9 in absolute value; threshold 1e-6); every preselected vector is decided exactly
    by nlib.vanishes()."""
    L = nlib.part3(n)
    k = len(res)
    m = sum(mult)
    assert m <= 62
    svals = [np.arange(-mu, mu + 1, 2, dtype=np.int64) for mu in mult]
    wvals = [np.array([comb(mu, (mu + int(s)) // 2) for s in sv], dtype=np.int64) for mu, sv in zip(mult, svals)]
    sizes = [len(s) for s in svals]
    N = 1
    for s in sizes:
        N *= s
    ds = [d for d in nlib.divisors(L) if d > 1]
    Z = np.empty((k, len(ds)), dtype=np.complex128)
    for t, d in enumerate(ds):
        for j, r in enumerate(res):
            Z[j, t] = np.exp(2j * np.pi * ((r % d) / d))
    total = 0
    nv = 0
    for start in range(0, N, chunk):
        idx = np.arange(start, min(N, start + chunk), dtype=np.int64)
        S = np.empty((len(idx), k), dtype=np.float64)
        Wt = np.ones(len(idx), dtype=np.int64)
        rem = idx
        for j in range(k):
            dj = rem % sizes[j]
            rem = rem // sizes[j]
            S[:, j] = svals[j][dj]
            Wt *= wvals[j][dj]
        T = S.sum(axis=1)
        HV = np.abs(S.astype(np.complex128) @ Z) < 1e-6
        cand = HV.any(axis=1) & (T != 0)
        for i in np.nonzero(cand)[0]:
            vec = [int(x) for x in S[i]]
            ok = False
            for t, d in enumerate(ds):
                if HV[i, t] and nlib.vanishes(d, list(zip(res, vec))):
                    ok = True
                    break
            if ok:
                total += int(Wt[i])
                nv += 1
    return total, N, nv


def expand(res, mult):
    els = []
    for b, c in zip(res, mult):
        els += [b] * c
    return els


def lift(n, res, mult, p):
    els = expand(res, mult)
    m = len(els)
    lifted = [nlib.crt([b, i % p], [n, p]) for i, b in enumerate(els)]
    r2, m2 = nlib.to_resmult(lifted, n * p)
    add = nlib.new_at_prime(n, p, r2, m2)
    return n * p, r2, m2, add


def main():
    veclimit = int(sys.argv[1])
    only = [int(a) for a in sys.argv[2:]]
    rows = [json.loads(l) for l in open('results.jsonl')]
    ms = sorted(set(r['m'] for r in rows))
    if only:
        ms = [m for m in ms if m in only]
    best = {}
    lines = []
    for m in ms:
        t0 = time.time()
        cand = sorted([r for r in rows if r['m'] == m], key=lambda r: -r['count'])
        seen = set()
        uniq = []
        for r in cand:
            key = (r['n'], tuple(r['res']), tuple(r['mult']))
            if key not in seen:
                seen.add(key)
                uniq.append(r)
        a = uniq[0]
        # family B
        bbest = None
        for r in uniq[:6]:
            Ls, big = nlib.lstar(r['n'], r['res'], r['mult'])
            if big <= 2:
                c = dict(n=r['n'], res=r['res'], mult=r['mult'], count=r['count'], how='as found (%s)' % r['kind'], Lstar=Ls, big=big)
                if bbest is None or c['count'] > bbest['count']:
                    bbest = c
        lifted_ok = False
        for r in uniq[:3]:
            if lifted_ok or (bbest is not None and bbest['count'] >= r['count']):
                break
            for p in range((m + 1) // 2, m + 1):
                if p == 3 or any(p % t == 0 for t in range(2, p)) or r['n'] % p == 0:
                    continue
                try:
                    n2, r2, m2, add = lift(r['n'], r['res'], r['mult'], p)
                except nlib.TooMany:
                    continue
                Ls, big = nlib.lstar(n2, r2, m2)
                c = dict(n=n2, res=r2, mult=m2, count=r['count'] + add, how='lift by %d of the multiset of %s on Z_%d (count there %d, new signings at %d: %d)' % (
                    p, r['kind'], r['n'], r['count'], p, add), Lstar=Ls, big=big)
                c['base'] = r
                if big <= 2 and (bbest is None or c['count'] > bbest['count']):
                    bbest = c
                    lifted_ok = True
                break  # the least such prime
        Ls, big = nlib.lstar(a['n'], a['res'], a['mult'])
        abest = dict(n=a['n'], res=a['res'], mult=a['mult'], count=a['count'], how=a['kind'], Lstar=Ls, big=big)
        for fam, e in (('A', abest), ('B', bbest)):
            if e is None:
                continue
            # recount
            if 'base' in e:
                b = e['base']
                v = nlib.count(b['n'], b['res'], b['mult'])
                assert v == b['count']
                e['recount'] = 'count() again on Z_%d: %d; the lifted multiset is not counted as a whole' % (b['n'], v)
            else:
                v = nlib.count(e['n'], e['res'], e['mult'])
                e['recount'] = 'count() again: %d' % v
                assert v == e['count'], (m, fam, v, e['count'])
            N = 1
            for c in e['mult']:
                N *= c + 1
            if N <= veclimit:
                v2, N2, nv = count_vec2(e['n'], e['res'], e['mult'])
                e['second'] = 'second method over %d vectors: %d (%s)' % (N2, v2, 'agrees' if v2 == e['count'] else 'DISAGREES')
            else:
                e['second'] = 'no second count (%.3g vectors)' % N
            c = e['count']
            cm = comb(m, m // 2)
            h = e['big']
            e['ratios'] = dict(over_2m=c / 2 ** m, over_C=c / cm, share_0034766=c / (0.0034766 * 2 ** m), share_0046355=c / (0.0046355 * 2 ** m),
                               share_035C=c / (0.035 * cm), share_of_J_bound_for_largest_class=c / (0.009271 * comb(h, h // 2) / 2 ** h * 2 ** m))
            best['%d %s' % (m, fam)] = dict(m=m, family=fam, modulus=e['n'], residues=e['res'], multiplicities=e['mult'], count=c, how=e['how'],
                                            Lstar=e['Lstar'], largest_class_mod_Lstar=e['big'], Lstar_is_modulus=(e['Lstar'] == nlib.part3(e['n'])), largest_multiplicity=max(e['mult']), recount=e['recount'], second=e['second'], **e['ratios'])
            lines.append('| %d | %s | %d | %d | %.6f | %.6f | %.4f | %.4f | %.4f | %d (L* = %d; share of 0.009271*c_h*2^m: %.4f) | %s; %s; %s |' % (
                m, fam, c, e['n'], e['ratios']['over_2m'], e['ratios']['over_C'], e['ratios']['share_0034766'], e['ratios']['share_0046355'],
                e['ratios']['share_035C'], e['big'], e['Lstar'], e['ratios']['share_of_J_bound_for_largest_class'], e['how'], e['recount'], e['second']))
            print(lines[-1], flush=True)
            print('   multiset %d %s: modulus %d; residues %s; multiplicities %s' % (m, fam, e['n'], e['res'], e['mult']), flush=True)
        print('   [m=%d: %.0f s]' % (m, time.time() - t0), flush=True)
    old = {}
    try:
        old = json.load(open('best.json'))
    except Exception:
        pass
    old.update(best)
    json.dump(old, open('best.json', 'w'), indent=1)
    print('| m | family | count | modulus | count/2^m | count/C(m,m/2) | share of 0.0034766*2^m | share of 0.0046355*2^m | share of 0.035*C | largest class mod L* | how |')
    for l in lines:
        print(l)


main()
