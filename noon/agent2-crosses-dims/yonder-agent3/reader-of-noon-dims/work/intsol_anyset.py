# intsol_check.py (the reader's own): a harder test of the ARGUMENT than a search for packings.
# The note's proof never uses that c is 0 or 1, only that it is whole-numbered and bounded (take the prime larger: with |c| <= K,
# p > (a+2)^2 K + a + 2 does for Lemma 2).  So, if the proof is right, then for a finite abelian group, k >= 2 steps and h >= 3 layers
# the equations (A + I) c = 1 have NO solution in whole numbers at all (signs and sizes free).  That is a statement about a lattice and
# can be decided exactly: with u = layer 1, the layers are forced, c(z+1) = 1 - (I + A_G) c(z) - c(z-1), so c(z) = b_z 1 + S_z u with
# S_z a whole-numbered matrix, and a solution is a whole-numbered u with S_(h+1) u = -b_(h+1) 1.  Decided by reducing the columns of
# S_(h+1) to a staircase basis of the lattice they span (Euclid's steps, exact integers) and dividing the right side through it.
# Where a whole-numbered solution exists the program says so: for one layer and two layers with a packing it must; for degree 1 too.
import sys, itertools
NMIN, NMAX, HMAX = (int(x) for x in sys.argv[1:4])
def types(N):
    out = []
    def rec(rem, last, cur):
        if rem == 1: out.append(tuple(cur)); return
        for d in range(2, rem + 1):
            if rem % d == 0 and d % last == 0: rec(rem // d, d, cur + [d])
    rec(N, 1, []); return out
def in_lattice(vectors, target):
    """is target a whole-numbered combination of the vectors?  (lists of python integers)"""
    rows = [list(v) for v in vectors if any(v)]; n = len(target); basis = []
    for j in range(n):
        live = [r for r in rows if r[j] != 0]
        rest = [r for r in rows if r[j] == 0]
        while len(live) > 1:
            live.sort(key=lambda r: abs(r[j])); p = live[0]
            nxt = [p]
            for r in live[1:]:
                f = r[j] // p[j]
                r2 = [x - f * y for x, y in zip(r, p)]
                if r2[j] != 0: nxt.append(r2)
                elif any(r2): rest.append(r2)
            live = nxt
        if live: basis.append((j, live[0]))
        rows = rest
    assert not rows
    t = list(target)
    for j, r in basis:
        if t[j] % r[j]: return False
        f = t[j] // r[j]; t = [x - f * y for x, y in zip(t, r)]
    return not any(t)
# self-test of in_lattice
assert in_lattice([[2, 0], [0, 3]], [4, 9]) and not in_lattice([[2, 0], [0, 3]], [1, 0]) and in_lattice([[2, 1], [1, 2]], [3, 3]) and not in_lattice([[2, 1], [1, 2]], [1, 0]) and in_lattice([[6, 0], [4, 0]], [2, 0]) and not in_lattice([[6, 0], [4, 0]], [2, 1])
res = {}; examples = []; ngs = 0
for N in range(NMIN, NMAX + 1):
    for t in types(N):
        el = list(itertools.product(*[range(d) for d in t])); ix = {e: i for i, e in enumerate(el)}
        neg = lambda e: tuple((-x) % d for x, d in zip(e, t))
        atoms = sorted(set(tuple(sorted((e, neg(e)))) for e in el[1:]))
        if len(sys.argv) > 4 and sys.argv[4] == 'anyset': atoms = [(e,) for e in el[1:]]      # every set of non-zero steps, closed under negation or not
        for r in range(1, len(atoms) + 1):
            for sub in itertools.combinations(atoms, r):
                S = sorted(set(s for at in sub for s in at)); k = len(S); a = k + 1; ngs += 1
                NG = [[0] * N for _ in range(N)]
                for i, e in enumerate(el):
                    NG[i][i] = 1
                    for s in S: NG[i][ix[tuple((x + y) % d for x, y, d in zip(e, s, t))]] += 1
                Sprev = [[0] * N for _ in range(N)]; Scur = [[int(i == j) for j in range(N)] for i in range(N)]; bprev, bcur = 0, 0
                for h in range(1, HMAX + 1):
                    # S_(h+1) = -NG S_h - S_(h-1);  b_(h+1) = 1 - a b_h - b_(h-1)
                    Snew = [[-sum(NG[i][l] * Scur[l][j] for l in range(N) if NG[i][l]) - Sprev[i][j] for j in range(N)] for i in range(N)]
                    bnew = 1 - a * bcur - bprev
                    Sprev, Scur, bprev, bcur = Scur, Snew, bcur, bnew
                    cols = [[Scur[i][j] for i in range(N)] for j in range(N)]
                    yes = in_lattice(cols, [-bcur] * N)
                    key = ('degree 1' if k == 1 else 'degree >= 2', 'h = %d' % h if h <= 2 else 'h >= 3')
                    d = res.setdefault(key, [0, 0]); d[0] += 1; d[1] += yes
                    if yes and k >= 2 and h >= 3: examples.append((t, S, h))
                    if yes and k == 1: res.setdefault(('degree 1, solvable, h =', h), [0, 0])[0] += 1
print(('EVERY set of non-zero steps, closed under negation or not (neighbours of x: the x + s).  ' if len(sys.argv) > 4 else '') + 'abelian groups of order %d to %d, every step set (%d pairs), h from 1 to %d: is there a WHOLE-NUMBERED c (any signs, any sizes) with (A + I) c = 1 ?' % (NMIN, NMAX, ngs, HMAX))
for key in sorted(res, key=str): print('   %s: %s' % (' '.join(map(str, key)), ('%d cases, a whole-numbered solution in %d' % tuple(res[key])) if res[key][1] or key[0] != 'degree 1, solvable, h =' else '%d cases' % res[key][0]))
print('degree >= 2 and h >= 3 with a whole-numbered solution (the argument, as I read it, says none): %s' % (examples or 'none'))
