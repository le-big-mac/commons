# Referee: every single move of ONE ELEMENT away from the record (twenty-two elements on Z_93555, first split (18,2,2) kept;
# the multisets are then no longer eleven pairs), then random double moves; exact counts over all divisors.
# usage: nbr22.py SECONDS SEED
import sys, time, random
import numpy as np
import cnt22 as L

secs = float(sys.argv[1])
rng = random.Random(int(sys.argv[2]))
n = 93555
K = 5
QS = [5, 7, 11]
divs = L.divisors(n)
REC = [38207, 44540, 60401, 65930, 67814, 70931, 73805, 91979, 93047, 19483, 82098]
B0 = [x for e in REC for x in (e, e)]
mods = [243] + QS
coef = []
for mm in mods:
    o = n // mm
    coef.append(o * pow(o, -1, mm) % n)
state0 = [([(e % 243 // 3 ** k) % 3 for k in range(K)], [e % q for q in QS]) for e in B0]


def elems(state):
    out = []
    for dig, rs in state:
        x = sum(dg * 3 ** k for k, dg in enumerate(dig)) * coef[0]
        for c, r in zip(coef[1:], rs):
            x += c * r
        out.append(x % n)
    return out


assert elems(state0) == B0


def total(B):
    bad = L.bad_at(B, 1, 11)
    for d in divs:
        if d > 1:
            bad |= L.bad_at(B, d, 11)
    return int(bad.sum())


def moves():
    mv = []
    for t in range(22):
        for k in range(1, K):
            for v in range(3):
                if v != state0[t][0][k]:
                    mv.append(('digit', t, k, v))
        for qi in (1, 2):
            for v in range(QS[qi]):
                if v != state0[t][1][qi]:
                    mv.append(('res', t, qi, v))
    for a in range(18):
        for b in range(a + 1, 18):
            if state0[a][1][0] != state0[b][1][0]:
                mv.append(('swap5', a, b, 0))
    return mv


def apply(state, m):
    st = [(list(d), list(r)) for d, r in state]
    kind, t, k, v = m
    if kind == 'digit':
        st[t][0][k] = v
    elif kind == 'res':
        st[t][1][k] = v
    else:
        st[t][1][0], st[k][1][0] = st[k][1][0], st[t][1][0]
    return st


def cond(B):
    """the necessary conditions of Remark R22'' as they can be read off (modulus 93555)"""
    C, P, Pp = B[:18], B[18:20], B[20:]

    def sizes(X, q):
        d = {}
        for x in X:
            d[x % q] = d.get(x % q, 0) + 1
        return sorted(d.values(), reverse=True)
    ok = sizes(B, 5) == [6, 4, 4, 4, 4] and len(set(x % 5 for x in P + Pp)) == 1 and sum(1 for x in B if x % 5 == P[0] % 5) == 4
    ok = ok and sizes(B, 7) == [4, 4, 4, 4, 2, 2, 2] and len(set(x % 7 for x in P + Pp)) == 1 and sum(1 for x in B if x % 7 == P[0] % 7) == 4
    ok = ok and sizes(B, 11) == [2] * 11
    j1 = 2
    while j1 <= K and len(set(x % 3 ** j1 for x in C)) == 1:
        j1 += 1
    cl = {}
    for x in C:
        cl.setdefault(x % 3 ** j1, []).append(x)
    ok = ok and sorted(len(v) for v in cl.values()) == [6, 6, 6]
    lev = []
    for v in cl.values():
        j = j1 + 1
        while j <= K and len(set(x % 3 ** j for x in v)) == 1:
            j += 1
        lev.append(j)
    return ok and len(set(lev)) == 3 and max(lev) <= K


t0 = time.time()
print('the record:', total(B0), flush=True)
mv = moves()
hist = {}
at = 0
atP = 0
nP = 0
bestP = 0
viol = 0
done = 0
for m in mv:
    if time.time() - t0 > secs:
        break
    B = elems(apply(state0, m))
    c = total(B)
    done += 1
    if m[0] == "digit" and m[1] >= 18:
        nP += 1
        bestP = max(bestP, c)
        if c == 836930:
            atP += 1
    hist[c] = hist.get(c, 0) + 1
    if c > 836930:
        print('RECORD BEATEN', c, B, m, flush=True)
    if c == 836930:
        at += 1
        if not cond(B):
            viol += 1
            print('AT 836930 AGAINST Remark R22\'\':', m, B, flush=True)
print('single moves of one element:', done, 'of', len(mv), 'largest', max(hist), 'with 836930:', at, 'of them against Remark R22\'\':', viol, 'seconds', round(time.time() - t0))
print('   moves of one 3-adic digit of ONE element of P or P\':', nP, 'with 836930:', atP, 'largest', bestP)
print('   the largest counts and how often:', sorted(hist.items(), reverse=True)[:8], flush=True)
hist2 = {}
num = 0
at2 = 0
viol2 = 0
while time.time() - t0 < secs:
    st = apply(apply(state0, rng.choice(mv)), rng.choice(mv))
    B = elems(st)
    c = total(B)
    num += 1
    hist2[c] = hist2.get(c, 0) + 1
    if c > 836930:
        print('RECORD BEATEN', c, B, flush=True)
    if c == 836930:
        at2 += 1
        if not cond(B):
            viol2 += 1
            print('AT 836930 AGAINST Remark R22\'\':', B, flush=True)
print('double moves:', num, 'largest', max(hist2) if hist2 else None, 'with 836930:', at2, 'of them against Remark R22\'\':', viol2, 'seconds', round(time.time() - t0))
print('   the largest counts and how often:', sorted(hist2.items(), reverse=True)[:8])
