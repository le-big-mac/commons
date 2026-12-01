# Referee's part E, the case of EQUAL split levels with the sums: for a class C of r = 15, 17, 19 elements whose 3-split
# is not the main one, col(s) = the column II of the proofs of T15's Lemma S / T17's S17 / T19's S19 (their five rules),
# and omax(s) = a bound, from the same rules, for the signings of II(C) whose sum is not +-3.
# A small class whose signings at its split level have sum 3w, with `a` signings for each w, gives at most
# a*beta + 2a*o <= a*(col + omax) pairs outside F_0.  Pure arithmetic.
from math import comb

nu = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26, 10: 254, 11: 92, 12: 932, 13: 330, 14: 3466, 15: 1204, 16: 13006, 17: 4448}
nup = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136}
NUODD = {15: 1202, 17: 4448, 19: 16668}


def splits(r):
    out = [(r,)]
    for a in range(r - 1, 0, -1):
        c = r - a
        if a >= c: out.append((a, c))
    for a in range(r, 0, -1):
        for c in range(a, 0, -1):
            e = r - a - c
            if 0 < e <= c: out.append((a, c, e))
    return out


def col_omax(s, r):
    if len(s) == 1: return 0, 0
    if len(s) == 2:
        if s[1] == 1: return 0, 0
        return NUODD[r], NUODD[r]            # II lies in N(C)
    a, b, c = s
    if c == 1:
        if b == 1: return None
        col = 2 * (nu[a + 1] // 2) * (nu[b + 1] // 2)
        if a % 2 == 1:
            z = 2 * (comb(a + 1, (a + 1) // 2) // 2) * (comb(b + 1, (b + 1) // 2) // 2)   # both of sum 0: sum 3w
            assert nu[a + 1] == comb(a + 1, (a + 1) // 2) + nup[a + 1] and nu[b + 1] == comb(b + 1, (b + 1) // 2) + nup[b + 1]
            return col, col - z
        return col, col
    odd = [x for x in s if x % 2 == 1]
    if len(odd) == 1:
        o = odd[0]; ev = [x for x in s if x % 2 == 0]
        col = min(nu[ev[0] + o] * 2 ** ev[1], nu[ev[1] + o] * 2 ** ev[0])
        return col, col
    M = 0; M1 = 0
    for sm in range(-min(s), min(s) + 1, 2):
        pr = 1
        for x in s: pr *= comb(x, (x + sm) // 2)
        M += pr
        if abs(sm) == 1: M1 += pr
    Np = nup[a + b] * 2 ** c + nup[a + c] * 2 ** b + nup[b + c] * 2 ** a
    return M + Np, M - M1 + Np


for r, main_term, a_list in ((19, 2 * comb(17, 9) + 2 * 544, [("three (1,1,1)", 1)]),
                             (17, None, [("five (3,1,1)", 3)]),
                             (15, None, [("seven (5,1,1)", 10), ("seven (3,3,1)", 9)])):
    rows = []
    for s in splits(r):
        if s == (r - 2, 1, 1): continue
        col, om = col_omax(s, r)
        rows.append((col + om, col, om, s))
    rows.sort(reverse=True)
    cols = sorted(((c, s) for _, c, _, s in rows), reverse=True)
    print("r = %d: %d 3-splits other than the main one; the largest column II: %s" % (r, len(rows), cols[:3]))
    print("   the largest col + omax:", rows[:5])
    for name, a in a_list:
        print("   %s at equal levels, C not of the main 3-split: at most %d * %d = %d pairs" % (name, a, rows[0][0], a * rows[0][0]))
print("main 3-splits, by the texts: nineteen 48620 + 2*544 = 49708; seventeen 3*12870 + 6*136 = 39426; fifteen 10*3432 + 20*34 = 35000, 9*3432 + 18*34 = 31500")

# ---- the three tables of the earlier texts (extracted by grep into col15.txt, col17.txt, col19.txt), against my own
# evaluation of the five rules: column II, column III (the product of the b(c_t)), the total
b = [0, 0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394, 57604, 65526]
def colII_rules(s, form15):
    if len(s) == 1: return 0
    if len(s) == 2:
        if s[1] == 1: return 0
        return nu[s[0]] * nu[s[1]] if form15 else 0
    return col_omax(s, sum(s))[0]
def mprod(s):
    if len(s) == 1: return 0
    p = 1
    for c in s: p *= b[c]
    return p
for fn, r, Ncol in (("col15.txt", 15, 1204), ("col17.txt", 17, 4448), ("col19.txt", 19, 16668)):
    rows = 0; diff = []; mxII = (-1, ()); mxIII = (-1, ()); mxT = (-1, ())
    for line in open(fn):
        f = [x.strip() for x in line.strip().strip("|").split("|")]
        s = tuple(int(x) for x in f[0].strip("()").split(","))
        N, II, III, tot = (int(x) for x in f[1:5])
        rows += 1
        mine = (Ncol, colII_rules(s, r == 15), mprod(s))
        if (N, II, III) != mine or tot != N + II + III: diff.append((s, (N, II, III, tot), mine))
        mxII = max(mxII, (II, s)); mxIII = max(mxIII, (III, s)); mxT = max(mxT, (tot, s))
    print("%s: %d rows of the table for %d elements; rows that differ from my evaluation of the rules: %d %s; largest II %s, largest III %s, largest total %s" % (fn, rows, r, len(diff), diff[:3], mxII, mxIII, mxT))
