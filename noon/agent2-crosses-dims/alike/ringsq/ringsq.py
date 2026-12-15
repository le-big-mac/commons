# ringsq.py C P K H [options] : every graph made of C RINGS of P points (P a prime) with K neighbours at every point: which can be packed with
# crosses in H layers?  The question of ~/crosses-dims/alike/rings2.py, answered faster and in exact arithmetic (the sieve is run by the C
# program ringsq.c modulo the prime Q below).  What is different from rings2.py:
#   (1) THE RING SUMS (a cut on the patterns of sizes, see patterns.py): if s_z(a) is the number of centres of layer z in ring a, then
#       (B_0 + I) s_z + s_(z-1) + s_(z+1) = P 1 in whole numbers between 0 and P, with the sums that the count fixes.  A pattern without
#       such numbers is left out.
#   (2) EVERY NEEDED NUMBER MUST BE AN EIGENVALUE OF B_1 (not "of B_0 or of B_1").  For H = 3 (the numbers -1, -1 + r, -1 - r with r the
#       square root of 2): the packing gives g = chi_1 - chi_3 with (A + 1) g = 0 and g' = chi_1 + chi_3 +- r chi_2 with
#       (A + 1 -+ r) g' = (2 +- r) 1.  The part of g that sums to 0 on every ring is an eigenvector for -1 unless it is 0, that is unless
#       C_1 and C_3 are made of whole rings; and the like for g' unless C_2 is made of whole rings.  So if P divides neither c_1 nor c_2,
#       all three numbers are eigenvalues of B_j for every j not 0.  For H = 4 (the numbers -1 -+ f, -1 -+ 1/f with f the golden number):
#       g = chi_1 + chi_4 + f (chi_2 + chi_3) and g = f (chi_1 + chi_4) - (chi_2 + chi_3) are constant on the rings only if chi_2 + chi_3
#       and chi_1 + chi_4 are, which asks that P divide c_2 + c_3 and c_1 + c_4; g = f (chi_1 - chi_4) + (chi_2 - chi_3) and
#       g = (chi_1 - chi_4) - f (chi_2 - chi_3) only if C_2 and C_3 are made of whole rings, which asks that P divide c_2 and c_3.
#       The program works the condition out (RULE2) and uses the rule only where it holds; elsewhere, and with the option oldrule,
#       the rule of rings2.py is used: a number that is an eigenvalue of B_0 is not asked of B_1.
#   (3) THE MULTIPLIERS: multiplying all jumps by u gives an isomorphic graph; in ONE slot (the one where it saves most) only the sets are
#       kept that are the least among their multiples.
#   (4) THE TREE whose sets hold the jump 0 is one of least sizes, and the ring treated apart by ringsq.c ("last") is the one for which
#       the reckoned time is least.  Both are choices of order only.
# A graph that passes modulo Q is looked at in floating point (the determinants, then the whole spectrum), then a packing is sought
# (cover, program and check of rings2.py, in packing.py).
# options: dry (plans and reckoned times only), brute (numpy in floating point instead of the C program: slow, for tests), nomult, noring, oldrule, tree=greedy (the tree of rings2.py), last=R, need=a,b,.. (whole numbers
# to ask for instead of the H numbers; with noring), pattern=i,j,.. (numbers in the list of the patterns kept), part=i/n, limit=SECONDS.
import sys, os, math, time, itertools, json, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
Q = 1990674841                                    # a prime, 1 modulo 7 11 17 23 29 120 (ringsq is compiled with the same number)
C, P, K, H = (int(x) for x in sys.argv[1:5]); OPT = sys.argv[5:]; t0 = time.time()
def opt(name, default=None): return next((o[len(name) + 1:] for o in OPT if o.startswith(name + '=')), default)
DRY = 'dry' in OPT; NOMULT = 'nomult' in OPT; NORING = 'noring' in OPT; TREE = opt('tree', 'least'); LAST = opt('last'); NEEDI = opt('need'); QUIET = 'quiet' in OPT; OLDRULE = 'oldrule' in OPT; BRUTE = 'brute' in OPT
PATS = opt('pattern'); IPART, NPART = (int(x) for x in opt('part', '0/1').split('/')); LIMIT = float(opt('limit', '30')); TAG = opt('tag', 'x')
assert all(P % d for d in range(2, int(P ** 0.5) + 1)) and P > 2 and K <= P - 1 and (Q - 1) % P == 0 and 0 <= IPART < NPART and TREE in ('least', 'greedy')
assert all(o in ('dry', 'nomult', 'noring', 'quiet', 'oldrule', 'brute') or o.split('=')[0] in ('tree', 'last', 'need', 'pattern', 'part', 'limit', 'tag') for o in OPT), OPT
pairs = [(a, b) for a in range(C) for b in range(a + 1, C)]; NP = len(pairs)
def factors(n): return [p for p in range(2, n + 1) if n % p == 0 and all(p % d for d in range(2, p))]
def root(order):
    assert (Q - 1) % order == 0
    for g in range(2, 500):
        x = pow(g, (Q - 1) // order, Q)
        if all(pow(x, order // p, Q) != 1 for p in factors(order)): return x
W = root(P); WP = [pow(W, x, Q) for x in range(P)]; wf = np.exp(2j * np.pi / P)
if NEEDI is not None:
    assert NORING; NEEDF = [float(int(x)) for x in NEEDI.split(',')]; NEEDQ = [int(x) % Q for x in NEEDI.split(',')]; assert len(set(NEEDQ)) == len(NEEDQ)
else:
    assert 2 <= H <= 5; eta = root(2 * (H + 1))
    NEEDF = [-1 - 2 * math.cos(i * math.pi / (H + 1)) for i in range(1, H + 1)]; NEEDQ = [(-1 - pow(eta, i, Q) - pow(eta, -i, Q)) % Q for i in range(1, H + 1)]
    if H == 3: assert (NEEDQ[0] + 1) ** 2 % Q == 2 and NEEDQ[1] == Q - 1 and (NEEDQ[0] + NEEDQ[2] + 2) % Q == 0
# ---- the numbers of centres (in fractions), the patterns (kept in a file once made), the ring sums: as in patterns.py
from fractions import Fraction
def centres():
    n = C * P; M = [[Fraction(0)] * (H + 1) for _ in range(H)]
    for z in range(H):
        M[z][z] = Fraction(K + 1); M[z][H] = Fraction(n)
        if z: M[z][z - 1] = Fraction(1)
        if z < H - 1: M[z][z + 1] = Fraction(1)
    for i in range(H):
        piv = next(r for r in range(i, H) if M[r][i] != 0); M[i], M[piv] = M[piv], M[i]; d = M[i][i]; M[i] = [x / d for x in M[i]]
        for r in range(H):
            if r != i and M[r][i] != 0: f = M[r][i]; M[r] = [x - f * y for x, y in zip(M[r], M[i])]
    return [M[z][H] for z in range(H)]
def make_patterns():
    raw = []
    def rec(i, m, row):
        if i == NP:
            l = [K - row[a] for a in range(C)]
            if all(x >= 0 and x % 2 == 0 and x <= P - 1 for x in l):
                seen = {0}; stack = [0]
                while stack:
                    a = stack.pop()
                    for (x, y), v in zip(pairs, m):
                        if v and a in (x, y):
                            o = y if a == x else x
                            if o not in seen: seen.add(o); stack.append(o)
                if len(seen) == C: raw.append(l + m)
            return
        a, b = pairs[i]
        for v in range(0, min(K - row[a], K - row[b], P) + 1):
            row[a] += v; row[b] += v; rec(i + 1, m + [v], row); row[a] -= v; row[b] -= v
    rec(0, [], [0] * C)
    raw = np.array(raw, dtype=np.int64); assert (K + 1) ** (C + NP) < 2 ** 62
    Wt = np.array([(K + 1) ** e for e in range(C + NP - 1, -1, -1)], dtype=np.int64); best = None
    for perm in itertools.permutations(range(C)):
        cols = [perm[a] for a in range(C)] + [C + pairs.index(tuple(sorted((perm[a], perm[b])))) for a, b in pairs]
        code = raw[:, cols] @ Wt; best = code if best is None else np.minimum(best, code)
    out = []
    for code in sorted(set(int(x) for x in best)):
        d = []
        for _ in range(C + NP): d.append(code % (K + 1)); code //= K + 1
        d = d[::-1]; out.append([d[:C], d[C:]])
    return out
PFILE = os.path.join(HERE, 'patterns-%d-%d-%d.json' % (C, P, K))
if not os.path.exists(PFILE):
    pp = make_patterns(); tmp = PFILE + '.%d.tmp' % os.getpid(); json.dump(pp, open(tmp, 'w')); os.replace(tmp, PFILE)
patterns = [(tuple(l), tuple(m)) for l, m in json.load(open(PFILE))]
def compositions(total, parts, top):
    if parts == 1:
        if total <= top: yield (total,)
        return
    for x in range(min(total, top) + 1):
        for rest in compositions(total - x, parts - 1, top): yield (x,) + rest
if not NORING:
    cz = centres(); assert all(c.denominator == 1 and c >= 0 for c in cz), cz
    cz = [int(c) for c in cz]; S1 = np.array(list(compositions(cz[0], C, P)), dtype=np.int64)
RULE2 = False
if NEEDI is None and not OLDRULE:
    cc = centres()
    if all(c.denominator == 1 and c >= 0 for c in cc):
        cc = [int(c) for c in cc]
        if H == 3: RULE2 = bool((cc[0] % P or cc[2] % P) and (cc[1] % P or (cc[0] + cc[2]) % P))
        if H == 4: RULE2 = bool(((cc[1] + cc[2]) % P or (cc[0] + cc[3]) % P) and (cc[1] % P or cc[2] % P))
        RULE2 = RULE2 and (2 * (H + 1)) % P != 0          # the square root must not lie in the field of the P-th roots of unity
def ring_sums(l, m):
    B = np.zeros((C, C), dtype=np.int64)
    for a in range(C): B[a, a] = l[a] + 1
    for (a, b), v in zip(pairs, m): B[a, b] = B[b, a] = v
    s = [np.zeros_like(S1), S1]
    for z in range(1, H): s.append(P - s[z] @ B - s[z - 1])
    ok = np.ones(len(S1), dtype=bool)
    for z in range(1, H + 1): ok &= (s[z] >= 0).all(axis=1) & (s[z] <= P).all(axis=1) & (s[z].sum(axis=1) == cz[z - 1])
    ok &= ((s[H] @ B + s[H - 1]) == P).all(axis=1)
    if H == 3: ok &= ((s[1] + s[2] + s[3]) <= P).all(axis=1)
    return int(ok.sum())
# ---- the sets of a slot, their sums modulo Q, and which of them are the least among their multiples
def sym_sets(size): return [tuple(sorted(sum(([x, P - x] for x in c), []))) for c in itertools.combinations(range(1, (P + 1) // 2), size // 2)]
SETS = {}
def sets_of(kind, size):
    if (kind, size) not in SETS:
        if kind == 'L': sets = sym_sets(size)
        elif kind == 'M0': sets = [(0,) + c for c in itertools.combinations(range(1, P), size - 1)]
        else: sets = list(itertools.combinations(range(P), size))
        vals = [sum(WP[x] for x in s) % Q for s in sets]; cvals = [sum(WP[(-x) % P] for x in s) % Q for s in sets]
        least = [i for i, s in enumerate(sets) if s == min(tuple(sorted((u * x) % P for x in s)) for u in range(1, P))]
        SETS[(kind, size)] = (sets, vals, cvals, least)
    return SETS[(kind, size)]
def plan(l, m, last):
    perm = list(range(C)); perm[last], perm[C - 1] = perm[C - 1], perm[last]
    l2 = [l[perm[a]] for a in range(C)]; m2 = {ab: m[pairs.index(tuple(sorted((perm[ab[0]], perm[ab[1]]))))] for ab in pairs}
    if TREE == 'greedy':
        tree = set(); seen = {0}; grow = True
        while grow:
            grow = False
            for ab in pairs:
                if m2[ab] and ((ab[0] in seen) != (ab[1] in seen)): tree.add(ab); seen.update(ab); grow = True
    else:
        comp = list(range(C)); tree = set()
        def find(x):
            while comp[x] != x: x = comp[x]
            return x
        for ab in sorted((ab for ab in pairs if m2[ab]), key=lambda ab: (m2[ab], ab[1] == C - 1, ab)):
            x, y = find(ab[0]), find(ab[1])
            if x != y: comp[x] = y; tree.add(ab)
    assert len(tree) == C - 1
    outer = [('L', a, a, l2[a]) for a in range(C - 1) if l2[a]] + [('M0' if ab in tree else 'M', ab[0], ab[1], m2[ab]) for ab in pairs if m2[ab] and ab[1] < C - 1]
    inner = [('M0' if ab in tree else 'M', ab[0], ab[1], m2[ab]) for ab in pairs if m2[ab] and ab[1] == C - 1]
    own = [('L', C - 1, C - 1, l2[C - 1])] if l2[C - 1] else []
    slots = outer + inner + own; use = [list(range(len(sets_of(s[0], s[3])[0]))) for s in slots]; full = math.prod(len(u) for u in use)
    mult = min(range(len(slots)), key=lambda i: (len(sets_of(slots[i][0], slots[i][3])[3]) / len(use[i]), i))        # the multipliers' slot (with nomult it is only named)
    if not NOMULT: use[mult] = sets_of(slots[mult][0], slots[mult][3])[3]
    # the inner slots: the longest list innermost
    order = list(range(len(outer))) + sorted(range(len(outer), len(outer) + len(inner)), key=lambda i: (len(use[i]), i)) + list(range(len(outer) + len(inner), len(slots)))
    slots = [slots[i] for i in order]; use = [use[i] for i in order]; mult = order.index(mult)
    count = math.prod(len(u) for u in use); nout = math.prod(len(u) for u in use[:len(outer)]); ins = [len(u) for u in use[len(outer):len(outer) + len(inner)]]
    cost = nout * (3e-6 + math.prod(ins[:-1]) * (3e-7 + ins[-1] * 4e-9))
    return dict(last=last, l2=l2, m2=m2, slots=slots, use=use, nout=len(outer), nin=len(inner), hasl=bool(own), full=full, count=count, cost=cost, mult=mult)
def b0(l, m):
    B = np.zeros((C, C))
    for a in range(C): B[a, a] = l[a]
    for (a, b), v in zip(pairs, m): B[a, b] = B[b, a] = v
    return B
def graph(pl, sets):
    N = C * P; nbr = [[] for _ in range(N)]
    for (kind, a, b, size), st in zip(pl['slots'], sets):
        for x in range(P):
            for j in st:
                if a == b: nbr[a * P + x].append(a * P + (x + j) % P)
                else: nbr[a * P + x].append(b * P + (x + j) % P); nbr[b * P + (x + j) % P].append(a * P + x)
    assert all(len(r) == K and len(set(r)) == K for r in nbr)
    return nbr
def float_dets(pl, sets, need):
    B = np.zeros((C, C), dtype=complex)
    for (kind, a, b, size), st in zip(pl['slots'], sets):
        v = sum(wf ** x for x in st)
        if a == b: B[a, a] = v.real
        else: B[a, b] = v; B[b, a] = np.conj(v)
    return max(abs(np.linalg.det(B - v * np.eye(C))) for v in need)
if not DRY: from packing import cover, program, check
os.makedirs(os.path.join(HERE, 'run'), exist_ok=True)
kept = []; ruled = 0; ruledg = 0; total = 0
for l, m in patterns:
    if NORING: kept.append((l, m, None)); continue
    ways = ring_sums(l, m)
    if ways: kept.append((l, m, ways))
    else: ruled += 1
print('%d rings of %d points, %d neighbours, %d layers%s: %d patterns of sizes that join the rings; %s (%.0f s)' % (C, P, K, H, '' if NEEDI is None else ' (asked for instead: the numbers %s)' % NEEDI, len(patterns),
      ('the ring sums are not looked at' if NORING else 'ruled out by the ring sums: %d; kept: %d' % (ruled, len(kept))) + ('' if NEEDI is not None else '; every number is asked of B_1' if RULE2 else '; a number that B_0 has is not asked of B_1'), time.time() - t0), flush=True)
which = range(len(kept)) if PATS is None else [int(x) for x in PATS.split(',')]
tot = dict(full=0, count=0, cost=0.0, done=0, passq=0, passf=0, yes=0, no=0, undecided=0, sing=0, least=0)
for pi in which:
    l, m, ways = kept[pi]
    need = list(zip(NEEDQ, NEEDF))
    if NEEDI is None and not RULE2:                            # the rule of rings2.py: a number that is an eigenvalue of B_0 is not asked of B_1
        ev0 = np.linalg.eigvalsh(b0(l, m)); need = [(q, f) for q, f in need if np.min(np.abs(ev0 - f)) > 1e-9]
    pl = min((plan(l, m, r) for r in (range(C) if LAST is None else [int(LAST)])), key=lambda p: (p['cost'], p['last']))
    tot['full'] += pl['full']; tot['count'] += pl['count']; tot['cost'] += pl['cost']
    head = '   %d: inside %s, between %s%s: %d graphs, %d after the multipliers (ring %d apart; numbers asked for: %d)' % (pi, list(l), list(m), '' if ways is None else ' (ring sums in %d ways)' % ways, pl['full'], pl['count'], pl['last'], len(need))
    if DRY or not need:
        if not QUIET: print(head + '; reckoned time %.0f s' % pl['cost'] + ('' if need else '; NOTHING IS ASKED OF IT'), flush=True)
        continue
    name = os.path.join(HERE, 'run', '%s-%d-%d-%d-%d-p%d-%dof%d' % (TAG, C, P, K, H, pi, IPART, NPART)); t1 = time.time()
    with open(name + '.in', 'w') as f:
        f.write('%d %d %d %d %d %d %d\n' % (C, len(need), pl['nout'], pl['nin'], 1 if pl['hasl'] else 0, IPART, NPART)); f.write(' '.join(str(q) for q, _ in need) + '\n')
        for k, ((kind, a, b, size), u) in enumerate(zip(pl['slots'], pl['use'])):
            sets, vals, cvals, least = sets_of(kind, size)
            if k < pl['nout'] + pl['nin']: f.write('%d %d %d\n' % (a, b, len(u)) + ''.join('%d %d\n' % (vals[i], cvals[i]) for i in u))
            else: f.write('%d\n' % len(u) + ''.join('%d\n' % vals[i] for i in u))
    if BRUTE:
        assert NPART == 1; sizes = [len(u) for u in pl['use']]; graphs = pl['count']; hits = []; singl = 0; CHUNK = 200000
        fv = [np.array([sum(wf ** x for x in sets_of(sl[0], sl[3])[0][i]) for i in u]) for sl, u in zip(pl['slots'], pl['use'])]
        for lo in range(0, graphs, CHUNK):
            rem = np.arange(lo, min(graphs, lo + CHUNK)); digs = []
            for sz in sizes: digs.append(rem % sz); rem = rem // sz
            B = np.zeros((len(digs[0]), C, C), dtype=complex)
            for (kind, a, b, size), vals, q in zip(pl['slots'], fv, digs):
                if a == b: B[:, a, a] = vals[q].real
                else: B[:, a, b] = vals[q]; B[:, b, a] = np.conj(vals[q])
            worst = np.zeros(len(digs[0]))
            for _, f in need: worst = np.maximum(worst, np.abs(np.linalg.det(B - f * np.eye(C)[None])))
            for r in np.nonzero(worst < 1e-7)[0]: hits.append([int(q[r]) for q in digs] + ([] if pl['hasl'] else [-1]))
        npass = len(hits)
    else:
        with open(name + '.in') as fi, open(name + '.out', 'w') as fo: rc = subprocess.run([os.path.join(HERE, 'ringsq')], stdin=fi, stdout=fo).returncode
        assert rc == 0, 'ringsq ended with %d' % rc
        lines = open(name + '.out').read().split('\n'); done = next(x for x in lines if x.startswith('DONE')).split(); leaves, graphs, npass, singl, first0 = (int(x) for x in done[1:])
        if NPART == 1: assert graphs == pl['count'], (graphs, pl['count'])
        hits = [[int(x) for x in ln.split()[1:]] for ln in lines if ln.startswith('P ')]; assert len(hits) == npass, 'more passes than were printed'
    tot['done'] += graphs; tot['passq'] += npass; tot['sing'] += singl; passf = 0; res = dict(yes=0, no=0, undecided=0); nleast = 0
    for h in hits:
        ix = h[:-1] + ([h[-1]] if pl['hasl'] else []); assert len(ix) == len(pl['slots'])
        sets = [sets_of(s[0], s[3])[0][u[i]] for s, u, i in zip(pl['slots'], pl['use'], ix)]
        if float_dets(pl, sets, [f for _, f in need]) > 1e-7: continue
        passf += 1
        if NOMULT:                                    # for the tests: would the multipliers' cut have kept this graph?
            st = sets[pl['mult']]
            if st == min(tuple(sorted((u * x) % P for x in st)) for u in range(1, P)): nleast += 1
        if NEEDI is not None: continue
        nbr = graph(pl, sets); A = np.zeros((C * P, C * P))
        for v, r in enumerate(nbr): A[v, r] = 1
        ev = np.linalg.eigvalsh(A)
        if not all(np.min(np.abs(ev - x)) < 1e-7 for x in NEEDF): res['no'] += 1; continue
        ans, cd = cover(nbr, H, LIMIT)
        if ans == 'undecided': ans, cd = program(nbr, H, LIMIT * 4)
        res[ans] += 1
        if ans == 'yes':
            assert check(nbr, H, cd)
            print('   A PERFECT PACKING IN %d LAYERS (%d centres, checked from the definition): %s' % (H, len(cd), [(s[1], s[2], st) for s, st in zip(pl['slots'], sets)]), flush=True)
        elif ans == 'undecided': print('   NOT DECIDED: %s' % [(s[1], s[2], st) for s, st in zip(pl['slots'], sets)], flush=True)
    tot['passf'] += passf; tot['least'] += nleast
    for k in res: tot[k] += res[k]
    print(head + '%s; put through: %d; pass %s: %d; of these pass in floating point too: %d%s; with a packing: %d; none: %d; not decided: %d (%.0f s)'
          % ('' if NPART == 1 else ' (part %d of %d)' % (IPART + 1, NPART), graphs, 'by numpy (brute)' if BRUTE else 'modulo Q', npass, passf, '; of these with the least set in the multipliers\' slot: %d' % nleast if NOMULT else '', res['yes'], res['no'], res['undecided'], time.time() - t1), flush=True)
print('%d rings of %d points, %d neighbours, %d layers%s: %d patterns looked at here: %d graphs, %d after the multipliers%s'
      % (C, P, K, H, '' if NPART == 1 else ' (part %d of %d)' % (IPART + 1, NPART), len(list(which)), tot['full'], tot['count'],
         '; reckoned time %.0f s' % tot['cost'] if DRY else '; put through the sieve: %d; pass modulo Q: %d; pass in floating point too: %d%s; with a packing: %d; none: %d; not decided: %d (%.0f s)'
         % (tot['done'], tot['passq'], tot['passf'], '; of these with the least set in the multipliers\' slot: %d' % tot['least'] if NOMULT else '', tot['yes'], tot['no'], tot['undecided'], time.time() - t0)))
