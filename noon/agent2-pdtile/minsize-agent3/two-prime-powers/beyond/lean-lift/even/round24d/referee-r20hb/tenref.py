"""Referee's targeted multisets on Z_467775: the placements (pi1) and (pi2) in which A = B minus P' has a class of
ten or more, with that class of A made (2,2,2,2,2), (4,2,2,2,2) or (6,2,2,2,2) modulo 25 (a second level of 5), the
two small pairs congruent modulo 25, the record's residues modulo 243, 7 and 11.  Held against the bound
Q(s, a) + rho(s^(a)) (or U22's number in (pi1)) for |S|, N24's number and the placement's total.
usage: tenref.py"""
from math import comb, prod
import cntref
CP = [17205, 31809, 36183, 41358, 42759, 45270, 55557, 60195, 66912, 79602]; PP, PP2 = 45826, 65846; n = 467775
REC = 501954; TT = 335920
def C(r, w):
    if r < 0 or (r + w) % 2 or abs(w) > r: return 0
    return comb(r, (r + w) // 2)
def pfive(s): return sum(prod(C(t, w) for t in s) for w in range(-24, 25) if w != 0)
def Q(s, a): return sum(prod(C(s[t], w) for t in range(5) if t != a) * C(s[a] - 4, w + tau) for w in range(-24, 25) if w != 0 for tau in (2, -2))
U22 = {(6,4,4,4,4): 8206, (6,6,4,4,2): 7714, (8,4,4,4,2): 7682, (6,6,6,2,2): 7264, (8,6,4,2,2): 7234,
       (8,8,2,2,2): 6786, (10,4,4,2,2): 7522, (10,6,2,2,2): 7134, (12,4,2,2,2): 7242, (14,2,2,2,2): 7128}
N24 = {(6,6,4,4,4): 30928, (8,4,4,4,4): 30784, (10,4,4,4,2): 29800, (6,6,6,4,2): 29056, (8,6,4,4,2): 28936,
       (12,4,4,2,2): 28552, (10,6,4,2,2): 28216, (14,4,2,2,2): 27616, (16,2,2,2,2): 26984, (8,6,6,2,2): 27256,
       (8,8,4,2,2): 27144, (12,6,2,2,2): 27096, (10,8,2,2,2): 26696}
def crt(res, mods):
    x, m = 0, 1
    for r, q in zip(res, mods):
        t = ((r - x) * pow(m, -1, q)) % q; x += m * t; m *= q
    return x % m

def lifts_for(size, variant):
    """lifts (0..4) for the elements of the big class of A, in pairs: (2,2,2,2,2), then the rest on lift 0 or spread"""
    ts = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
    extra = size - 10
    if variant == 0: ts += [0] * extra                 # (4,2,2,2,2), (6,2,2,2,2)
    else: ts += [0, 0, 1, 1][:extra]                    # (4,2,2,2,2), (4,4,2,2,2)
    return ts

cases = []
for s in N24:
    for size in sorted(set(s), reverse=True):
        if size < 4: continue
        a = s.index(size); t = list(s); t[a] -= 2; A = tuple(sorted(t, reverse=True))
        if max(A) < 10: continue
        for variant in (0, 1):
            if variant == 1 and max(A) == 10: continue
            # classes of B by index 0..4 with the sizes s; P, P' inside class a
            big = max(range(5), key=lambda c: (s[c] - (2 if c == a else 0)))       # the class of B that holds the big class of A
            r = [None] * 24                              # residues modulo 25 of C (20), P (2), P' (2)
            counts = list(s); counts[a] -= 4
            cres = [c for c in range(5) for _ in range(counts[c])]
            assert len(cres) == 20
            r5 = cres + [a, a] + [a, a]
            lift = [0] * 24
            # the big class of A: its elements are the elements of C in class big, and P if big == a
            ix = [k for k in range(20) if r5[k] == big] + ([20, 21] if big == a else [])
            ts = lifts_for(len(ix), variant)
            assert len(ts) == len(ix) == max(A)
            if big == a:
                # P gets lift 0 (the first pair of ts), P' the same lift as P
                order = [20, 21] + [k for k in ix if k < 20]
                for k, tt in zip(order, ts): lift[k] = tt
                lift[22] = lift[23] = lift[20]
            else:
                for k, tt in zip(ix, ts): lift[k] = tt
            r25 = [x + 5 * l for x, l in zip(r5, lift)]
            base = [CP[k // 2] for k in range(20)] + [PP, PP] + [PP2, PP2]
            B = [crt([b % 243, x, b % 7, b % 11], [243, 25, 7, 11]) for b, x in zip(base, r25)]
            if size == 4: S = U22[A]; pl = 'pi1'
            else: S = Q(s, a) + U22[A] - pfive(A); pl = 'pi2 (class of %d)' % size
            z = 32428
            if pl == 'pi1' and s == (10,4,4,4,2): z = 32178
            exp = {'list': list(s), 'listA': list(A), 'S<=': S, 'N<=': N24[s], 'out<=': TT + 4 * z + S + N24[s]}
            cases.append(('%s %s, A %s with its class of %d as %s modulo 25; Q = %d, Q + 514 = %d' % (s, pl, A, max(A), sorted([ts.count(v) for v in range(5)], reverse=True), Q(s, a), Q(s, a) + 514), B, exp))
nf = 0; top = []
for name, B, exp in cases:
    res, fails = cntref.count(name, n, B[:20], B[20:22], B[22:], exp); nf += len(fails) > 0
    top.append((exp['S<='] - res['S'], name.split(',  A')[0][:60], res['S'], exp['S<=']))
print('SUMMARY targeted: %d multisets; with a failed clause: %d; |S| equal to its bound in %d; the least room of |S|: %s' % (len(cases), nf, sum(1 for t in top if t[0] == 0), min(top)))
