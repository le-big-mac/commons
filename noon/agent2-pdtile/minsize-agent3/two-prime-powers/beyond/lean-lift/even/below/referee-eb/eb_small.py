# referee eb: the given numbers b(m) for small m held against exact counts on small odd moduli (a check from below only:
# no multiset of the families counted may have more bad signings than b(m))
import sys, time
from math import comb
from itertools import combinations_with_replacement

B = [None, 0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394]

def cyclo(d):
    # cyclotomic polynomial Phi_d as a list of integer coefficients (low to high), by division of X^d - 1
    def polydiv(a, b):
        a = a[:]; q = [0] * (len(a) - len(b) + 1)
        for i in range(len(a) - len(b), -1, -1):
            q[i] = a[i + len(b) - 1] // b[-1]
            for j, bj in enumerate(b):
                a[i + j] -= q[i] * bj
        assert not any(a), 'not exact'
        return q
    p = [-1] + [0] * (d - 1) + [1]
    for e in range(1, d):
        if d % e == 0:
            p = polydiv(p, cyclo(e))
    return p

def reductions(n):
    # for each divisor d > 1 of n: for each residue a mod n the vector of X^a mod Phi_d
    out = []
    for d in range(2, n + 1):
        if n % d:
            continue
        phi = cyclo(d); deg = len(phi) - 1
        assert phi[-1] == 1
        vecs = []
        cur = [1] + [0] * (deg - 1)
        pw = []
        for a in range(d):
            pw.append(tuple(cur))
            # multiply by X and reduce
            top = cur[-1]
            cur = [0] + cur[:-1]
            if top:
                cur = [c - top * ph for c, ph in zip(cur, phi[:-1])]
        for a in range(n):
            vecs.append(pw[a % d])
        out.append((d, deg, vecs))
    return out

def bad_count(n, mult, red):
    # mult: dict residue -> multiplicity; exact number of bad signings
    L = 1 + sum(deg for _, deg, _ in red)
    states = {(0,) * L: 1}
    for a, c in mult.items():
        v = (1,) + tuple(x for _, _, vecs in red for x in vecs[a])
        new = {}
        for x in range(-c, c + 1, 2):
            w = comb(c, (c + x) // 2)
            add = tuple(x * t for t in v)
            for s, ws in states.items():
                k = tuple(p + q for p, q in zip(s, add))
                new[k] = new.get(k, 0) + ws * w
        states = new
    bad = 0
    for s, ws in states.items():
        if s[0] == 0:
            bad += ws; continue
        pos = 1
        for _, deg, _ in red:
            if not any(s[pos:pos + deg]):
                bad += ws; break
            pos += deg
    return bad

t0 = time.time()
LIMIT = float(sys.argv[1]) if len(sys.argv) > 1 else 240.0
plan = [(3, 17), (5, 10), (7, 9), (9, 9), (15, 7), (21, 5), (27, 5), (45, 4), (9, 10), (15, 8)]
best = {}
for n, mmax in plan:
    red = reductions(n)
    for m in range(1, mmax + 1):
        if (n, m) in best:
            continue
        if time.time() - t0 > LIMIT:
            print('time limit reached before n = %d, m = %d' % (n, m)); break
        mx = -1; arg = None; cnt = 0
        # multisets containing 0 (badness does not change under translation)
        for rest in combinations_with_replacement(range(n), m - 1):
            mult = {0: 1}
            for a in rest:
                mult[a] = mult.get(a, 0) + 1
            cnt += 1
            bc = bad_count(n, mult, red)
            if bc > mx:
                mx, arg = bc, (0,) + rest
        best[(n, m)] = mx
        print('n = %2d m = %2d: multisets with 0: %7d; most bad signings %6d; given b(m) %6d; %s; at %s; seconds %.0f' % (
            n, m, cnt, mx, B[m], 'ABOVE b(m)' if mx > B[m] else ('equal' if mx == B[m] else 'below'), arg, time.time() - t0), flush=True)
print('summary, largest count met for each m:', {m: max(v for (n, mm), v in best.items() if mm == m) for m in sorted({mm for _, mm in best})})
print('above b(m) anywhere:', [(k, v) for k, v in best.items() if v > B[k[1]]])
print('RESULT: eb_small done')
