# Referee: every single move away from the record among multisets of eleven pairs on Z_93555 (first split (18,2,2) kept),
# then random double and triple moves; exact counts; and the record reduced to other moduli.
# usage: nbr.py SECONDS SEED
import sys, time, random
import numpy as np
import cnt22 as L

secs = float(sys.argv[1])
rng = random.Random(int(sys.argv[2]))
K = 5
QS = [5, 7, 11]
n = 93555
REC = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]


def tern(k):
    idx = np.arange(3 ** k)
    return ((idx[:, None] // 3 ** np.arange(k)[None, :]) % 3 - 1).astype(np.int64)


VL, VR = tern(5), tern(6)
WT = (2 ** (VL == 0).sum(axis=1))[:, None] * (2 ** (VR == 0).sum(axis=1))[None, :]


def total(Bp, nn):
    bad = np.zeros((243, 729), dtype=bool)
    for d in L.divisors(nn):
        M = L.Mmat(Bp, d)
        KL = VL @ M[:, :5].T
        KR = -(VR @ M[:, 5:].T)
        allk = np.ascontiguousarray(np.concatenate([KL, KR], axis=0).astype(np.int16))
        v = allk.view(np.dtype((np.void, 2 * allk.shape[1]))).ravel()
        _, inv = np.unique(v, return_inverse=True)
        inv = inv.ravel()
        bad |= inv[:243, None] == inv[None, 243:]
    return int((WT * bad).sum())


mods = [3 ** K] + QS
coef = []
for mm in mods:
    o = n // mm
    coef.append(o * pow(o, -1, mm) % n)


def elems(state):
    out = []
    for dig, rs in state:
        x = sum(dg * 3 ** k for k, dg in enumerate(dig)) * coef[0]
        for c, r in zip(coef[1:], rs):
            x += c * r
        out.append(x % n)
    return out


state0 = []
for e in REC:
    x = e % 243
    state0.append(([(x // 3 ** k) % 3 for k in range(K)], [e % q for q in QS]))
assert sorted(elems(state0)) == sorted(REC)
big = [t for t in range(11) if REC[t] % 3 == 2]
assert len(big) == 9
print('the record:', total(REC, n))
print('the record reduced modulo 8505 = 3^5*5*7:', total([e % 8505 for e in REC], 8505))
print('the record reduced modulo 31185 = 3^4*5*7*11:', total([e % 31185 for e in REC], 31185))
print('the record reduced modulo 18711 = 3^5*7*11:', total([e % 18711 for e in REC], 18711))
print('the record reduced modulo 13365 = 3^5*5*11:', total([e % 13365 for e in REC], 13365), flush=True)


def moves():
    mv = []
    for t in range(11):
        for k in range(1, K):
            for v in range(3):
                if v != state0[t][0][k]:
                    mv.append(('digit', t, k, v))
        for qi, q in enumerate(QS):
            for v in range(q):
                if v != state0[t][1][qi]:
                    mv.append(('res', t, qi, v))
    for a in big:
        for b in big:
            if a < b and state0[a][1][0] != state0[b][1][0]:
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


def info(E):
    cl = {}
    for e in E:
        cl.setdefault(e % 3, []).append(e)
    bigc = max(cl.values(), key=len)
    rest = [e for e in E if e not in bigc]
    j1 = 2
    while j1 <= K and len(set(e % 3 ** j1 for e in bigc)) == 1:
        j1 += 1
    cc = {}
    for e in bigc:
        cc.setdefault(e % 3 ** j1, []).append(e)
    lev = []
    for v in cc.values():
        j = j1 + 1
        while j <= K and len(set(e % 3 ** j for e in v)) == 1:
            j += 1
        lev.append(j)
    s5 = sorted([2 * sum(1 for e in E if e % 5 == r) for r in range(5)], reverse=True)
    s7 = sorted([2 * sum(1 for e in E if e % 7 == r) for r in range(7)], reverse=True)
    s11 = sorted([2 * sum(1 for e in E if e % 11 == r) for r in range(11)], reverse=True)
    return dict(split=sorted(2 * len(v) for v in cc.values()), levels=sorted(lev), sizes5=s5, sizes7=s7, sizes11=s11,
                PP5=rest[0] % 5 == rest[1] % 5, PP7=rest[0] % 7 == rest[1] % 7,
                PP5size=2 * sum(1 for e in E if e % 5 == rest[0] % 5), PP7size=2 * sum(1 for e in E if e % 7 == rest[0] % 7))


def r22cond(i):
    # the necessary conditions of Remark R22'' that can be read off a multiset of pairs
    return (i['sizes5'] == [6, 4, 4, 4, 4] and i['PP5'] and i['PP5size'] == 4 and i['sizes7'] == [4, 4, 4, 4, 2, 2, 2] and i['PP7'] and i['PP7size'] == 4
            and i['split'] == [6, 6, 6] and len(set(i['levels'])) == 3)


t0 = time.time()
mv = moves()
hist = {}
best = 0
viol = 0
at = 0
for m in mv:
    E = elems(apply(state0, m))
    c = total(E, n)
    hist[c] = hist.get(c, 0) + 1
    if c > 836930:
        print('RECORD BEATEN', c, E, m, flush=True)
    if c == 836930:
        at += 1
        i = info(E)
        if not r22cond(i):
            viol += 1
            print('AT 836930 AGAINST Remark R22\'\':', m, E, i, flush=True)
print('single moves:', len(mv), 'largest', max(hist), 'with 836930:', at, 'of them against Remark R22\'\':', viol, 'seconds', round(time.time() - t0))
print('   the largest counts and how often:', sorted(hist.items(), reverse=True)[:8], flush=True)
hist2 = {}
num = 0
at2 = 0
viol2 = 0
while time.time() - t0 < secs:
    st = state0
    for _ in range(rng.choice([2, 2, 3])):
        st = apply(st, rng.choice(mv))
    E = elems(st)
    if len(set(E)) < 11 and False:
        continue
    c = total(E, n)
    num += 1
    hist2[c] = hist2.get(c, 0) + 1
    if c > 836930:
        print('RECORD BEATEN', c, E, flush=True)
    if c == 836930:
        at2 += 1
        i = info(E)
        if not r22cond(i):
            viol2 += 1
            print('AT 836930 AGAINST Remark R22\'\':', E, i, flush=True)
print('double and triple moves:', num, 'largest', max(hist2) if hist2 else None, 'with 836930:', at2, 'of them against Remark R22\'\':', viol2, 'seconds', round(time.time() - t0))
print('   the largest counts and how often:', sorted(hist2.items(), reverse=True)[:8])
