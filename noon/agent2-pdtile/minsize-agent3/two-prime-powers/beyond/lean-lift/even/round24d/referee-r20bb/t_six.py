"""Referee r20bb, second look: the clauses added to Statement 6 after the reports, counted with my own counter (rfcnt).
(i+)  eta (eta') is one-to-one on S minus S_5 and maps it into A(A) (A(A')); |S minus S_5| <= 514.
(alpha+), (beta+)  S_1 = S_5 as sets, for A and for A'.
(delta2+)  |S| <= 1684, 1134, 1146 by the sizes of A.
Also: every value of eta taken twice on S has at least one of its two signings in S_5 (what (i+) says of a collision).
S_5 = the signings of S bad at some 3^j0 e, 3 not dividing e, 5^i | e.  S_1 = the signings of S with eta in Pure_i(A) (eta bad at 5^i).
Nothing stops the run: a clause that fails prints VIOLATION.
usage: t_six.py SECONDS SEED"""
import sys, time, random
import numpy as np
from collections import Counter
import rfcnt, rfframe as F
limit = float(sys.argv[1]); rng = random.Random(int(sys.argv[2])); t0 = time.time()

def v(p, d):
    k = 0
    while d % p == 0: d //= p; k += 1
    return k

def level5(B):
    i = 1
    while len(set(b % 5 ** i for b in B)) == 1: i += 1
    return i

def placement(B, i):
    q = 5 ** i; size = Counter(b % q for b in B); p1, p2, q1, q2 = [b % q for b in B[20:]]
    if p1 == p2 and q1 == q2:
        if p1 == q1: return 'alpha' if size[p1] == 4 else 'beta'
        return 'gamma' if size[p1] == size[q1] else "beta'"
    return 'delta2' if sorted([p1, p2]) == sorted([q1, q2]) else 'delta1'

def analyse6(C, P, Pp, n, tag):
    B = list(C) + list(P) + list(Pp); N = 1 << 24
    j0 = 1
    while len(set(b % 3 ** j0 for b in B)) == 1: j0 += 1
    q3 = 3 ** j0
    assert sorted(Counter(b % q3 for b in B).values()) == [2, 2, 20] and len(set(c % q3 for c in C)) == 1 and P[0] % q3 == P[1] % q3 and Pp[0] % q3 == Pp[1] % q3
    i = level5(B); q5 = 5 ** i; s5 = sorted(Counter(b % q5 for b in B).values(), reverse=True); inlist = (s5 == [6, 6, 4, 4, 4])
    F0 = np.zeros(N, dtype=bool); Np = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool); II5 = np.zeros(N, dtype=bool)
    for d in rfcnt.divisors(n):
        k = v(3, d)
        if d != 1 and k != 0 and k != j0: continue                      # only F_0, N' and II are needed here
        idx = rfcnt.bad_at(B, d)
        if len(idx) == 0: continue
        if d == 1: F0[idx] = True
        elif k == 0: Np[idx] = True
        else:
            II[idx] = True
            if d % q5 == 0: II5[idx] = True
    s = np.arange(N, dtype=np.int32)
    sC = 2 * F.popc(s & 0xFFFFF) - 20; sP = 2 * F.popc((s >> 20) & 3) - 2; sPp = 2 * F.popc((s >> 22) & 3) - 2
    T = II & ~F0 & (sC == sP) & (sP == sPp)
    S = II & ~F0 & ~T & ~Np
    si = np.nonzero(S)[0]; in5 = II5[si]
    pl = placement(B, i); msgs = []; info = []
    NA = 1 << 22; sA_base = np.arange(NA, dtype=np.int32)
    for name, U, e in (('A', list(C) + list(P), (si & 0xFFFFF) | ((((si >> 20) & 3) ^ 3) << 20)), ("A'", list(C) + list(Pp), (si & 0xFFFFF) | ((((si >> 22) & 3) ^ 3) << 20))):
        sumU = 2 * (F.popc(sA_base & 0xFFFFF) + F.popc(sA_base >> 20)) - 22
        AA = np.zeros(NA, dtype=bool); NU = np.zeros(NA, dtype=bool)
        for d in rfcnt.divisors(n):
            if d > 1 and d % 3:
                idx = rfcnt.bad_at(U, d); NU[idx] = True
                if d % 5: AA[idx] = True
        AA &= sumU != 0; NU &= sumU != 0
        pure = np.zeros(NA, dtype=bool); pure[rfcnt.bad_at(U, q5)] = True
        e_out = e[~in5]
        one = len(np.unique(e_out)) == len(e_out)
        if not one: msgs.append('(i+) %s: eta not one-to-one on S minus S_5' % name)
        if not AA[e_out].all(): msgs.append('(i+) %s: eta(S minus S_5) not inside A(%s)' % (name, name))
        if len(e_out) > 514: msgs.append('(i+): |S minus S_5| = %d > 514' % len(e_out))
        if not NU[e].all(): msgs.append('Statement 1: eta(S) not inside N\'(%s)' % name)
        S1 = pure[e]
        if inlist and pl in ('alpha', 'beta') and not np.array_equal(S1, in5): msgs.append('(%s+) %s: S_1 %d, S_5 %d, not the same set' % (pl, name, int(S1.sum()), int(in5.sum())))
        # values taken twice
        vals, inv, cnt = np.unique(e, return_inverse=True, return_counts=True)
        twice = int((cnt == 2).sum()); more = int((cnt > 2).sum())
        if more: msgs.append('Statement 1: a value of eta taken three times')
        bad_pairs = 0
        if twice:
            n5 = np.bincount(inv, weights=in5.astype(np.float64), minlength=len(vals))
            bad_pairs = int(((cnt == 2) & (n5 == 0)).sum())
            if bad_pairs: msgs.append('(i+) %s: %d values taken twice with neither signing in S_5' % (name, bad_pairs))
        sizesU = sorted(Counter(u % q5 for u in U).values(), reverse=True)
        if len(si) > int(NU.sum()) + twice: msgs.append('Statement 3: |S| > |N\'(%s)| + values twice' % name)
        info.append('%s %s: |N\'| %d, |A()| %d, S_1 %d, values of eta twice %d' % (name, sizesU, int(NU.sum()), int(AA.sum()), int(S1.sum()), twice))
        if name == 'A': sizesA = sizesU
    if inlist and pl == 'delta2':
        bound = {(5, 5, 4, 4, 4): 1684, (6, 5, 4, 4, 3): 1134, (6, 6, 4, 3, 3): 1146}[tuple(sizesA)]
        if len(si) > bound: msgs.append('(delta2+): |S| = %d > %d' % (len(si), bound))
    if inlist and pl in ("beta'", 'gamma', 'delta1'):
        if in5.any(): msgs.append('(i): S_5 not empty')
        if len(si) > 514: msgs.append('(i+): |S| = %d > 514 in %s' % (len(si), pl))
    if inlist and pl == 'alpha' and len(si) > 7714: msgs.append('(alpha): |S| > 7714')
    if inlist and pl == 'beta' and len(si) > 4366: msgs.append('(beta): |S| > 4366')
    print('%s | Z_%d, B at 5: %s (level %d)%s, placement %s | |S| %d, S_5 %d, S minus S_5 %d | %s | %s%s' % (tag, n, s5, i, '' if inlist else ' NOT OF THE LIST', pl, len(si), int(in5.sum()),
          int((~in5).sum()), '; '.join(info), 'B7 %s B11 %s' % (F.sizes(B, 7), F.sizes(B, 11) if n % 11 == 0 else None), ' | VIOLATION: ' + '; '.join(msgs) if msgs else ''), flush=True)
    return pl, inlist, len(si), int(in5.sum()), bool(msgs)

done = 0; viol = 0; tally = {}
def note(res):
    global done, viol
    pl, inlist, S, S5, bad = res; done += 1; viol += bad
    key = pl if inlist else 'not of the list'
    t = tally.setdefault(key, [0, 0, 0, 0]); t[0] += 1; t[1] = max(t[1], S); t[2] = max(t[2], S5); t[3] += (S > S5)

# named multisets (data from the other referee's report and programs, counted with my counter)
C946 = [225, 1830, 5610, 3840, 3426, 4131, 3036, 3816, 3627, 2652, 5277, 4377, 4428, 3978, 4503, 3903, 1179, 1404, 5304, 4629]
note(analyse6(C946, [2170, 1246], [245, 5096], 5775, 'referee r20ba\'s (delta2) multiset with |S| = 946'))
A17 = [630, 651, 63, 1260, 672, 84, 1281, 693, 105, 1302, 126, 1323, 1326, 735, 147, 153, 756, 765, 1377, 816, 85, 49]
note(analyse6(A17[:20], A17[20:], [644, 1394], 1785, 'kind 17, P\' = [644, 1394]'))
note(analyse6(A17[:20], A17[20:], [1715, 1394], 1785, 'kind 17, U22\'s referee\'s multiset'))
note(analyse6(A17[:20], A17[20:], [680, 644], 1785, 'kind 17, P\' = [680, 644]'))

# my own family on Z_5775 = Z_(3*25*7*11) and Z_17325 = Z_(9*25*7*11)
def spread(sizes, fixed):
    """labels for 24 elements: the last four get the labels `fixed`, the twenty others fill the classes up to `sizes`"""
    left = list(sizes)
    for f in fixed: left[f] -= 1
    assert min(left) >= 0
    lab = [t for t in range(len(sizes)) for _ in range(left[t])]; rng.shuffle(lab); assert len(lab) == 20
    return lab + list(fixed)

def build():
    pl = rng.choice(['alpha', 'beta', "beta'", 'gamma', 'delta1', 'delta2', 'delta2', 'delta1'])
    sz5 = [6, 6, 4, 4, 4]
    if pl == 'alpha': f5 = (2, 2, 2, 2)
    elif pl == 'beta': f5 = (0, 0, 0, 0)
    elif pl == "beta'": f5 = (0, 0, 2, 2)
    elif pl == 'gamma': f5 = rng.choice([(0, 0, 1, 1), (2, 2, 3, 3)])
    elif pl == 'delta2': f5 = rng.choice([(0, 1, 0, 1), (0, 1, 1, 0), (0, 2, 0, 2), (2, 3, 2, 3)])
    else: f5 = rng.choice([(0, 1, 2, 2), (0, 2, 0, 0), (2, 3, 4, 4), (0, 1, 0, 2), (0, 2, 1, 3), (2, 2, 0, 1), (0, 0, 2, 3)])
    l5 = spread(sz5, f5)
    # second digit of 5
    h25 = rng.choice(['zero', 'rnd', 'host', 'host'])
    if h25 == 'zero': d25 = [0] * 24
    elif h25 == 'rnd': d25 = [rng.randrange(5) for _ in range(24)]
    else:                                                    # every class of A = C u P modulo 5 with five elements: five different digits; the others: one digit; P' as P
        d25 = [None] * 24; A_idx = list(range(22))
        for t in range(5):
            mem = [k for k in A_idx if l5[k] == t]
            digs = rng.sample(range(5), 5) if len(mem) == 5 else [rng.randrange(5)] * len(mem)
            if len(mem) == 6 and rng.random() < .5: digs = rng.sample(range(5), 5) + [rng.randrange(5)]
            for k, dd in zip(mem, digs): d25[k] = dd
        d25[22], d25[23] = (d25[20], d25[21]) if (l5[22], l5[23]) == (l5[20], l5[21]) else (d25[21], d25[20])
        if l5[22] not in (l5[20], l5[21]): d25[22] = rng.randrange(5); d25[23] = d25[22]
    r25 = [l5[k] + 5 * d25[k] for k in range(24)]
    h7 = rng.choice(['same4', 'two4', 'split', 'rnd', 'same4'])
    if h7 == 'same4': l7 = spread([4, 4, 4, 4, 4, 2, 2], (0, 0, 0, 0))
    elif h7 == 'two4': l7 = spread([4, 4, 4, 4, 4, 2, 2], (0, 0, 1, 1))
    elif h7 == 'split': l7 = spread([4, 4, 4, 4, 4, 2, 2], rng.choice([(0, 1, 0, 1), (0, 1, 1, 0), (0, 5, 0, 5)]))
    else: l7 = [rng.randrange(7) for _ in range(24)]
    p7 = rng.sample(range(7), 7); r7 = [p7[x] for x in l7]
    h11 = rng.choice(['same4', 'same4', 'split', 'one', 'rnd'])
    if h11 == 'same4': l11 = spread([4] + [2] * 10, (0, 0, 0, 0))
    elif h11 == 'split': l11 = spread([4] + [2] * 10, rng.choice([(0, 1, 0, 1), (1, 2, 1, 2), (0, 0, 1, 1)]))
    elif h11 == 'one': l11 = [0] * 24
    else: l11 = [rng.randrange(11) for _ in range(24)]
    p11 = rng.sample(range(11), 11); r11 = [p11[x] for x in l11]
    if rng.random() < .6: mods = [3, 25, 7, 11]; r3 = [0] * 20 + [1, 1, 2, 2]
    else:
        mods = [9, 25, 7, 11]; a = 1 + 3 * rng.randrange(3); b = 2 + 3 * rng.randrange(3)
        r3 = [3 * rng.randrange(3) for _ in range(20)] + [a, a if rng.random() < .8 else (a + 3) % 9, b, b]
    n = 1
    for m in mods: n *= m
    B = [F.crt([r3[k], r25[k], r7[k], r11[k]], mods) for k in range(24)]
    return B[:20], B[20:22], B[22:], n, 'mine: 25 %s, 7 %s, 11 %s' % (h25, h7, h11)

while time.time() - t0 < limit:
    C, P, Pp, n, tag = build()
    note(analyse6(C, P, Pp, n, tag))
for key in sorted(tally): print('SUMMARY %s: %d multisets; largest |S| %d; largest |S_5| %d; with S minus S_5 not empty: %d' % (key, tally[key][0], tally[key][1], tally[key][2], tally[key][3]))
print('DONE: %d multisets, %d with a violation; %.0f s' % (done, viol, time.time() - t0))
