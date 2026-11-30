# Second look: the rows of Lemma S21 again, by a program of the main referee written from the text's five rules,
# with nu'(18) = 544 or 2412, |N| <= 62838 or 62702 (E1), and the row (15,3,3) by the table's rule or by E4.
import re
from math import comb
b = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078, 13: 1260, 14: 4046, 15: 4654, 16: 15218, 17: 17394, 18: 57604, 19: 65526}
nu_odd = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1204, 17: 4448, 19: 16668}
def table(v18, nN, e4):
    nup = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: v18}
    def nu(r): return nu_odd[r] if r % 2 else comb(r, r // 2) + nup[r]
    rows = {}
    for a in range(21, 6, -1):
        for bb in range(min(a, 21 - a), -1, -1):
            c = 21 - a - bb
            if c > bb or c < 0: continue
            s = tuple(x for x in (a, bb, c) if x)
            if s == (19, 1, 1): continue
            if len(s) == 1 or s == (20, 1): II = III = 0
            elif len(s) == 2: II = 0; III = b[s[0]] * b[s[1]]
            elif s[2] == 1: II = 2 * (nu(s[0] + 1) // 2) * (nu(s[1] + 1) // 2); III = 0
            else:
                III = b[s[0]] * b[s[1]] * b[s[2]]
                odd = [x for x in s if x % 2]
                if len(odd) == 1:
                    c0 = odd[0]; ev = [x for x in s if x % 2 == 0]
                    II = min(nu(ev[0] + c0) * 2 ** ev[1], nu(ev[1] + c0) * 2 ** ev[0])
                else:
                    M = sum(comb(s[0], (s[0] + t) // 2) * comb(s[1], (s[1] + t) // 2) * comb(s[2], (s[2] + t) // 2) for t in range(-s[2], s[2] + 1, 2))
                    if e4 and s == (15, 3, 3): II = M + 3 * nup[18]
                    else: II = M + nup[s[0] + s[1]] * 2 ** s[2] + nup[s[0] + s[2]] * 2 ** s[1] + nup[s[1] + s[2]] * 2 ** s[0]
            rows[s] = (nN, II, III, nN + II + III)
    return rows
text = {}
for line in open('/home/agent3/lean/lift-check/even/round21/o21/result.as-at-second-look.md'):
    m = re.match(r'\| \(([0-9,]+)\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|', line)
    if m: text[tuple(int(x) for x in m.group(1).split(','))] = tuple(int(m.group(i)) for i in (2, 3, 4, 5))
base = table(544, 62838, False)
print("rows computed:", len(base), "; rows of the table in the text as at the second look:", len(text), "; rows that differ:", [s for s in base if text.get(s) != base[s]])
def top(rows, k=4): return sorted(((v[3], s) for s, v in rows.items()), reverse=True)[:k]
for v18 in (544, 2412):
    for nN in (62838, 62702):
        for e4 in (False, True):
            print("nu'(18) = %4d, |N| <= %d, (15,3,3) by %s: the four largest rows: %s" % (v18, nN, "E4" if e4 else "the table's rule", top(table(v18, nN, e4))))
r = table(544, 62838, True); r0 = table(544, 62838, False)
m1 = max(v[1] + v[2] for v in r.values()); m0 = max(v[1] + v[2] for v in r0.values())
print("the largest II + III: by the table", m0, "at", [s for s, v in r0.items() if v[1] + v[2] == m0], "; with E4", m1, "at", [s for s, v in r.items() if v[1] + v[2] == m1])
print("moduli prime to 5, other first splits: 14082 +", m0, "=", 14082 + m0, "; with E4:", 14082 + m1)
print("moduli prime to 7, other first splits: as returned 215998 - 13006 =", 215998 - 13006, "; with E4: 48620 + 1212 +", m1, "=", 48620 + 1212 + m1)
print("(15,3,3): II by E4 with 544:", r[(15, 3, 3)][1], "row", r[(15, 3, 3)][3], "less 136:", r[(15, 3, 3)][3] - 136, "; (17,3,1):", r[(17, 3, 1)][3], "less 136:", r[(17, 3, 1)][3] - 136)
r2 = table(2412, 62838, True); print("(15,3,3) by E4 with 2412: II", r2[(15, 3, 3)][1], "row", r2[(15, 3, 3)][3], "; (13,5,3) with 2412:", r2[(13, 5, 3)], "; (17,3,1) with 2412:", r2[(17, 3, 1)])
print("sums: E1", 48620 + 12870 + 932 + 254 + 20 + 6, 48620 + 10398 + 1212, 38610 + 13006 + 1212, "; E2", 184756 + 48620 + 9240 + 1212 + 1052, "; E3", 184756 + 12870 + 1212 + 26, 184756 + 10398 + 1212 + 128, "; pure counts", 2 * comb(15, 8), 2 * comb(13, 7) * 3, 2 * comb(11, 6) * comb(5, 3), 2 * comb(9, 5) * comb(7, 4), 2 * comb(11, 6) * 9)
