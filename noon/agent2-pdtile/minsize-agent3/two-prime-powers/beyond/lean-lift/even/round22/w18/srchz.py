"""W18: a search for a large |Z(C)| among multisets of eighteen elements whose residues modulo a power of 3 are held
(so the 3-tree is held) and whose residues modulo m (prime to 3) move.  Every value is an exact count (w18lib.analyse).
usage: srchz.py NAME M SECONDS SEED [single]   (NAME one of the starts below; M the part of the modulus prime to 3)
A count from below; it bounds nothing from above."""
import sys, time, math
import numpy as np
import w18lib
STARTS = {
 't666':  ([558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381], 81),
 't1422': ([244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691], 81),
 't1044': ([66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468], 81),
 't864':  ([1701, 1701, 3402, 3402, 2703, 2703, 3354, 3354, 1675, 1675, 955, 955, 235, 235, 3890, 3890, 1595, 1595], 27),
}
def crt(r3, q3, rm, m):
    for x in range(r3, q3 * m, q3):
        if x % m == rm: return x
def main():
    name, m, secs, seed = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    single = len(sys.argv) > 5 and sys.argv[5] == 'single'
    rng = np.random.default_rng(seed)
    C0, q3 = STARTS[name]; n = q3 * m
    r3 = [c % q3 for c in C0]
    pp = [q for p, q in w18lib.lib18.ppfac(m)]
    rm = [c % m for c in C0]         # start: the named multiset's residues (reduced modulo m)
    def build(rm): return [crt(r3[i], q3, rm[i], m) for i in range(18)]
    def val(rm):
        r = w18lib.analyse(build(rm), n); return r['Z'], r
    t0 = time.time(); cur, rcur = val(rm); best = cur; nev = 1; seen = {}
    print('start', name, 'n', n, 'Z', cur, {k: rcur[k] for k in ('split', 'E', "Z&S'", 'Z&III', 'Np', 'Z&Np')}, flush=True)
    T = 6.0
    while time.time() - t0 < secs:
        new = list(rm)
        k = int(rng.integers(1, 3))
        for _ in range(k):
            q = pp[int(rng.integers(len(pp)))]; i = int(rng.integers(18))
            if rng.random() < 0.5: tgt = int(rng.integers(q))
            else: tgt = rm[int(rng.integers(18))] % q
            idx = [i]
            if not single or rng.random() < 0.6:
                idx = [j for j in range(18) if C0[j] == C0[i]] if rng.random() < 0.8 else [i]
            for j in idx:
                x = new[j]
                while x % q != tgt: x = (x + m // q) % m      # change the residue modulo q only
                new[j] = x
        v, r = val(new); nev += 1
        if v >= cur or rng.random() < math.exp((v - cur) / T):
            rm, cur, rcur = new, v, r
            if v > best or (v == best and v not in seen):
                best = max(best, v); seen[v] = 1
                C = build(rm)
                print('Z', v, 'n', n, sorted(C), {k: r[k] for k in ('split', 'E', "Z&S'", 'Z&III', 'Np', 'Z&Np', 'Bad-F0')},
                      '5:', w18lib.classes(C, 5), '7:', w18lib.classes(C, 7), 'evals', nev, 'sec %.0f' % (time.time() - t0), flush=True)
    print('END', name, 'n', n, 'best Z', best, 'evaluations', nev, flush=True)
main()
