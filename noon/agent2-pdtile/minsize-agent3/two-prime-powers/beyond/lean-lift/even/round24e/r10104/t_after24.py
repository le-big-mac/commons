"""R10104, after the referees' reports: the multisets of twenty-four elements of the two reports, recounted over all
16777216 signings by my own counter (cnt24.row: all its assertions), with the list of class sizes modulo 5 (and 25),
and with the smaller set Pi^- of R1084's Statement R (the pairs that have a common d = 3^v e whose two parts are not
both bad at ANY divisor of e), counted from the definition.  ASSERTED: |III°| <= 6 |Pi^-|.  EXPECTED: the referees'
counts, written here from the reports before the run; printed as MET or NOT MET.
Also: the lists modulo 5 of my own multisets c1, c5, c7 (read from built24.out).
usage: t_after24.py"""
import re, time
import numpy as np
import r10lib as L
import cnt24 as C


def sizes(B, q):
    d = {}
    for b in B: d[b % q] = d.get(b % q, 0) + 1
    return sorted(d.values(), reverse=True)


def pi_minus(X, Y, n):
    ds = L.divisors(n); tx = L.bad_table_sparse(X, n, ds); ty = L.bad_table_sparse(Y, n, ds)
    both = {}
    acc = np.zeros((1024, 1024), dtype=bool)
    for d in ds:
        v = L.v3(d)
        if v == 0: continue
        e = d // 3 ** v
        if e not in both:
            b = np.zeros((1024, 1024), dtype=bool)
            for e2 in L.divisors(e): b |= np.outer(tx[e2], ty[e2])
            both[e] = b
        acc |= np.outer(tx[d], ty[d]) & ~both[e]
    acc &= (L.sums(10)[:, None] + L.sums(10)[None, :]) != 0
    return int(acc.sum())


def dbl(ps): return [p for p in ps for _ in (0, 1)]


CASES = [
 ('the lift of r1 (referee r10104a)', 25515, [0, 0, 1, 1, 2, 2, 2, 2, 735, 3655, 3655, 8025, 8505, 13125, 15795, 16822, 16822, 17010, 17010, 20415, 21169, 21169, 22618, 22618],
  dict(total=3175012, Np=23760, III0=65496, Pi=10956)),
 ('h1 (referee r10104a)', 3645, [0, 0, 2, 3, 19, 19, 730, 730, 732, 1468, 1468, 1486, 1486, 1701, 1701, 2189, 2189, 2193, 2242, 2242, 2673, 2918, 2922, 3402],
  dict(total=3179764, Np=28872, III0=65136, Pi=10888)),
 ('h2 (referee r10104a)', 3645, [0, 0, 2, 2, 19, 19, 730, 730, 731, 731, 735, 735, 1215, 1215, 1468, 1468, 1486, 1486, 2190, 2190, 2242, 2242, 2430, 2430],
  dict(total=3176476, Np=25344, III0=65376, Pi=10916)),
 ('n1 (referee r10104b)', 8505, dbl([1464, 1540, 2935, 3160, 3456, 4870, 5105, 6318, 6831, 7535, 8022, 8425]),
  dict(total=3183700, E=381600, S=6736, III0=65136, Np=26072)),
 ('n2 (referee r10104b)', 42525, dbl([13610, 16040, 16527, 18550, 21880, 23328, 26979, 28450, 37180, 37476, 40851, 42445]),
  dict(total=3185236, E=381600, S=6736, III0=65136, Np=27608)),
 ('n3 (referee r10104b)', 467775, dbl([101090, 103600, 112029, 122526, 141185, 186627, 193428, 207280, 382645, 404605, 411175, 466101]),
  dict(total=3185244, E=381600, S=6736, III0=65136, Np=27616)),
]

if __name__ == '__main__':
    for l in open('built24.out'):
        m = re.match(r'(c1|c5|c7) (\[[0-9, ]+\]): (\d+) bad signings on Z_(\d+)', l)
        if m:
            B = [int(x) for x in m.group(2).strip('[]').split(',')]
            print('%s (mine, from built24.out): Z_%s, %s bad signings; class sizes modulo 5: %s' % (m.group(1), m.group(4), m.group(3), sizes(B, 5)), flush=True)
    for name, n, B, exp in CASES:
        t0 = time.time()
        res = C.row(B, n)
        pm = pi_minus(res['X'], res['Y'], n)
        assert res['III0'] <= 6 * pm, (name, res['III0'], pm)
        ok = all(res[k] == v for k, v in exp.items())
        lists = 'class sizes modulo 5: %s' % sizes(B, 5) + ('; modulo 25: %s' % sizes(B, 25) if n % 25 == 0 else '') + ('; modulo 7: %s' % sizes(B, 7) if n % 7 == 0 else '') + ('; modulo 11: %s' % sizes(B, 11) if n % 11 == 0 else '')
        print('%s %s: %s; |Pi^-(X, Y)| = %d, 6 times it %d; %s; EXPECTED %s: %s  [%d s]' % (name, sorted(B), C.line(res), pm, 6 * pm, lists,
              ', '.join('%s %d' % kv for kv in exp.items()), 'MET' if ok else 'NOT MET', time.time() - t0), flush=True)
