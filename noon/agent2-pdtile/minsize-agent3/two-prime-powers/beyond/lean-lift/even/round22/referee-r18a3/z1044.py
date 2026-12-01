# Referee: is the 8330 of Lemma H22 (a) for the 3-split (10,4,4) attained?  A class of eighteen C on Z_8505 = Z_(3^5*5*7):
# C_10 with 3-split (6,2,2), its six parting into pairs one level higher; Y, Z four elements each, congruent modulo 3^5;
# modulo 7: C_10 u Y and C_10 u Z are each one full group (2^7); modulo 5: classes (6,4,4,4) on four residues (case alpha).
import sys, random
import cnt22 as L

rng = random.Random(int(sys.argv[1]))
trials = int(sys.argv[2])
n = 8505
mods = [243, 5, 7]
coef = []
for mm in mods:
    o = n // mm
    coef.append(o * pow(o, -1, mm) % n)
# 3-adic digits (five digits, least first)
dig = []
for u in range(3):          # the six of C_10: three pairs, parting at the third digit
    dig += [[0, 0, u, 0, 0]] * 2
dig += [[0, 1, 0, 0, 0]] * 2  # a pair of C_10
dig += [[0, 2, 0, 0, 0]] * 2  # a pair of C_10
dig += [[1, 0, 0, 0, 0]] * 4  # Y
dig += [[2, 0, 0, 0, 0]] * 4  # Z
r7 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 5, 5, 6, 6]
best = {}
for t in range(trials):
    # modulo 5: sizes 6, 4, 4, 4 on the residues 1..4, dealt pair by pair or element by element
    if rng.random() < 0.7:
        units = [[2 * u, 2 * u + 1] for u in range(9)]
    else:
        units = [[u] for u in range(18)]
    rng.shuffle(units)
    order = [x for u in units for x in u]
    r5 = [None] * 18
    for pos, x in enumerate(order):
        r5[x] = 1 if pos < 6 else (2 if pos < 10 else (3 if pos < 14 else 4))
    r7t = r7[:]
    if rng.random() < 0.5:
        # another deal modulo 7 that keeps both unions (2^7): permute inside C_10
        a = list(range(10))
        rng.shuffle(a)
        r7t = [r7[a[x]] if x < 10 else r7[x] for x in range(18)]
    C = []
    for x in range(18):
        v = sum(dg * 3 ** k for k, dg in enumerate(dig[x])) * coef[0] + r5[x] * coef[1] + r7t[x] * coef[2]
        C.append(v % n)
    Z = L.zset(C, n, 9)
    z = int(Z.sum())
    # the two signings u on C_10, -u on Y and Z: index 0..9 sign +, 10..17 sign -  (bit 1 = sign -1)
    lo = 0
    hi = 0
    for x in range(18):
        if x >= 10:
            if x < 9:
                lo |= 1 << x
            else:
                hi |= 1 << (x - 9)
    inz = bool(Z[lo, hi])
    best[z] = best.get(z, 0) + 1
    if t < 3 or z > 8328:
        print('Z(C) =', z, ' the signing (+ on C_10, - on Y, Z) in Z(C):', inz, C, flush=True)
print('trials', trials, 'values of |Z(C)| and how often:', sorted(best.items(), reverse=True)[:6])
