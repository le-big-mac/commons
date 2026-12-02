# Referee r20ab: the constants of statements 6 to 9 and 11, recomputed from the definitions (no signings)
from math import comb
def cs(k, w):  # number of signings of k elements with the sum w
    return comb(k, (k + w) // 2) if (k + w) % 2 == 0 and abs(w) <= k else 0
def eq(sizes):  # signings with equal sums other than 0 on classes of these sizes
    t = 0
    for u in range(-max(sizes), max(sizes) + 1):
        if u == 0: continue
        p = 1
        for s in sizes: p *= cs(s, u)
        t += p
    return t
F0 = comb(24, 12); T = 2 * comb(20, 11)
print('F0', F0, 'T', T)
print('E(8,6,6)', eq([8, 6, 6]), 'E(16,2,2)', eq([16, 2, 2]))
print('five equal sums (6,6,4,4,4)', eq([6, 6, 4, 4, 4]), '(6,6,4,4,2)', eq([6, 6, 4, 4, 2]), '(6,4,4,4,4)', eq([6, 4, 4, 4, 4]))
for l in ([4, 4, 4, 4, 4, 2, 2], [6, 4, 4, 4, 2, 2, 2], [6, 6, 4, 2, 2, 2, 2], [8, 4, 4, 2, 2, 2, 2], [8, 6, 2, 2, 2, 2, 2], [10, 4, 2, 2, 2, 2, 2], [12, 2, 2, 2, 2, 2, 2], [4, 4, 4, 4, 2, 2, 2], [6, 4, 4, 2, 2, 2, 2]):
    print('seven equal sums', l, eq(l))
s3852 = sum(cs(6, w) * cs(4, w) ** 3 * cs(2, w + t) for w in range(-6, 7) if w != 0 for t in (-2, 2))
print('3852?', s3852, '4366?', s3852 + 514)
print('31848?', eq([8, 6, 6]) + 72 + 4544, '31850?', eq([8, 6, 6]) + 72 + 4544 + 2)
print('7202?', 7200 + 514 - 512)
def tot(z, s, n): return T + 4 * z + s + n
rows = [('(i) 501954', tot(31848, 7714, 30928)), ('X7 (a) 501922', tot(31850, 7714, 28872 + 2016)), ('X7 (b) 501834', tot(31850, 7714, 28872 + 1920 + 8)),
        ('X7 (c) 501450', tot(31850, 7202, 30928)), ('(iii) 500598', tot(32346, 4366, 30928)), ('(iii) Z1 500926', tot(32428, 4366, 30928)),
        ('(iii) Y20 500662', tot(32362, 4366, 30928)), ('(iii) neither 502702', tot(32872, 4366, 30928)), ('(iv) 498850', tot(32872, 514, 30928)),
        ('(v) 500584', tot(32872, 2248, 30928)), ('(i) with X_W 31847: 501950', tot(31847, 7714, 30928)),
        ('map (delta) with 5174 and Theorem 7: ', tot(32872, 5174, 30928)), ('map (delta) with 5174 and Z1: ', tot(32428, 5174, 30928)),
        ('(beta), C not (16,2,2), with the cruder row 32626: ', tot(32626, 4366, 30928)),
        ('map 2.5 step 5: 501542', tot(31850, 7294, 30928)), ('map: 501798', tot(31850, 7550, 30928)),
        ('(6,4,4,4,2,2,2) with 7458: ', tot(31850, 7458, 28872 + 1920 + 8)), ('(6,6,4,2,2,2,2) with 7714-480: ', tot(31850, 7714 - 480, 28872 + 1800 + 8))]
for r in rows: print(r[0], r[1])
print('largest |Z(C)| that keeps (beta) at 501954:', (501954 - T - 4366 - 30928) // 4, ' and (delta) with 2248:', (501954 - T - 2248 - 30928) // 4, ' largest |S| that closes (delta) with 32872:', 501954 - T - 4 * 32872 - 30928)
print('F0 + 501954 =', F0 + 501954, ' F0 + 501450 =', F0 + 501450, ' 3^5*5^2*7*11 =', 3 ** 5 * 25 * 7 * 11)
print('RESULT: arithmetic printed')
