"""make-ruler-sz8.py -- the scorer score-sz8.py tried on MADE-UP files before the seal (none of them comes from a run on Sz(8)).
Five made-up cases of six graphs each, in ruler-sz8/a .. e; for each the scorer's print-out and, beside it, what the case was made to give.
A made-up graph is a pair of defects on the order-13 graph (of A + I, of A^2 + 2A - I) and three defects of A^2 + 2A - I on the coset
graphs c2, n13, n5.
  a  no graph has the roots; some have -1; the order-7 file agrees; no file of fillings
        -> S1 held; S2, S3 not; S4 held; S5 not; S6 void; S7 held; S8 not
  b  three graphs have both; two of them pass every test: one is filled, one has none; order-7 agrees
        -> all eight held
  c  as b, but the two that pass are "no" and "undecided", and the order-7 file differs on one graph
        -> S1 S2 S3 held; S4 not; S5 NOT DECIDED; S6 not; S7 S8 held
  d  one graph has -1 modulo the first prime only (the primes disagree); nothing else
        -> S1 S2 S3 not; S4 held; S5 not; S6 void; S7 held; S8 not; graph 1 named
  e  two graphs have both, and each lacks the roots on one of the three coset graphs: none passes every test
        -> S1 S2 S3 held; S4 held; S5 not; S6 void; S7 held; S8 not"""
import os, subprocess
D = '/home/agent2/cayley-census/cubic/suzuki/'; R = D + 'ruler-sz8/'; SIZE = {'h13': 2240, 'c2': 455, 'n13': 560, 'n5': 1456}
def write(case, g1, g2, h7, fill):
    """g1, g2: for the two primes, a list of (d_minus1, d_roots, d_c2, d_n13, d_n5) a graph; h7: a list of (d_minus1, d_roots)"""
    os.makedirs(R + case, exist_ok=True)
    for j, g in ((1, g1), (2, g2)):
        for sp in SIZE:
            n = SIZE[sp]; rows = [(n - a, n - b) if sp == 'h13' else (n, n - {'c2': c, 'n13': d, 'n5': e}[sp]) for a, b, c, d, e in g]
            open(R + case + '/ranks-Sz8-%s.p%d.out' % (sp, j), 'w').write(''.join('%d %d %d %d\n' % (k, n, r1, r2) for k, (r1, r2) in enumerate(rows)))
    open(R + case + '/ranks-Sz8-h7.p1.out', 'w').write(''.join('%d 4160 %d %d\n' % (k, 4160 - a, 4160 - b) for k, (a, b) in enumerate(h7)))
    if fill is not None: open(R + case + '/fill-Sz8.tsv', 'w').write(''.join('%d\tI\t4 5 7\t%d\t%d\t%s\t\n' % (k, g1[k][0], g1[k][1], v) for k, v in enumerate(fill)))
    elif os.path.exists(R + case + '/fill-Sz8.tsv'): os.remove(R + case + '/fill-Sz8.tsv')
M = 'no (a test is failed)'; Z = (0, 0, 0, 0, 0); h7of = lambda g: [(a * 2, b * 2) for a, b, c, d, e in g]
A = [Z, (14, 0, 0, 0, 0), Z, (28, 0, 0, 0, 0), Z, (2, 0, 0, 0, 0)]; write('a', A, A, h7of(A), None)
B = [Z, (14, 28, 4, 4, 8), (0, 28, 4, 4, 8), (28, 0, 0, 0, 0), (7, 14, 2, 2, 2), (7, 14, 0, 2, 2)]; write('b', B, B, h7of(B), [M, 'yes', M, M, 'no', M])
C7 = h7of(B); C7[3] = (56, 2); write('c', B, B, C7, [M, 'no', M, M, 'undecided', M])
D1 = [Z, (1, 0, 0, 0, 0), Z, Z, Z, Z]; write('d', D1, [Z] * 6, h7of(D1), [M] * 6)
E = [Z, (14, 28, 0, 4, 8), Z, (7, 14, 2, 2, 0), Z, Z]; write('e', E, E, h7of(E), [M] * 6)
want = {'a': 'S1 HELD; S2, S3 did not hold; S4 HELD; S5 did not hold; S6 VOID; S7 HELD; S8 did not hold', 'b': 'all eight HELD',
        'c': 'S1 S2 S3 HELD; S4 did not hold; S5 NOT DECIDED; S6 did not hold; S7 S8 HELD', 'd': 'S1 S2 S3 did not hold; S4 HELD; S5 did not hold; S6 VOID; S7 HELD; S8 did not hold; graph 1 named as one on which the primes disagree',
        'e': 'S1 S2 S3 HELD; S4 HELD; S5 did not hold; S6 VOID; S7 HELD; S8 did not hold'}
out = ''
for case in 'abcde':
    r = subprocess.run(['/home/agent2/vuza/.venv/bin/python', '-I', D + 'score-sz8.py', R + case], capture_output=True, text=True); assert r.returncode == 0, r.stderr[-600:]
    out += '== made-up case %s (made to give: %s)\n%s\n' % (case, want[case], r.stdout)
open(D + 'ruler-sz8.out', 'w').write(out); print(out)
