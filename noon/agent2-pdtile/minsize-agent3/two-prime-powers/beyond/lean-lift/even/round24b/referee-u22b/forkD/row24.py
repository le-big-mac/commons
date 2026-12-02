# The second sentences of Statement 6 (c), (f) on multisets of TWENTY-FOUR elements, by exact count (my own program).
# Frame (R18a's "The row", as Statement 5 quotes it; split level 1): B = C (twenty, 0 modulo 3), P (two, 1 modulo 3),
# P' (two, 2 modulo 3) on Z_(3n); A = C + P on Z_n.  II(B) = bad at some d with 3 || d; T = the signings of II \ F_0 with
# sigma(C) = sigma(P) = sigma(P'); S' = the others of II \ F_0; S = S' \ N'(B); eta(eps) = (eps|C, -eps|P).
# Counted: |S|, the values of eta, those taken twice; ASSERTED: the three clauses of (H) (eta maps S into N'(A); no value
# three times; a value taken twice lies in Exc(A) and has opposite signs on P), |S| <= |N'(A)| + |Exc^P(A)|.
# usage: row24.py SEED MAXSECONDS
import sys, time, random
from dlib import *
import firstk
seed = int(sys.argv[1]); maxsec = float(sys.argv[2]); rnd = random.Random(seed); t0 = time.time()

def row(A, n, Pidx, Pp, tag):
    A2 = [A[j] for j in range(22) if j not in Pidx] + [A[j] for j in Pidx]
    s = uc.summary(A2, n)
    info = s["info"]; exc = set(s["excl"])
    n3 = 3 * n
    lift = lambda r, c: (r * 3 * pow(3, -1, n) + c * n * pow(n, -1, 3)) % n3
    B = [lift(r, 0) for r in A2[:20]] + [lift(r, 1) for r in A2[20:]] + [lift(r, 2) for r in Pp]
    bs = uc.bad_sets(B, n3, only_prime_to_3=False)
    II = set(); NB = set()
    for d, arr in bs.items():
        if d % 3 == 0 and d % 9 != 0: II |= set(arr.tolist())
        if d % 3 != 0: NB |= set(arr.tolist())
    def sig(x, idx): return sum(sign(x, j) for j in idx)
    S = [x for x in II if x not in NB and not (sig(x, range(20)) == sig(x, (20, 21)) == sig(x, (22, 23)))]
    vals = {}
    for x in S:
        e = (x & ((1 << 20) - 1)) | ((~(x >> 20) & 3) << 20)
        vals.setdefault(e, []).append(x)
    twice = [e for e, v in vals.items() if len(v) == 2]
    assert all(len(v) <= 2 for v in vals.values()), ("(H): three times", B, n3)
    assert all(e in info for e in vals), ("(H): eta into N'(A)", B, n3)
    for e in twice:
        assert e in exc and sign(e, 20) != sign(e, 21), ("(H): a value taken twice", B, n3)
    excP = [e for e in exc if sign(e, 20) != sign(e, 21)]
    assert len(S) <= len(info) + len(excP), ("|S| <= |N'(A)| + |Exc^P(A)|", B, n3)
    print("%s: list of A %s; |N'(A)| = %d, |Exc(A)| = %d, |Exc^P(A)| = %d; |S| = %d, values of eta %d, taken twice %d; one-to-one: %s; |S| <= |N'(A)|: %s; B = %s on Z_%d" % (
        tag, s["list5"], s["nprime"], s["exc"], 2 * len(excP), 2 * len(S), 2 * len(vals), 2 * len(twice), "yes" if not twice else "NO", "yes" if len(S) <= len(info) else "NO", B, n3))
    sys.stdout.flush()
    return s, len(twice)

L = (6, 6, 4, 4, 2)
k = 0
while time.time() - t0 < maxsec:
    k += 1
    u = k % 6
    if u in (1, 2, 4):      # (c): kind 17 beside (6,6,4,4,2), P the class of two
        res = kind17(L, rnd); A, n = F.crt(res)
        Pidx = (20, 21)
        if u == 1: Pp = [A[20], A[21]]
        else: Pp = [F.crt({5: [res[5][20]], 7: [rnd.randrange(7)], 17: [rnd.randrange(17)]})[0][0] for _ in range(2)]
        row(A, n, Pidx, Pp, "(c) kind 17 beside (6,6,4,4,2), P the class of two, P' %s" % ("equal to P" if u == 1 else "in P's class of 5, else at random"))
    elif u == 3:            # the other placement: P one of the six and one of the sixteen (not in (c))
        res = kind17(L, rnd); A, n = F.crt(res)
        six = [j for j in range(22) if res[17][j] == 0]; sixteen = [j for j in range(22) if res[17][j] != 0]
        Pidx = (rnd.choice(six), rnd.choice(sixteen))
        Pp = [A[Pidx[0]], A[Pidx[1]]] if rnd.random() < 0.5 else [rnd.randrange(n), rnd.randrange(n)]
        row(A, n, Pidx, Pp, "not in (c): kind 17 beside (6,6,4,4,2), P one of the six and one of the sixteen")
    elif u == 5:            # outside the five lists: the first kind at a higher power of 5 under (10,4,4,2,2), P a class of two
        lst = rnd.choice([(10, 4, 4, 2, 2), (10, 6, 2, 2, 2), (12, 4, 2, 2, 2)])
        res = firstk.build(lst, rnd); A, n = F.crt(res)
        Pidx = (20, 21)
        Pp = [A[20], A[21]] if rnd.random() < 0.5 else [F.crt({25: [res[25][20] % 5 + 5 * rnd.randrange(5)], 7: [rnd.randrange(7)], 17: [rnd.randrange(17)]})[0][0] for _ in range(2)]
        row(A, n, Pidx, Pp, "OUTSIDE the five lists: first kind at 25 under %s, P a class of two of A modulo 5" % (lst,))
    else:                   # (f): kind 17 beside (6,4,4,4,4), P one of the six and one of the sixteen
        res = kind17((6, 4, 4, 4, 4), rnd); A, n = F.crt(res)
        six = [j for j in range(22) if res[17][j] == 0]; sixteen = [j for j in range(22) if res[17][j] != 0]
        Pidx = (rnd.choice(six), rnd.choice(sixteen))
        s, tw = row(A, n, Pidx, [A[Pidx[0]], A[Pidx[1]]], "(f) kind 17 beside (6,4,4,4,4), P one of the six and one of the sixteen")
print("MODE row24 seed %d: %.0f s; cases %d; no assertion failed" % (seed, time.time() - t0, k))
