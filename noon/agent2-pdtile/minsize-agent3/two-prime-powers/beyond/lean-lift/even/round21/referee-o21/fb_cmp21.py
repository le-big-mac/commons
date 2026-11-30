# Copy B: O21's rows (nu'(18) = 544) against T21's rows (nu'(18) = 2412), row by row, with my own rows for both.
import re, subprocess, sys
from math import comb
def table(NUP18, B18=57604, NB=62838):
    nu = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1204, 17: 4448, 19: 16668}
    nup = dict(zip(range(2, 20, 2), [0, 0, 0, 0, 2, 8, 34, 136, NUP18]))
    for r in nup:
        nu[r] = comb(r, r // 2) + nup[r]
    b = dict(zip(range(1, 20), [0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394, B18, 65526]))
    out = {}
    for a in range(21, 0, -1):
        for bb in range(min(a, 21 - a), -1, -1):
            c = 21 - a - bb
            if c > bb:
                continue
            s = tuple(x for x in (a, bb, c) if x > 0)
            if s == (19, 1, 1):
                continue
            if len(s) == 1 or (len(s) == 2 and s[1] == 1):
                II, III = 0, 0
            elif len(s) == 2:
                II, III = 0, b[s[0]] * b[s[1]]
            elif c == 1:
                II, III = 2 * (nu[a + 1] // 2) * (nu[bb + 1] // 2), 0
            else:
                III = b[a] * b[bb] * b[c]
                odd = [x for x in s if x % 2]
                if len(odd) == 1:
                    o = odd[0]; ev = list(s); ev.remove(o)
                    II = min(nu[ev[0] + o] * 2 ** ev[1], nu[ev[1] + o] * 2 ** ev[0])
                else:
                    M = sum(comb(a, (a + t) // 2) * comb(bb, (bb + t) // 2) * comb(c, (c + t) // 2) for t in range(-c, c + 1, 2))
                    II = M + nup[a + bb] * 2 ** c + nup[a + c] * 2 ** bb + nup[bb + c] * 2 ** a
            out[s] = (II, III, NB + II + III)
    return out
o_mine = table(544)
t_mine = table(2412)
O = open("/home/agent3/lean/lift-check/even/round21/o21/result.as-returned.md").read()
T = open("/home/agent3/lean/lift-check/even/round21/t21/result.as-returned.md").read()
o_text = {}
for mm in re.finditer(r"^\|\s*\(([0-9, ]+)\)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*$", O, re.M):
    s = tuple(int(x) for x in mm.group(1).split(","))
    o_text[s] = (int(mm.group(3)), int(mm.group(4)), int(mm.group(5)))
t_text = {}
for mm in re.finditer(r"\(([0-9,]+)\): (\d+) \+ (\d+), (\d+)", T):
    s = tuple(int(x) for x in mm.group(1).split(","))
    if sum(s) == 21:
        v = (int(mm.group(2)), int(mm.group(3)), int(mm.group(4)))
        assert s not in t_text or t_text[s] == v, s
        t_text[s] = v
print("rows: mine", len(o_mine), " O21's text", len(o_text), " T21's text", len(t_text))
print("O21's text against my rows with 544: differing", [s for s in o_mine if o_text.get(s) != o_mine[s]])
print("T21's text against my rows with 2412: differing", [s for s in t_mine if t_text.get(s) != t_mine[s]])
diff = [s for s in o_mine if o_text[s] != t_text[s]]
print("rows where O21's text and T21's text differ:", len(diff))
for s in diff:
    print("  ", s, "O21 (II, III, total)", o_text[s], " T21", t_text[s], " difference of totals", t_text[s][2] - o_text[s][2])
print("rows equal in both texts:", len(o_mine) - len(diff))
print("largest row: O21", max((v[2], s) for s, v in o_text.items()), " T21", max((v[2], s) for s, v in t_text.items()))
print("second largest: O21", sorted(((v[2], s) for s, v in o_text.items()), reverse=True)[:4])
print("second largest: T21", sorted(((v[2], s) for s, v in t_text.items()), reverse=True)[:4])
# other numbers for eighteen elements
for n18, name in ((1312, "T19's Remark C18' (a)+(b)"), (1388, "T19's Remark C18' (a)"), (800, "T18's Lemma C18")):
    t = table(n18)
    print("with nu'(18) =", n18, name, ": largest", max((v[2], s) for s, v in t.items()))
t = table(544, B18=57898)
print("with b(18) = 57898 (T18's own): row (18,3):", t[(18, 3)], " largest", max((v[2], s) for s, v in t.items()))
t = table(544, B18=89204)
print("with b(18) = 89204: row (18,3):", t[(18, 3)])
