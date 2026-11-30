# one-off edit of tables18.py after the referees' reports (run through the cap script); no counting
s = open('tables18.py').read()
old = "assert 168 + M7 + M11 + M13 + 96 == 552 and SECOND5 + APART + 96 <= 552            # Lemma E666, the cases of at most 256\n"
new = old + '''# ---- added after the referees' reports
# the first report's (i): the EXACT numbers of signings outside sum 0 bad at 5^i, for every structure of one level
# (full groups with sizes of one parity; the R other elements in subclasses of even sizes 2a_u: factor prod C(2a_u, a_u))
def _evenparts(h):
    return list(set(p for k in range(1, h + 1) for p in partitions(h, k))) if h else [()]
EXACT5 = set()
for (groups, R), v in T5_18.items():
    if R % 2 or v == 0: continue
    base = v // comb(R, R // 2)
    for p in _evenparts(R // 2):
        w = base
        for a in p: w *= comb(2 * a, a)
        EXACT5.add(w)
assert not any(163 <= v <= 168 for v in EXACT5) and 162 in EXACT5 and max(v for v in EXACT5 if v <= 168) == 162
assert not any(141 <= v <= 159 for v in EXACT5)
# the first report's (ii): Lemma N18 (d) for the structures with a first-tool number in (140, 256]
MID2 = {k: v for k, v in T5_18.items() if 140 < v <= 256}
for (groups, R), v in MID2.items():
    assert R <= 6 and len(groups) <= 2 and len(groups) + R // 2 <= 4
    assert all(sorted(g)[-1] + sorted(g)[-2] <= 12 for g in groups)
    assert any(1 in g for g in groups) or (len(groups) == 1 and max(groups[0]) <= 8)
assert len(MID2) == len(MID) + 4
# Remark E666': the last case of Lemma E666 (7) by the two referees' roads
assert 96 + 162 + M7 + M11 + M13 == 546 and (64 + 48 + 48) // 2 == 80 and 80 + 168 + M7 + M11 + M13 == 536 and 80 + 140 + M7 + M11 + M13 == 508 and 96 + M7 + M11 + M13 == 384
# the third report's change 1: the rows (15,3), (10,6,2), (8,8,2)
L153 = 2 * 4158                # Lemma L153 (a): statements only (T15's Remark S')
L153B = max(2 * 1202, 3432 + 2 * 34, 2 * 2796, 2 * 2520)      # Lemma L153 (b): by the level, with the columns II and III of T15's table
assert L153B == 5592 and max(4654 + 1236, L153) == 8316
BAD10 = {(6, 2, 2): 40, (7, 3): 38, (4, 4, 2): 34, (5, 5): 34, (4, 3, 3): 38, (8, 2): 18, (5, 3, 2): 30, (6, 4): 14, (9, 1): 2, (8, 1, 1): 28, (7, 2, 1): 2, (6, 3, 1): 26, (5, 4, 1): 22, (10,): 2}   # N1's Theorem 5, in signings of 1024
BADALL = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78}
def _p106():
    out = {'O_K empty': 40 * 20, 'j_K <= j_C': 2 * 292 + 8 * 40 + 12 * 2}
    for sp, o in BAD10.items():
        if sp == (10,): continue
        iii = 1
        for r in sp: iii *= BADALL[r]
        out[sp] = 2 * iii + 20 * o
    return out
P106CASES = _p106(); P106 = max(P106CASES.values()); assert P106 == 976 and P106CASES[(6, 2, 2)] == 976
S8 = {(4, 2, 2): (8, 24), (5, 3): (8, 6), (6, 2): (4, 40), (3, 3, 2): (6, 4), (4, 3, 1): (6, 0)}     # T16's Lemma S8: (|O| at most, M at most)
P88CASES = {sp: 78 * o + 8 * m for sp, (o, m) in S8.items()}; P88CASES[(6, 1, 1)] = 78 * 8; P88CASES['O_C empty'] = 8 * 70
P88 = max(P88CASES.values()); assert P88 == 816
'''
assert old in s; s = s.replace(old, new)
old = "    if len(s) == 2:\n        a, b = s\n        if b == 1: return (0, 0, 0)\n"
new = old + "        if (a, b) == (15, 3) and NEW: return (0, 0, min(PP(15, 3), L153))                         # Lemma L153 (a)\n"
assert old in s; s = s.replace(old, new)
old = "        if tuple(s) == (8, 6, 4): III = 6 * 224              # the sixteen-element text's Lemma P86\n"
new = old + "        if tuple(s) == (10, 6, 2) and NEW: III = 2 * P106       # Lemma P106\n        if tuple(s) == (8, 8, 2) and NEW: III = 2 * P88         # Lemma P88\n"
assert old in s; s = s.replace(old, new)
old = "def row(split):"
new = "NEW = True      # False: the rows as returned; True: with the third referee's three lemmas (L153, P106, P88)\ndef row(split):"
assert old in s; s = s.replace(old, new)
old = "ROW = {s: sum(row(s)) + NSTAR for s in SPLITS}\n"
new = "NEW = False\nROWOLD = {s: sum(row(s)) + NSTAR for s in SPLITS}; IIIOLD = {s: row(s)[2] for s in SPLITS}\nNEW = True\n" + old
assert old in s; s = s.replace(old, new)
old = "        if s == (6, 6, 6): print('| (6,6,6) | 7184 | 96 ‡ | 1248 | 544 ‡ | **8984** ‡ | **57604** |'); continue\n"
new = old + "        if IIIOLD[s] != iii: print('|', str(s).replace(' ', '').replace(',)', ')'), '|', e, '|', ii, '|', '%d; %d †' % (IIIOLD[s], iii), '|', NSTAR, '|', '%d; %d †' % (ROWOLD[s], t), '|', '%d; %d †' % (ROWOLD[s] + 48620, t + 48620), '|'); continue\n"
assert old in s; s = s.replace(old, new)
old = "    order = sorted(ROW.items(), key=lambda kv: -kv[1])"
new = """    print('after the reports: exact numbers of signings outside sum 0 at one level of 5 between 130 and 260:', sorted(v for v in EXACT5 if 130 <= v <= 260))
    print('after the reports: the four further structures of Lemma N18 (d) with a first-tool number in (140, 168]:', sorted(((k, v) for k, v in MID2.items() if k not in MID), key=lambda kv: -kv[1]))
    print('after the reports: Lemma L153:', L153, 'and', L153B, ' Lemma P106 by case:', P106CASES, ' Lemma P88 by case:', P88CASES)
    print('rows as returned that the three lemmas change:', {s: (ROWOLD[s], ROW[s]) for s in SPLITS if ROWOLD[s] != ROW[s]})
""" + old
assert old in s; s = s.replace(old, new)
open('tables18.py', 'w').write(s)
