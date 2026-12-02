# sums2.py -- checks copy of the second look.  Every sum of the tables of Theorem 6 (a) and Theorem 7 of the REVISED text,
# from E by the binomial formula and the summands that the tables name; each compared with the number that stands in the text.
from math import comb
def E(k):
    tot = 0
    for u in range(-min(k), min(k) + 1):
        if u == 0: continue
        p = 1
        for x in k:
            if (x + u) % 2: p = 0; break
            p *= comb(x, (x + u) // 2)
        tot += p
    return tot
txt = open('../../z20/result.as-at-second-look.md', encoding='utf-8').read()
bad = 0
def chk(name, got, want):
    global bad
    ok = got == want and str(want) in txt
    if not ok: bad += 1
    print(f"{name}: computed {got}, text {want}, {'equal and the number stands in the text' if ok else 'DIFFERS or is not in the text'}")
II = {(16,2,2): 64, (14,4,2): 48, (12,6,2): 30, (12,4,4): 48, (10,8,2): 0, (10,6,4): 8, (8,8,4): 0, (8,6,6): 2}
III6 = {(8,6,6): 4544, (16,2,2): 4 * 2208, (12,4,4): 36 * 146, (10,6,4): 6 * 828, (12,6,2): 7408, (8,8,4): 4512, (14,4,2): 12 * 580, (10,8,2): 7008}
Etxt = {(8,6,6): 27232, (16,2,2): 22880, (12,4,4): 26334, (10,6,4): 26640, (12,6,2): 23760, (8,8,4): 26656, (14,4,2): 24024, (10,8,2): 23520}
T6 = {(8,6,6): (31776, 31850, None), (16,2,2): (31712, 31848, None), (12,4,4): (31590, 31710, 31686), (10,6,4): (31608, 31688, 31664),
      (12,6,2): (31168, 31270, None), (8,8,4): (31168, 31240, 31216), (14,4,2): (30984, 31104, 31080), (10,8,2): (30528, 30600, None)}
for k in T6:
    chk(f"Theorem 6 (a) {k} E", E(k), Etxt[k])
    chk(f"Theorem 6 (a) {k} E + III", E(k) + III6[k], T6[k][0])
    chk(f"Theorem 6 (a) {k} + 72 + II", E(k) + III6[k] + 72 + II[k], T6[k][1])
    if T6[k][2] is not None: chk(f"Theorem 6 (a) {k} with 48 for 72", E(k) + III6[k] + 48 + II[k], T6[k][2])
chk("Theorem 6 (a) (16,2,2) with 32 for II", E((16,2,2)) + 4 * 2208 + 72 + 32, 31816)
chk("Theorem 6 (a) (14,4,2) with 7368", E((14,4,2)) + 7368 + 72 + 48, 31512)
chk("Theorem 6 (a) (14,4,2) with 7368 and 48", E((14,4,2)) + 7368 + 48 + 48, 31488)
chk("Theorem 6 (b) (16,2,2) without the kind E", E((16,2,2)) + 4 * 2208 + 72, 31784)
chk("Theorem 6 (d) 4 * 31850", 4 * 31850, 127400)
S7 = {(16,2,2): 1088, (10,6,4): 738, (12,4,4): 708, (8,6,6): 468, (8,8,4): 976, (12,6,2): 680, (14,4,2): 816, (10,8,2): 1072}
III7 = dict(III6); III7[(16,2,2)] = 4 * 2226
T7 = {(16,2,2): 32872, (10,6,4): 32346, (12,4,4): 32298, (8,6,6): 32244, (8,8,4): 32144, (12,6,2): 31848, (14,4,2): 31800, (10,8,2): 31600}
for k in T7: chk(f"Theorem 7 {k}", E(k) + S7[k] + III7[k], T7[k])
alts = [("(10,6,4) with 724", (10,6,4), 724, 4968, 32332), ("(10,6,4) with 672", (10,6,4), 672, 4968, 32280), ("(10,6,4) with 850", (10,6,4), 850, 4968, 32458),
        ("(10,6,4) with 884", (10,6,4), 884, 4968, 32492), ("(12,4,4) with 600", (12,4,4), 600, 5256, 32190), ("(12,4,4) with 816", (12,4,4), 816, 5256, 32406),
        ("(8,6,6) with 850", (8,6,6), 850, 4544, 32626), ("(8,8,4) with 800", (8,8,4), 800, 4512, 31968), ("(8,8,4) with 976 and 4896", (8,8,4), 976, 4896, 32528),
        ("(8,8,4) with 1120", (8,8,4), 1120, 4512, 32288), ("(14,4,2) with 7368", (14,4,2), 816, 7368, 32208), ("(10,8,2) with 1080", (10,8,2), 1080, 7008, 31608),
        ("(16,2,2) with 544 (part 7)", (16,2,2), 544, 4 * 2226, 32328)]
for name, k, s, iii, want in alts: chk("Theorem 7 " + name, E(k) + s + iii, want)
# what the sentence "> 32346 only for (16,2,2)" needs
rows = {k: E(k) + S7[k] + III7[k] for k in T7}
print("rows of Theorem 7 above 32346:", sorted(k for k, v in rows.items() if v > 32346), "; above 32319:", sorted(k for k, v in rows.items() if v > 32319))
print("(8,8,4) with T20's 1120 for S:", E((8,8,4)) + 1120 + 4512, "(above 32346:", E((8,8,4)) + 1120 + 4512 > 32346, ")")
print("(12,4,4) with T20's 816:", E((12,4,4)) + 816 + 5256, "; (10,6,4) with 738 and T20's 5568:", E((10,6,4)) + 738 + 5568, "; with 884 and 5568:", E((10,6,4)) + 884 + 5568)
print("Remark 10: 335920 + 4*31848 + 7714 + 30928 =", 335920 + 4*31848 + 7714 + 30928, "; with 31850:", 335920 + 4*31850 + 7714 + 30928, "; 501954 - 335920 - 4*31850 =", 501954 - 335920 - 4*31850)
print("3206100 - 3205724 =", 3206100 - 3205724, "; 3206110 - 3205734 =", 3206110 - 3205734, "; 3206110 - 3205724 =", 3206110 - 3205724, "; 3206100 - 3205596 =", 3206100 - 3205596)
print("numbers that differ or are missing:", bad)
