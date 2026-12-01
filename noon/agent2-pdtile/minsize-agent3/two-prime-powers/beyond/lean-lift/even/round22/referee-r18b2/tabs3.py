# tabs3.py -- second look: the numbers of the statements added after the reports, from their definitions.
from itertools import product
from math import comb

diff = []


def say(name, mine, text):
    ok = mine == text
    print(('ok   ' if ok else 'DIFF ') + name + ': mine %s, text %s' % (mine, text))
    if not ok:
        diff.append(name)


def Cs(r, w):
    if r < 0 or abs(w) > r or (r + w) % 2:
        return 0
    return comb(r, (r + w) // 2)


def Li(u):
    tot = 0
    for sig in product(*[range(-r, r + 1, 2) for r in u]):
        if sum(sig) == 0:
            continue
        ok = True
        for a in range(5):
            for b in range(a + 1, 5):
                r = u[a] + u[b]
                d = abs(sig[a] - sig[b])
                if r % 2 == 0 and r <= 12:
                    ok = ok and d == 0
                elif r % 2 == 1 and r <= 11:
                    ok = ok and (d == 7 or (d == 11 and r > 9))
        if ok:
            w = 1
            for r, s in zip(u, sig):
                w *= Cs(r, s)
            tot += w
    return tot


def Lh_choice(u, seven_hosts):
    """the count of the three types with each class of seven taken in ONE way (hosting or type seven)."""
    opts = []
    k7 = 0
    for r in u:
        if r == 5:
            o = [(5, 1, True), (-5, 1, True)]
        elif r == 7:
            o = [(5, 3, True), (-5, 3, True)] if seven_hosts[k7] else [(7, 1, False), (-7, 1, False)]
            k7 += 1
        elif r % 2 == 0:
            o = [(0, Cs(r, 0), False)]
        else:
            o = []
        opts.append(o)
    tot = 0
    for ch in product(*opts):
        if any(c[2] for c in ch) and sum(c[0] for c in ch) != 0:
            w = 1
            for c in ch:
                w *= c[1]
            tot += w
    return tot


def Lh1(u):
    n7 = sum(1 for r in u if r == 7)
    return max(Lh_choice(u, ch) for ch in product([True, False], repeat=n7))


def Lh(u):
    opts = []
    for r in u:
        if r == 5:
            o = [(5, 1, True), (-5, 1, True)]
        elif r == 7:
            o = [(5, 3, True), (-5, 3, True), (7, 1, False), (-7, 1, False)]
        elif r % 2 == 0:
            o = [(0, Cs(r, 0), False)]
        else:
            o = []
        opts.append(o)
    tot = 0
    for ch in product(*opts):
        if any(c[2] for c in ch) and sum(c[0] for c in ch) != 0:
            w = 1
            for c in ch:
                w *= c[1]
            tot += w
    return tot


SIX = [(6, 4, 4, 4, 4), (8, 4, 4, 4, 2), (6, 6, 4, 4, 2), (6, 6, 6, 2, 2), (8, 6, 4, 2, 2), (8, 8, 2, 2, 2)]
say('Lh1 (7,5,4,2,2), (7,7,2,2,2)', [Lh1((7, 5, 4, 2, 2)), Lh1((7, 7, 2, 2, 2))], [144, 144])
say('Lh  (7,5,4,2,2), (7,7,2,2,2)', [Lh((7, 5, 4, 2, 2)), Lh((7, 7, 2, 2, 2))], [240, 336])
iii_plus = []
iii_noF = []
other_diff = []
for s in SIX:
    w1 = w0 = 0
    for a in range(5):
        for b in range(a + 1, 5):
            u = list(s)
            u[a] -= 1
            u[b] -= 1
            u = tuple(u)
            li, l1, l0 = Li(u), Lh1(u), Lh(u)
            if l1 != l0 and tuple(sorted(u, reverse=True)) not in ((7, 5, 4, 2, 2), (7, 7, 2, 2, 2)):
                other_diff.append(u)
            w1 = max(w1, 128 + 2 * (li + l1))
            w0 = max(w0, 128 + 2 * (li + l0))
    iii_plus.append(w1)
    iii_noF.append(w0)
say('Lh1 = Lh for every other list that occurs', other_diff, [])
say('(III+) the six numbers', iii_plus, [152, 128, 480, 508, 528, 644])
say('(III+) without (F.1+)', iii_noF, [152, 128, 480, 508, 720, 1028])
SI = {SIX[0]: {4: 2048, 6: 1154}, SIX[1]: {4: 1920, 8: 1024}, SIX[2]: {4: 1928, 6: 1088}, SIX[3]: {6: 1028},
      SIX[4]: {4: 1808, 6: 1024, 8: 968}, SIX[5]: {8: 912}}
x4 = {SIX[0]: 0, SIX[1]: 0, SIX[2]: 0}                      # (a), (a), (b+)
NU = dict(zip(SIX, [8206, 7682, 7714, 7264, 7234, 6786]))
cplus = []
for s, w3 in zip(SIX, iii_plus):
    c = [b + 4 * (x4.get(s, 172) if r == 4 else 172) for r, b in SI[s].items()]
    c.append(128 + 688)
    c.append(w3 + 688)
    cplus.append(max(c))
say('(c+)', cplus, [2048, 1920, 1928, 1716, 2496, 1600])
say('Theorem R22 (iii) as it reads now', [121244 + m + NU[s] for s, m in zip(SIX, cplus)][1:], [130846, 130886, 130224, 130974, 129630])
say('(b+) the other cases of the list', [121244 + 1776 + 7714, 121244 + 1296 + 7714], [130734, 130254])
say('(b+) rows', [8432 + 0, 8400 + 24, 8400 + 22, 8390 + 32], [8432, 8424, 8422, 8422])
say('(vii)', [1792 + 128, 1680 + 128, 1920 + 688 + 7522, 1808 + 688 + 7134], [1920, 1808, 10130, 9630])
say('X146', [8400 + 170, max(8528, 8578, 8570, 8526) - 8432, 121244 + 1154 + 584 + 8206, 10254 - 584 - 4356, 10254 - 584 - 3812],
    [8570, 146, 131188, 5314, 5858])
NUB = [7522, 7134, 7242, 7144]
say('R22-U (b)', 2178 + 688 + 6780, 9646)
say('R22-U (c)', [2026 + 688 + v for v in NUB], [10236, 9848, 9956, 9858])
say('R22-U (c) each at most 10254, the first with 18 to spare', [all(2026 + 688 + v <= 10254 for v in NUB), 10254 - 10236], [True, 18])
say('R22-U (d)', [121244 + 10236, 121244 + 9646], [131480, 130890])
say('R22-U (e)', [2178 + 688 + 4614] + [1932 + 688 + v for v in NUB] + [10254 - 10142], [7480, 10142, 9754, 9862, 9764, 112])
say('R22-U (f) (H-T)', [2026 + 688, [10254 - v for v in NUB]], [2714, [2732, 3120, 3012, 3110]])
say('R22-U (f) (H-N), (H-E)', [6780 + 120, 10254 - 688 - 2178, 10254 - 688 - 2180, 2178 + 120 + 688 + 6780], [6900, 7388, 7386, 9766])
say('U20 Statement 4 (3) and with Statement 12', [1906 + 120, 1906 + 26], [2026, 1932])
print('DIFFERENCES:', diff if diff else 'none')
