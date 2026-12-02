# Referee's own case lists for Lemmas P166, P148, Remark 8, Statement C and the theorem,
# from the text's definitions; the tables are parsed here from the source texts.
import re, sys
from math import comb

E = '/home/agent3/lean/lift-check/even/'
b = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078,
     13: 1260, 14: 4046, 15: 4654, 16: 15218}
Z = lambda r: comb(r, r // 2) if r % 2 == 0 else 0


def table(path, head, col):
    """the first table after the line that begins with `head`; column `col` (0 = the 3-split);
    returns split -> (first number of the cell, whole cell)."""
    out = {}
    on = False
    started = False
    for line in open(path, encoding='utf-8'):
        if line.startswith(head):
            on = True
            continue
        if not on:
            continue
        if line.startswith('| ('):
            started = True
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            s = tuple(int(x) for x in re.findall(r'\d+', cells[0]))
            cell = cells[col]
            first = int(re.match(r'\**(\d+)', cell).group(1))
            assert s not in out
            out[s] = (first, cell, cells)
        elif started and not line.startswith('|'):
            break
    return out


def splits(r):
    out = [(r,)]
    for a in range(r - 1, 0, -1):
        c = r - a
        if a >= c:
            out.append((a, c))
    for a in range(r, 0, -1):
        for c in range(a, 0, -1):
            e = r - a - c
            if 1 <= e <= c:
                out.append((a, c, e))
    return out


def m(s):
    if len(s) == 1:
        return 0
    p = 1
    for c in s:
        p *= b[c]
    return p


T16 = table(E + 'seventeen/t16/result.final.md', '**Theorem A16.**', 3)
T14 = table(E + 'fifteen/t14/result.final.md', '**Theorem A14.**', 3)
o16 = {s: v[0] for s, v in T16.items()}
o14 = {s: v[0] for s, v in T14.items()}
assert sorted(o16) == sorted(splits(16)) and len(o16) == 30, len(o16)
assert sorted(o14) == sorted(splits(14)) and len(o14) == 24, len(o14)
print('T16 table: 30 rows, the 3-splits of sixteen, each once; largest', max(o16.values()),
      'at', [s for s in o16 if o16[s] == max(o16.values())])
print('T14 table: 24 rows, the 3-splits of fourteen, each once; largest', max(o14.values()),
      'at', [s for s in o14 if o14[s] == max(o14.values())])
print('cells of T16 column four with more than one number:',
      [(s, v[1]) for s, v in T16.items() if not re.fullmatch(r'\**\d+\**', v[1])])
print('cells of T14 column four with more than one number:',
      [(s, v[1]) for s, v in T14.items() if not re.fullmatch(r'\**\d+\**', v[1])])


# is column four = N' + II + III where the cells are plain numbers (a look at what the column is)
def look(T, NP, name):
    odd = []
    for s, (first, cell, cells) in T.items():
        def num(c):
            mm = re.match(r'\(?\**(\d+)', c)
            return int(mm.group(1)) if mm else None
        two = cells[1]
        three = num(cells[2])
        if two.startswith('('):
            tot = NP + three
        else:
            tot = NP + num(two) + three
        if tot != first:
            odd.append((s, cells[1], cells[2], first, tot))
    print(name, ': rows where column four is not', NP, '+ II + III (II not added when in brackets):', odd)


look(T16, 136, 'T16')
look(T14, 34, 'T14')

# ---------- Lemma P166
P166_1 = {s: 20 * o16[s] for s in o16}
P166_2 = 2 * b[16] + 8 * max(o16.values()) + 12 * 136
P166_3 = {s: 2 * m(s) + 20 * o16[s] for s in o16}
print('P166 (1) largest', max(P166_1.values()), '; (2)', P166_2, '; (3):',
      sorted(P166_3.items(), key=lambda kv: -kv[1]))
assert max(P166_1.values()) == 46960 and P166_2 == 50852
L166 = max(max(P166_1.values()), P166_2, max(P166_3.values()))
assert L166 == 55384
# ---------- Lemma P148
S8 = {(6, 2): (4, 40), (5, 3): (8, 6), (4, 3, 1): (6, 0), (4, 2, 2): (8, 24), (3, 3, 2): (6, 4)}
P148_1 = {s: 70 * o14[s] for s in o14}
P148_2 = {s: O * b[14] + max(o14.values()) * M + 34 * (70 - M) for s, (O, M) in S8.items()}
P148_2[(6, 1, 1)] = max(O * b[14] + max(o14.values()) * (8 - O) + 34 * (70 - (8 - O)) for O in range(1, 9))
P148_3 = {s: 8 * m(s) + 70 * o14[s] for s in o14}
print('P148 (1) largest', max(P148_1.values()), '; (2):', sorted(P148_2.items(), key=lambda kv: -kv[1]))
print('P148 (3):', sorted(P148_3.items(), key=lambda kv: -kv[1]))
L148 = max(max(P148_1.values()), max(P148_2.values()), max(P148_3.values()))
assert L148 == 52324 and max(P148_1.values()) == 42980


# ---------- Remark 8: without the tables
def wo(r, NPr, coef_m, coef_o):
    Or = b[r] - Z(r)
    out = {}
    for s in splits(r):
        if len(s) == 2 and s[0] % 2 == 0 and s[1] % 2 == 0:
            o = NPr + b[s[0]] * b[s[1]] - Z(s[0]) * Z(s[1])
        else:
            o = Or
        out[s] = (coef_m * m(s) + coef_o * o, o)
    return out


W16 = wo(16, 136, 2, 20)
W14 = wo(14, 34, 8, 70)
R8_166 = max(max(v[0] for v in W16.values()), 2 * b[16] + 8 * 2348 + 12 * 136, 20 * 2348)
R8_148 = max(max(v[0] for v in W14.values()), max(P148_2.values()), 70 * 614)
print('Remark 8: P166 without the table:', R8_166, 'top', sorted(W16.items(), key=lambda kv: -kv[1][0])[:6])
print('Remark 8: P148 without the table:', R8_148, 'top', sorted(W14.items(), key=lambda kv: -kv[1][0])[:6])
# where the two-even-classes way is larger or smaller than the table
print('two even classes, sixteen: (R2)-way against the table:',
      [(s, W16[s][1], o16[s]) for s in W16 if len(s) == 2 and s[0] % 2 == 0])
print('two even classes, fourteen: (R2)-way against the table:',
      [(s, W14[s][1], o14[s]) for s in W14 if len(s) == 2 and s[0] % 2 == 0])

# ---------- Statement C and the theorem
NP = {8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 544}
goal = 3206110 - comb(24, 12)
print('C(24,12) =', comb(24, 12), '; 3206110 less that =', goal)
assert goal == 501954
for (x, y), pairs, pairs8 in (((16, 6), L166, R8_166), ((14, 8), L148, R8_148), ((12, 10), 56816, 56816)):
    Ecount = 2 * comb(x, x // 2 + 1) * comb(y, y // 2 + 1)
    S = NP[x + 2] * Z(y) + NP[y + 2] * Z(x) + NP[x + 2] * NP[y + 2] // 2
    # the Rules' (R4') minimum over the three choices, with NP(22) = 8206 for X u Y
    NPxy = 8206
    M = lambda r: comb(r, r // 2)
    tX = NPxy * NP[x + 2] / 2; tY = NPxy * NP[y + 2] / 2; tZ = NP[x + 2] * NP[y + 2] / 2
    uX = min(tX, NPxy * M(2), NP[x + 2] * M(y)); uY = min(tY, NPxy * M(2), NP[y + 2] * M(x))
    uZ = min(tZ, NP[x + 2] * M(y), NP[y + 2] * M(x))
    r4 = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
    r4p = min(tZ + uX + uY, tX + uY + uZ, tY + uX + uZ)
    row = Ecount + S + 2 * pairs + 30928
    print('row', (x, y, 2), ': E', Ecount, 'S\'', S, '(the Rules: (R4)', r4, ', (R4\')', r4p, ') III', 2 * pairs,
          'sum with 30928:', row, '; below 501954 by', goal - row, '; with 17440:', row - 30928 + 17440,
          '; total', comb(24, 12) + row, '; pairs allowed', (goal - Ecount - S - 30928) / 2,
          '; not heavy', (goal - Ecount - S - 17440) / 2, '; Remark 8 row', Ecount + S + 2 * pairs8 + 30928)
print('reflists.py done')
