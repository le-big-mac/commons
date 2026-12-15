# rings2.py C P K H [SECONDS] [part=i/n] : rings.py with three things more, for the cases that are too large for it (see below, AFTER the
# account of the sieve, which is rings.py's word for word).
# rings.py C P K H [SECONDS] : every graph made of C RINGS of P points (P a prime) with K neighbours at every point: which can be packed with
# crosses in H layers?  A ring is a set of P points that one symmetry of the graph turns round (x -> x + 1 modulo P in every ring at once).
# The Coxeter graph is such a graph (four rings of 7, three neighbours), which is the reason for looking at four rings of 23.
#   The graph: for each ring a a set L_a = -L_a of jumps inside it (0 not among them), for each two rings a < b a set M_ab of jumps from
#   ring a to ring b: (x, a) ~ (x + l, a), (x, a) ~ (x + m, b).  |L_a| + sum over b of |M_ab| = K.  The pattern of the sizes must join all
#   the rings (else the graph falls into parts with fewer rings).  Shifting the rings brings 0 into every M_ab of a tree that joins the rings.
#   Its eigenvalues are those of P tables of C by C: B_j[a][a] = sum of w^(j l), B_j[a][b] = sum of w^(j m) (a < b), w = exp(2 pi i/P).  B_0 is
#   the table of the sizes.  The tables with j not 0 go over into one another under the symmetries of the field of the P-th roots of unity,
#   so a number that is not in that field (or is rational) is an eigenvalue of one of them only if it is one of ALL of them.
#   A packing in H layers needs the numbers -1 - 2 cos(i pi/(H + 1)), i = 1..H, among the eigenvalues (H <= 6).  So for every needed number v:
#   v is an eigenvalue of B_0, or det(B_1 - v) = 0.  That is the sieve; it is run on every graph, in batches.
#   What passes: the whole spectrum is checked, then an exact cover search with a time limit, then a mixed-integer program
#   (cover, program and check below).  A packing found is checked from the definition.
#   MORE THAN rings.py:
#   (1) THE TRACES.  Let q be the product of x - v over the numbers v left to the sieve (those that are no eigenvalues of B_0); they come in
#       whole families of conjugates, so q has rational coefficients.  If there are C of them, q IS the polynomial of every B_j with j not 0;
#       if C - 1, that polynomial is q(x)(x - nu_j).  Either way tr(B_j^2) is known from tr(B_j): tr(B_j^2) = p2 + (tr(B_j) - p1)^2, with p1,
#       p2 the sums of the roots of q and of their squares (for C numbers: tr(B_j) = p1 and tr(B_j^2) = p2).  Summed over j = 1..P-1, with
#       sum over all j of tr(B_j^2) = P C K, sum of tr(B_j) = 0 and sum of tr(B_j)^2 = P F, where F = sum over x of f(x)^2 and f(x) is the
#       number of rings a with x in L_a, this gives (t = sum of the |L_a|, s = sum of the squares of the entries of B_0)
#           P F = P C K - s + t^2 - 2 p1 t - (P - 1)(p2 + p1^2)        (C - 1 numbers left),
#       and F must be a whole number, at least t, of the parity of t, and at most what the sizes allow.  A pattern that fails is RULED OUT
#       BY THE TRACES; in one that passes only the choices of the L_a with that F are made into graphs.
#   (2) THE MULTIPLIERS.  Multiplying all jumps by the same number u (not 0 modulo P) gives an isomorphic graph and keeps 0 in the sets of
#       the tree.  So in one set (a set of the tree with two jumps or more, else an L_a) the jump 1 is put.
#   (3) PARTS.  With part=i/n only every n-th batch is run (those with number i modulo n): n processes share a case.
#   THE MARGIN: a graph passes the sieve only if every determinant of the sieve is 0 (here: less than 1e-7).  For a graph that fails, the
#   largest of its determinants says by how much; the least of these over all graphs of a run is printed at the end.  The reckoning is in
#   floating point with errors far below it.
import sys, math, time, itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix
sys.setrecursionlimit(100000)
class TimeUp(Exception): pass
def cover(nbr, h, limit):
    N = len(nbr); cells = [(v, z) for v in range(N) for z in range(1, h + 1)]
    Y = {c: [c] + [(u, c[1]) for u in nbr[c[0]]] + [(c[0], z) for z in (c[1] - 1, c[1] + 1) if 1 <= z <= h] for c in cells}
    X = {c: set() for c in cells}
    for o, items in Y.items():
        for it in items: X[it].add(o)
    t0 = time.time(); sol = []; count = [0]
    def select(r):
        cols = []
        for j in Y[r]:
            for i in X[j]:
                for k in Y[i]:
                    if k != j: X[k].remove(i)
            cols.append(X.pop(j))
        return cols
    def deselect(r, cols):
        for j in reversed(Y[r]):
            X[j] = cols.pop()
            for i in X[j]:
                for k in Y[i]:
                    if k != j: X[k].add(i)
    def solve():
        if not X: return True
        count[0] += 1
        if count[0] % 200 == 0 and time.time() - t0 > limit: raise TimeUp()
        c = min(X, key=lambda c: len(X[c]))
        for r in sorted(X[c]):
            sol.append(r); cols = select(r)
            if solve(): return True
            deselect(r, cols); sol.pop()
        return False
    try: return ('yes', sorted(sol)) if solve() else ('no', None)
    except TimeUp: return 'undecided', None
def program(nbr, h, limit):
    N = len(nbr); idx = lambda v, z: v * h + (z - 1); rows = []; cols = []
    for v in range(N):
        for z in range(1, h + 1):
            for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h]: rows.append(idx(v, z)); cols.append(idx(*c))
    A = coo_matrix((np.ones(len(rows)), (rows, cols)), shape=(N * h, N * h)).tocsr()
    res = milp(np.zeros(N * h), constraints=LinearConstraint(A, 1, 1), integrality=np.ones(N * h), bounds=Bounds(0, 1), options={'time_limit': limit})
    if res.status == 0: return 'yes', [(v, z) for v in range(N) for z in range(1, h + 1) if res.x[idx(v, z)] > 0.5]
    return ('no' if res.status == 2 else 'undecided'), None
def check(nbr, h, code):
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
C = int(sys.argv[1]); P = int(sys.argv[2]); K = int(sys.argv[3]); H = int(sys.argv[4]); LIMIT = float(sys.argv[5]) if len(sys.argv) > 5 else 30.0
IPART, NPART = [int(x) for x in next((o[5:] for o in sys.argv[6:] if o.startswith('part=')), '0/1').split('/')]; assert 0 <= IPART < NPART
NOTRACE = 'notrace' in sys.argv[6:]; TESTNEED = next((o[5:] for o in sys.argv[6:] if o.startswith('need=')), None)       # for tests only: see compare-rings2.sh
SIEVEALL = 'sieveall' in sys.argv[6:]; MAXFULL = float(next((o[8:] for o in sys.argv[6:] if o.startswith('maxfull=')), 'inf'))                          # for tests only
NOMULT = 'nomult' in sys.argv[6:]; DRY = 'dry' in sys.argv[6:]        # nomult: no 1 is put (to hold the counts against rings.py's); dry: the patterns and their counts only
assert all(P % d for d in range(2, int(P ** 0.5) + 1)) and P > 2 and K <= P - 1 and 3 <= H <= 6
NEED = [-1 - 2 * math.cos(i * math.pi / (H + 1)) for i in range(1, H + 1)]; w = np.exp(2j * np.pi / P); t0 = time.time(); CHUNK = 200000
if TESTNEED: NEED = [float(x) for x in TESTNEED.split(',')]; assert len(set(NEED)) == len(NEED)
pairs = [(a, b) for a in range(C) for b in range(a + 1, C)]
def sym_sets(size): return [tuple(sorted(sum(([x, P - x] for x in c), []))) for c in itertools.combinations(range(1, (P + 1) // 2), size // 2)]
SUB = {}; SUB0 = {}; SYM = {}
def subs(m, with0):
    d = SUB0 if with0 else SUB
    if m not in d:
        sets = [(0,) + c for c in itertools.combinations(range(1, P), m - 1)] if with0 else list(itertools.combinations(range(P), m))
        d[m] = (sets, np.array([sum(w ** x for x in s) for s in sets]))
    return d[m]
def syms(l):
    if l not in SYM:
        sets = sym_sets(l); SYM[l] = (sets, np.array([sum(w ** x for x in s).real for s in sets]))
    return SYM[l]
# ---- the patterns of sizes: l_a even, m_ab >= 0, every ring with K neighbours, the rings joined
patterns = []
def rec(i, m, row):
    if i == len(pairs):
        l = [K - row[a] for a in range(C)]
        if all(x >= 0 and x % 2 == 0 and x <= P - 1 for x in l):
            seen = {0}; stack = [0]
            while stack:
                a = stack.pop()
                for (x, y), v in zip(pairs, m):
                    if v and a in (x, y):
                        o = y if a == x else x
                        if o not in seen: seen.add(o); stack.append(o)
            if len(seen) == C: patterns.append((tuple(l), tuple(m)))
        return
    a, b = pairs[i]
    for v in range(0, min(K - row[a], K - row[b], P) + 1):
        row[a] += v; row[b] += v; rec(i + 1, m + [v], row); row[a] -= v; row[b] -= v
rec(0, [], [0] * C)
# rings may be renamed: keep one pattern of each kind
def canon(l, m):
    best = None
    for perm in itertools.permutations(range(C)):
        ll = tuple(l[perm[a]] for a in range(C)); mm = tuple(m[pairs.index(tuple(sorted((perm[a], perm[b]))))] for a, b in pairs)
        if best is None or (ll, mm) < best: best = (ll, mm)
    return best
patterns = sorted({canon(l, m) for l, m in patterns})
print('%d rings of %d points, %d neighbours, %d layers: %d patterns of sizes that join the rings (one of each kind under renaming the rings) (%.0f s)' % (C, P, K, H, len(patterns), time.time() - t0), flush=True)
total = 0; passed_all = 0; found = 0; res = {'yes': 0, 'no': 0, 'undecided': 0}; margin = float('inf'); ruled = 0; ruledpat = 0; made = 0; with1 = 0; skipped = 0
for l, m in patterns:
    B0 = np.zeros((C, C))
    for a in range(C): B0[a, a] = l[a]
    for (a, b), v in zip(pairs, m): B0[a, b] = B0[b, a] = v
    ev0 = np.linalg.eigvalsh(B0); sieve = [v for v in NEED if SIEVEALL or np.min(np.abs(ev0 - v)) > 1e-9]
    # a tree that joins the rings: its M_ab are taken with 0 in them
    tree = set(); seen = {0}; grow = True
    while grow:
        grow = False
        for (a, b), v in zip(pairs, m):
            if v and ((a in seen) != (b in seen)): tree.add((a, b)); seen.update((a, b)); grow = True
    slots = [['L', a, syms(l[a])] for a in range(C) if l[a]] + [['M', ab, subs(v, ab in tree)] for ab, v in zip(pairs, m) if v]
    full = math.prod(len(s[2][0]) for s in slots); total += full
    if full > MAXFULL: skipped += full; continue
    # (1) the traces
    t_ = sum(l); s_ = float((B0 ** 2).sum()); Fneed = None; okp = True
    if sieve and len(sieve) >= C - 1 and not NOTRACE:
        p1 = sum(sieve); p2 = sum(v * v for v in sieve)
        if len(sieve) > C: okp = False                 # more numbers than a matrix of C rows has eigenvalues
        elif len(sieve) == C: okp = abs(-t_ - (P - 1) * p1) < 1e-7 and abs(P * C * K - s_ - (P - 1) * p2) < 1e-7
        else:
            Fq = (P * C * K - s_ + t_ * t_ - 2 * p1 * t_ - (P - 1) * (p2 + p1 * p1)) / P; ls = [x for x in l if x]; fmax = sum(sum(1 for z in ls if z > x) ** 2 for x in range(P - 1))
            okp = abs(Fq - round(Fq)) < 1e-7 and t_ <= round(Fq) <= fmax and (round(Fq) - t_) % 2 == 0
            if okp: Fneed = int(round(Fq))
    if not okp:
        ruled += full; ruledpat += 1; print('   sizes inside the rings %s, between them %s: %d graphs; numbers left to the sieve: %d of %d; RULED OUT BY THE TRACES' % (list(l), list(m), full, len(sieve), len(NEED)), flush=True); continue
    # (2) the multipliers: a 1 in one set
    cand = [i for i, sl in enumerate(slots) if sl[0] == 'M' and sl[1] in tree and len(sl[2][0][0]) >= 2] or [i for i, sl in enumerate(slots) if sl[0] == 'L']
    if cand and not NOMULT:
        sets, vals = slots[cand[0]][2]; keep = [q for q, st in enumerate(sets) if 1 in st]; slots[cand[0]][2] = ([sets[q] for q in keep], vals[keep])
    IND = [np.array([[1 if x in st else 0 for x in range(P)] for st in sl[2][0]]) for sl in slots if sl[0] == 'L']
    sizes = [len(s[2][0]) for s in slots]; count = math.prod(sizes)
    if DRY: made += count; print('   sizes inside the rings %s, between them %s: %d graphs, %d after a 1 is put in one set%s; numbers left to the sieve: %d of %d' % (list(l), list(m), full, count, '' if Fneed is None else ' (the traces ask for F = %d)' % Fneed, len(sieve), len(NEED)), flush=True); continue
    hits = []
    for lo in range(0, count, CHUNK):
        if (lo // CHUNK) % NPART != IPART: continue
        idx = np.arange(lo, min(count, lo + CHUNK)); rem = idx.copy(); which = []
        for sz in sizes: which.append(rem % sz); rem = rem // sz
        if Fneed is not None:                          # only the choices of the L_a with the F that the traces ask for
            fs = np.zeros((len(idx), P), dtype=np.int64); li = 0
            for (kind, where, (sets, vals)), q in zip(slots, which):
                if kind == 'L': fs += IND[li][q]; li += 1
            good = (fs * fs).sum(axis=1) == Fneed
            if not good.any(): continue
            idx = idx[good]; which = [q[good] for q in which]
        made += len(idx); B = np.zeros((len(idx), C, C), dtype=complex)
        for (kind, where, (sets, vals)), q in zip(slots, which):
            if kind == 'L': B[:, where, where] = vals[q]
            else: B[:, where[0], where[1]] = vals[q]; B[:, where[1], where[0]] = np.conj(vals[q])
        worst = np.zeros(len(idx))
        for v in sieve: worst = np.maximum(worst, np.abs(np.linalg.det(B - v * np.eye(C)[None])))
        ok = worst < 1e-7
        if (~ok).any(): margin = min(margin, float(worst[~ok].min()))
        for r in np.nonzero(ok)[0]: hits.append([int(q[r]) for q in which])
    if NOMULT and cand: with1 += sum(1 for h in hits if 1 in slots[cand[0]][2][0][h[cand[0]]])
    if TESTNEED: passed_all += len(hits)
    for h in ([] if TESTNEED else hits):
        passed_all += 1; N = C * P; nbr = [[] for _ in range(N)]
        for (kind, where, (sets, vals)), q in zip(slots, h):
            for x in range(P):
                if kind == 'L':
                    for j in sets[q]: nbr[where * P + x].append(where * P + (x + j) % P)
                else:
                    for j in sets[q]: nbr[where[0] * P + x].append(where[1] * P + (x + j) % P); nbr[where[1] * P + (x + j) % P].append(where[0] * P + x)
        assert all(len(r) == K and len(set(r)) == K for r in nbr)
        A = np.zeros((N, N))
        for v, r in enumerate(nbr): A[v, r] = 1
        ev = np.linalg.eigvalsh(A)
        if not all(np.min(np.abs(ev - x)) < 1e-7 for x in NEED): continue
        ans, cd = cover(nbr, H, LIMIT)
        if ans == 'undecided': ans, cd = program(nbr, H, LIMIT * 4)
        res[ans] += 1
        if ans == 'yes':
            assert check(nbr, H, cd); found += 1
            if found <= 12: print('   A PERFECT PACKING IN %d LAYERS (%d centres, checked from the definition): inside the rings %s, between them %s' % (H, len(cd), [(s[1], s[2][0][q]) for s, q in zip(slots, h) if s[0] == 'L'], [(s[1], s[2][0][q]) for s, q in zip(slots, h) if s[0] == 'M']), flush=True)
    print('   sizes inside the rings %s, between them %s: %d graphs, %d after a 1 is put in one set%s; numbers left to the sieve: %d of %d; pass the sieve: %d (%.0f s)' % (list(l), list(m), full, count, '' if Fneed is None else ' (the traces ask for F = %d)' % Fneed, len(sieve), len(NEED), len(hits), time.time() - t0), flush=True)
print('%d rings of %d points, %d neighbours, %d layers%s: %d graphs in all, in %d patterns; ruled out by the traces: %d graphs in %d patterns; put through the sieve here: %d; pass the sieve: %d; with a packing: %d; none: %d; not decided: %d; the least margin by which a graph fails the sieve: %.3g%s'
      % (C, P, K, H, '' if NPART == 1 else ' (part %d of %d)' % (IPART + 1, NPART), total, len(patterns), ruled, ruledpat, made, passed_all, res['yes'], res['no'], res['undecided'], margin, ('; of those that pass, with a 1 in the chosen set: %d' % with1 if NOMULT else '') + ('; PASSED OVER (maxfull): %d graphs' % skipped if skipped else '')))
