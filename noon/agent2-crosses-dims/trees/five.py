# five.py K HMIN HMAX : an EXPLICIT balanced solution for K neighbours at every point and a pile of H layers, checked in exact fractions.
#
# The claim (found 13 December 2026; the paper's referee went through the proof at a sixth look and made the solution anew, without this
# program: paper/reader/paper-referee-sixth-report.md): put A = 1/(K-1), r(0) = r(1) = r(2) = 1, r(n) = r(n-1) - A r(n-2).
#   For two kinds of column P, Q that can stand side by side (no member of one within one layer of a member of the other), let
#   z_1 < ... < z_m be the members of both together, and
#        W(P, Q) = r(z_1 - 1) * r(H - z_m) * product over i of A r(z_{i+1} - z_i - 2)      ( (K-1) r(H+1) if both are empty ).
#   W does not look at which member belongs to which: so W(P, Q) = W(Q, P).
#   (1) With pi(P) = the sum of W(P, Q) over Q, the numbers M(P, Q) = W(P, Q) / pi(P) are the chances that ONE GIVEN colour's layers are
#       exactly Q in the following random colouring of the layers that P's column leaves uncovered: each run of uncovered layers is
#       coloured by its own copy of the "three rooms" process, begun in its steady state.
#   (2) The three rooms: K colours; one is IN USE (it colours the layer), 2 are in the first room, K-3 in the second.  At each step
#       one colour of the second room, chosen evenly, comes into use; the colour that was in use goes into the first room; with chance
#       (K-5)/(K-1) BOTH colours of the first room go to the second and one of the second room's others, chosen evenly, comes back to
#       the first; otherwise ONE colour of the first room, chosen evenly, goes to the second.  A colour is never used twice within
#       three layers, exactly one colour is used at each layer, and the colours are all alike.
#   So: give a point the kind P with chance proportional to pi(P), and its K neighbours the K colour classes.  The joinings from P to
#   Q number K pi(P) M(P, Q) = K W(P, Q): the same from both ends.  The balance holds, with rational numbers, for every H: there are
#   finite graphs.  All this needs r(n) >= 0 up to n = H + 1, and the rooms need K >= 5.
#
# What this program does, in fractions: (a) r and where it first fails to be positive; (b) for every kind P: the sum over Q of M(P, Q)
# is 1, and M(P, Q) pi(P) = W(P, Q) for every Q, with M computed from the rooms (one colour's walk through in-use / first / second room);
# (c) the layer densities from pi satisfy  p(z-1) + (K+1) p(z) + p(z+1) = 1;  (d) for short runs: the rooms process itself is run
# with all its colours, every colouring it can make is proper, and one colour's layers have the law used in (b).
import sys, itertools
from fractions import Fraction as F
K = int(sys.argv[1]); HMIN = int(sys.argv[2]); HMAX = int(sys.argv[3]); A = F(1, K - 1)
def rseq(n):
    r = [F(1), F(1), F(1)]
    while len(r) <= n: r.append(r[-1] - A * r[-2])
    return r
def types(h):
    out = [()]
    def rec(start, cur):
        for z in range(start, h + 1):
            out.append(tuple(cur + [z])); rec(z + 3, cur + [z])
    rec(1, []); return out
def side_by_side(P, Q): return all(abs(p - q) >= 2 for p in P for q in Q)
def W(P, Q, h, r):
    Z = sorted(P + Q)
    if not Z: return (K - 1) * r[h + 1]
    w = r[Z[0] - 1] * r[h - Z[-1]]
    for a, b in zip(Z, Z[1:]): w *= A * r[b - a - 2]
    return w
def runs(P, h):
    cov = set()
    for z in P: cov |= {z - 1, z, z + 1}
    U = [z for z in range(1, h + 1) if z not in cov]; out = []
    for z in U:
        if out and out[-1][-1] == z - 1: out[-1].append(z)
        else: out.append([z])
    return out
# one colour's walk: 0 = in use, 1 = first room (2 colours), 2 = second room (K-3 colours)
T = {0: {1: F(1)},
     1: {1: F(2, K - 1), 2: F(K - 3, K - 1)},
     2: {0: F(1, K - 3), 1: F(K - 5, (K - 3) * (K - 1)), 2: F(K - 3, K - 1)}} if K >= 5 else None
STEADY = {0: F(1, K), 1: F(2, K), 2: F(K - 3, K)}
def chance_one_colour(run, Q):
    """the chance that a given colour is used at exactly the layers of Q within the run (the walk begun in its steady state one step before)"""
    d = dict(STEADY)
    for z in run:
        e = {}
        for s, p in d.items():
            for t, q in T[s].items(): e[t] = e.get(t, 0) + p * q
        d = {s: p for s, p in e.items() if (s == 0) == (z in Q)}
    return sum(d.values())
def rooms_all_colours(L):
    """the rooms process with all its colours on a run of L layers: {colouring: chance}; a colouring is the tuple of the colours used"""
    cols = range(K); start = {}
    for u in cols:
        rest = [c for c in cols if c != u]
        for first in itertools.combinations(rest, 2):
            second = tuple(c for c in rest if c not in first); start[(u, first, second)] = F(1, K * (K - 1) * (K - 2) // 2)
    d = {(st, ()): p for st, p in start.items()}; theta = F(K - 5, K - 1)
    for _ in range(L):
        e = {}
        for ((u, first, second), seq), p in d.items():
            for f in second:                                    # f comes into use
                others = [c for c in second if c != f]
                for g in first:                                 # one colour of the first room goes to the second
                    st = (f, tuple(sorted([u] + [c for c in first if c != g])), tuple(sorted(others + [g])))
                    key = (st, seq + (f,)); e[key] = e.get(key, 0) + p * F(1, len(second)) * (1 - theta) * F(1, 2)
                if theta:
                    for b in others:                            # both go to the second room, b comes back
                        st = (f, tuple(sorted([u, b])), tuple(sorted([c for c in others if c != b] + list(first))))
                        key = (st, seq + (f,)); e[key] = e.get(key, 0) + p * F(1, len(second)) * theta * F(1, len(others))
        d = e
    out = {}
    for (st, seq), p in d.items(): out[seq] = out.get(seq, 0) + p
    return out
r = rseq(HMAX + 3); bad = [n for n in range(len(r)) if r[n] < 0]
print('K = %d: A = %s; r(0..%d) = %s' % (K, A, min(len(r) - 1, 12), ' '.join(str(x) for x in r[:13])))
print('   r is %s' % ('non-negative as far as computed (n = %d)' % (len(r) - 1) if not bad else 'NEGATIVE first at n = %d: the weights are non-negative for piles of at most %d layers' % (bad[0], bad[0] - 2)))
if K >= 5:
    for s in T: assert sum(T[s].values()) == 1
    for t in (0, 1, 2): assert sum(STEADY[s] * T[s].get(t, 0) for s in T) == STEADY[t]
    print('   the walk of one colour: rows sum to 1; the steady state is (1, 2, K-3)/K')
    for L in range(1, (7 if K == 5 else 5 if K == 6 else 4) + 1):
        col = rooms_all_colours(L); assert sum(col.values()) == 1
        assert all(seq[i] != seq[j] for seq in col for i in range(L) for j in range(i + 1, min(L, i + 3))), 'a colour twice within three layers'
        law = {}
        for seq, p in col.items():
            Q = tuple(z + 1 for z in range(L) if seq[z] == 0); law[Q] = law.get(Q, 0) + p
        run = list(range(1, L + 1)); ok = all(law.get(Q, 0) == chance_one_colour(run, set(Q)) for Q in types(L)) and all(Q in set(types(L)) for Q in law)
        assert ok, 'the rooms with all colours and the one-colour walk disagree at L = %d' % L
        print('   the rooms run with all %d colours on %d layers: %d colourings, each proper; one colour\'s layers have the law of the one-colour walk' % (K, L, len(col)))
for h in range(HMIN, HMAX + 1):
    if bad and h + 1 >= bad[0]:
        print('H = %d: r(%d) < 0 is needed: no solution of this form' % (h, bad[0])); continue
    Ts = types(h); pi = {}; pairs = 0; worst = None
    for P in Ts:
        row = {Q: W(P, Q, h, r) for Q in Ts if side_by_side(P, Q)}; assert all(v >= 0 for v in row.values()); pi[P] = sum(row.values())
        if K >= 5:
            rs = runs(P, h); tot = F(0)
            for Q, w in row.items():
                m = F(1)
                for run in rs: m *= chance_one_colour(run, set(Q))
                assert m * pi[P] == w, ('M pi = W fails', P, Q); tot += m; pairs += 1
            assert tot == 1, ('the chances do not sum to 1', P)
    total = sum(pi.values()); p = [F(0)] * (h + 2)
    for P in Ts:
        for z in P: p[z] += pi[P] / total
    for z in range(1, h + 1): assert p[z - 1] + (K + 1) * p[z] + p[z + 1] == 1, ('layer count fails', z)
    den = 1
    for z in range(1, h + 1):
        while (p[z] * den).denominator != 1: den *= (p[z] * den).denominator
    print('H = %d: %d kinds of column; W is non-negative; %s; the layer shares fit, and by them the number of points is a multiple of %d' % (
          h, len(Ts), ('M(P, Q) pi(P) = W(P, Q) for all %d pairs, and each row of M sums to 1' % pairs) if K >= 5 else 'K < 5: the rooms are not there, only W is checked', den), flush=True)
