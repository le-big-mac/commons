# The tables copy's recomputation of Theorem 7 (Z20) from the table of T20's Theorem A20.
# Written from the text's words; not from the author's rows20.py.
import re, sys
from math import comb
from itertools import product

SRC = '/home/agent3/lean/lift-check/even/round20/t20/result.final.md'
lines = open(SRC, encoding='utf-8').read().split('\n')
# the table of Theorem A20: the first table after the line that begins with "**Theorem A20"
start = [i for i, l in enumerate(lines) if l.startswith('**Theorem A20')]
assert len(start) == 1, start
i = start[0]
while not lines[i].startswith('| 3-split'):
    i += 1
head = [c.strip() for c in lines[i].strip().strip('|').split('|')]
print('header:', head)
assert head[:4] == ['3-split', 'equal sums', 'II other', 'III']
i += 2
rows = {}
order = []
while lines[i].startswith('| ('):
    cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
    split = tuple(int(x) for x in re.findall(r'\d+', cells[0]))
    def nums(cell):
        out = []
        for piece in cell.split(';'):
            piece = piece.strip()
            m = re.match(r'(\d+)(.*)$', piece)
            assert m, (split, cell)
            out.append((int(m.group(1)), m.group(2).strip()))
        return out
    rows[split] = {'E': nums(cells[1]), 'II': nums(cells[2]), 'III': nums(cells[3]), 'N': nums(cells[4])}
    order.append(split)
    i += 1
print('rows read:', len(order))

# independent count of the 3-splits of twenty: partitions of 20 into at most three parts
parts = set()
for a in range(20, 0, -1):
    for b in range(0, a + 1):
        for c in range(0, b + 1):
            if a + b + c == 20:
                parts.add(tuple(x for x in (a, b, c) if x > 0))
print('partitions of 20 into at most three parts:', len(parts))
assert parts == set(order), (parts ^ set(order))

def uncond_min(cell):
    """smallest number of the cell that is not said under a condition (no word 'under')"""
    ok = [v for v, mark in cell if 'under' not in mark]
    return min(ok)

def cond(cell):
    return [(v, mark) for v, mark in cell if 'under' in mark]

even3 = [s for s in order if len(s) == 3 and all(x % 2 == 0 for x in s)]
print('rows of three even classes:', len(even3), even3)

def Efun(k):
    tot = 0
    for u in range(-min(k), min(k) + 1):
        if u == 0:
            continue
        if any((x + u) % 2 for x in k):
            continue
        t = 1
        for x in k:
            t *= comb(x, (x + u) // 2)
        tot += t
    return tot

# the numbers Theorem 7 names for the eight rows (typed from the text of Theorem 7; held against sources by reading)
T7 = {
    (16, 2, 2): (22880, 1088, 8904),
    (10, 6, 4): (26640, 850, 4968),
    (12, 4, 4): (26334, 816, 5256),
    (8, 8, 4): (26656, 1120, 4512),
    (8, 6, 6): (27232, 468, 4544),
    (12, 6, 2): (23760, 680, 7408),
    (14, 4, 2): (24024, 816, 6960),
    (10, 8, 2): (23520, 1072, 7008),
}
T7sum = {(16, 2, 2): 32872, (10, 6, 4): 32458, (12, 4, 4): 32406, (8, 8, 4): 32288, (8, 6, 6): 32244,
         (12, 6, 2): 31848, (14, 4, 2): 31800, (10, 8, 2): 31600}
# Theorem 6 (a): E, III, E + III, + 72 + II
T6 = {
    (8, 6, 6): (27232, 4544, 31776, 2, 31850),
    (16, 2, 2): (22880, 8832, 31712, 64, 31848),
    (12, 4, 4): (26334, 5256, 31590, 48, 31710),
    (10, 6, 4): (26640, 4968, 31608, 8, 31688),
    (14, 4, 2): (24024, 7368, 31392, 48, 31512),
    (12, 6, 2): (23760, 7408, 31168, 30, 31270),
    (8, 8, 4): (26656, 4512, 31168, 0, 31240),
    (10, 8, 2): (23520, 7008, 30528, 0, 30600),
}
assert set(T7) == set(even3) == set(T6)

print()
print('--- the eight rows of three even classes ---')
alone = []
for s in even3:
    r = rows[s]
    E_tab = uncond_min(r['E']); S_tab = uncond_min(r['II']); III_tab = uncond_min(r['III'])
    E_f = Efun(s)
    e7, s7, iii7 = T7[s]
    print(s, 'T20 cells: E', r['E'], 'II other', r['II'], 'III', r['III'])
    print('    E by the binomial formula:', E_f, '| T20:', E_tab, '| Theorem 7:', e7, '| Theorem 6:', T6[s][0],
          '| equal:', E_f == E_tab == e7 == T6[s][0])
    print('    S: T20 least unconditional', S_tab, '(conditional:', cond(r['II']), ') | Theorem 7:', s7,
          '| same as T20:', S_tab == s7)
    print('    III: T20 least unconditional', III_tab, '| Theorem 7:', iii7, '| Theorem 6:', T6[s][1])
    tot7 = e7 + s7 + iii7
    print('    Theorem 7 sum:', tot7, 'as stated:', T7sum[s], 'equal:', tot7 == T7sum[s])
    e6, iii6, ei6, ii6, tot6 = T6[s]
    print('    Theorem 6: E + III =', e6 + iii6, 'stated', ei6, '| + 72 + II =', e6 + iii6 + 72 + ii6, 'stated', tot6,
          '| equal:', e6 + iii6 == ei6 and e6 + iii6 + 72 + ii6 == tot6)
    alone.append((E_tab + S_tab + III_tab, s))
alone.sort()
print("with T20's columns alone (least unconditional number of each cell):", alone)

print()
print('--- the 36 other rows ---')
others = []
for s in order:
    if s in even3:
        continue
    r = rows[s]
    E_tab = uncond_min(r['E']); S_tab = uncond_min(r['II']); III_tab = uncond_min(r['III'])
    assert E_tab == 0, s
    if len(s) == 1:
        val = 0; how = 'Z empty'
        assert S_tab == 0 and III_tab == 0
    elif len(s) == 2:
        val = III_tab; how = 'III'
        assert S_tab == 0, s   # for two classes the column II is not added in T20 (it lies in N')
    else:
        val = S_tab + III_tab; how = 'II + III'
    others.append((val, s, how, r['II'], r['III']))
print('number of other rows:', len(others))
others.sort(reverse=True)
for val, s, how, c2, c3 in others[:8]:
    print('   ', val, s, how, 'II', c2, 'III', c3)
print('largest of the 36:', others[0][0], 'at', others[0][1])
dag = [(s, rows[s]['III']) for s in order if s not in even3 and len(rows[s]['III']) > 1]
print('rows among the 36 with a marked number in III:', dag)
dag2 = [(s, rows[s]['II']) for s in order if s not in even3 and len(rows[s]['II']) > 1]
print('rows among the 36 with a marked number in II:', dag2)

print()
allv = sorted([(T7sum[s], s) for s in even3] + [(v, s) for v, s, *_ in others], reverse=True)
print('largest of all 44:', allv[0], '; next:', allv[1:9])
print('rows above 32458:', [s for v, s in allv if v > 32458])
print('rows above 32319:', [(v, s) for v, s in allv if v > 32319])
print('rows above 31776:', [(v, s) for v, s in allv if v > 31776])
print('rows above 30688:', [(v, s) for v, s in allv if v > 30688])
# the alternatives the text names
print('(10,6,4) with 5568:', 26640 + 850 + 5568, '(text: 33058)')
print('(8,6,6) with 850:', 27232 + 850 + 4544, '(text: 32626)')
print('(14,4,2) with 7368:', 24024 + 816 + 7368, '(text: 32208)')
print('4*2226 =', 4 * 2226, '; 36*146 =', 36 * 146, '; 6*828 =', 6 * 828, '; 12*580 =', 12 * 580, '; 4*2208 =', 4 * 2208, '; 2208+18 =', 2208 + 18)
print('(16,2,2) with 578 for S:', 22880 + 578 + 8904, '(text part 7: 32362)')
print('thresholds: 5130 ->', 26640 + 5130 + 72 + 8, '; 5056 ->', 26640 + 5056 + 72 + 8)
