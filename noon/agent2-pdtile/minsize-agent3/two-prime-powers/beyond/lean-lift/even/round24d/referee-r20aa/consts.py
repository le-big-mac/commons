# Referee r20aa: the constants of statements 1-5 and 10, recomputed from the text's definitions.
from math import comb
from itertools import product
def Cs(k, w):
    return comb(k, (k + w) // 2) if (k + w) % 2 == 0 and abs(w) <= k else 0
print('|T| = 2*C(20,11) =', 2 * comb(20, 11))
tot = 0; terms = {}
for w in range(-6, 7):
    if w == 0: continue
    for tau in (2, -2):
        t = Cs(6, w) * Cs(4, w) ** 3 * Cs(2, w + tau)
        if t: terms[(w, tau)] = t
        tot += t
print('3852: sum =', tot, terms, '; 3852+514 =', tot + 514)
# Lemma V22 by brute force over the class sums: (k = i): u on odd classes, v on even, u - v = +-7 (or +-11 for eleven elements)
def kind_i(sizes):
    odd = [s for s in sizes if s % 2]; even = [s for s in sizes if s % 2 == 0]
    n = 0; pats = set()
    for u in range(-min(odd), min(odd) + 1):
        for v in range(-min(even), min(even) + 1):
            if all(Cs(s, u) for s in odd) and all(Cs(s, v) for s in even):
                ok = True
                for so in odd:
                    for se in even:
                        r = so + se
                        allowed = (7, -7) if r <= 9 else (7, -7, 11, -11)
                        if (u - v) not in allowed: ok = False
                if ok:
                    c = 1
                    for s in odd: c *= Cs(s, u)
                    for s in even: c *= Cs(s, v)
                    n += c; pats.add((u, v, c))
    return n, sorted(pats)
for sizes in ((5, 5, 4, 4, 4), (6, 5, 4, 4, 3), (6, 6, 4, 3, 3)):
    print(sizes, 'kind k = i:', kind_i(sizes))
print('kind k > i for (5,5,4,4,4): 2*C(4,2)^3 =', 2 * comb(4, 2) ** 3, '; 178+432 =', 178 + 432, '; 514+610 =', 514 + 610, '; 514+60 =', 574, '; 514+72 =', 586, '; 2*1124 =', 2248)
print('Lemma Y20: 2*C(16,9) =', 2 * comb(16, 9), '; 544+34 =', 544 + 34, '; 22880+578+8904 =', 22880 + 578 + 8904, '; with 544:', 22880 + 544 + 8904, '; 4*2226 =', 4 * 2226)
T = 335920
print('Theorem (iii): with 32428:', T + 4 * 32428 + 4366 + 30928, '; with 32362:', T + 4 * 32362 + 4366 + 30928, '; with 32328:', T + 4 * 32328 + 4366 + 30928, '; with 32346:', T + 4 * 32346 + 4366 + 30928, '; with 32872:', T + 4 * 32872 + 4366 + 30928)
print('(iv):', T + 4 * 32872 + 514 + 30928, '; (v):', T + 4 * 32872 + 2248 + 30928, '; (i):', T + 4 * 31848 + 7714 + 30928)
print('I24 (c): 7692+514 =', 7692 + 514, '; 7200+514 =', 7200 + 514, '; 4614+560 =', 4614 + 560)
print('delta by list: 2*574 =', 2 * 574, '; 2*586 =', 2 * 586)
