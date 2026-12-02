# Referee: two multisets of sixteen elements that are NOT large and have 78 signings in N', as elements of Z_n, counted
# from the definition twice (the exact counter of refcyc.py; complex floating point).
import numpy as np
import refcyc as rc

def exact(el, primes):
    R = rc.residues(el, primes)
    bad = np.zeros((256, 256), dtype=bool)
    for ks in rc.divisors(primes):
        bad |= rc.bad16(R, primes, ks)
    return int((bad & ((rc.SUM8[:, None] + rc.SUM8[None, :]) != 0)).sum())

def floating(el, n):
    idx = np.arange(65536)
    SG = 1 - 2 * ((idx[:, None] >> np.arange(16)) & 1)
    bad = np.zeros(65536, dtype=bool)
    for e in range(2, n + 1):
        if n % e == 0:
            bad |= np.abs(SG @ np.exp(2j * np.pi * (np.array(el) % e) / e)) < 1e-7
    return int((bad & (SG.sum(axis=1) != 0)).sum())

def classes(el, q):
    c = {}
    for b in el:
        c[b % q] = c.get(b % q, 0) + 1
    return sorted(c.values(), reverse=True)

# (1) N_5 = 70 and 8 at 7: two full groups (7,1,1,1,1), (1^5) at the second level of 5; (4,2^6) at 7; on Z_175
P1 = [(5, 2), (7, 1)]
R1 = np.array([[a, b] for a, b in zip([0] * 7 + [5, 10, 15, 20] + [1, 6, 11, 16, 21], [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6])], dtype=np.int64)
n1, el1 = rc.crt(R1, P1)
print('Z_%d' % n1, sorted(el1), '; classes modulo 5:', classes(el1, 5), ', modulo 25:', classes(el1, 25), ', modulo 7:', classes(el1, 7),
      '; |N\'| exact', exact(el1, P1), ', floating', floating(el1, n1))
assert exact(el1, P1) == floating(el1, n1) == 78
# (2) N_5 empty: (7,4,1^5) at 7, (12,1,1,1,1) at 5, (6,1^10) at 11, (4,1^12) at 13; on Z_5005
P2 = [(5, 1), (7, 1), (11, 1), (13, 1)]
r7 = [1, 2, 3, 4, 5] + [0] * 7 + [6] * 4
r5 = [0] * 12 + [1, 2, 3, 4]
r13 = list(range(1, 13)) + [0] * 4
r11 = [None] * 16
for e in (12, 13, 14, 15, 0, 1):
    r11[e] = 0
k = 1
for e in range(16):
    if r11[e] is None:
        r11[e] = k; k += 1
R2 = np.array([[a, b, c, d] for a, b, c, d in zip(r5, r7, r11, r13)], dtype=np.int64)
n2, el2 = rc.crt(R2, P2)
print('Z_%d' % n2, sorted(el2), '; classes modulo 5:', classes(el2, 5), ', modulo 7:', classes(el2, 7), ', modulo 11:', classes(el2, 11),
      ', modulo 13:', classes(el2, 13), '; |N\'| exact', exact(el2, P2), ', floating', floating(el2, n2))
assert exact(el2, P2) == floating(el2, n2) == 78
print('ck_78: both have 78 and are not large (their classes modulo 5 are not a large list, and the first is not in one class modulo 5)')
