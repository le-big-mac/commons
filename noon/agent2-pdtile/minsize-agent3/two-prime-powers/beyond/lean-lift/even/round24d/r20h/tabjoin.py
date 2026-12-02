"""R20h, after the reports: the arithmetic of what was added.  (A) Statement 5 with referee r20ha's X' (Statement 10 (c)):
the four rows (pi1) that change, the lists that change, and which placements then need Z1.  (B) The referees' arithmetic
that the text now cites, each number ASSERTED.  (C) The joining: Z20b's numbers (its Statements 3, 9, 10) in the place
of the map's; the twelve lists with the bounds for |S| as the text had them when the referees read it (referee r20hb's
twelve numbers ASSERTED) and with X' beside them.  (D) The whole row.  Writes tabjoin.out, tab-xprime.md, tab-join.md.
usage: tabjoin.py"""
from lib20h import *
TPP = {(12,4,2,2,2): 8, (14,2,2,2,2): 64}                       # U22's Fact T'': the signings bad at 5^i e'' and not at 5^i
def name(l): return '(' + ','.join(str(x) for x in l) + ')'
def rows(l):
    """the placements of the list l: (tag, words, S as returned, S with X', z of the map (None: 32428 for every C))"""
    r = []
    for sa in sorted(set(l), reverse=True):
        if sa < 4: continue
        a = l.index(sa); la = less(l, a, 2)
        if sa == 4:
            zm = Z2 if l == (8,4,4,4,4) else Z3 if l == (10,4,4,4,2) else None
            r.append(('π1', '(π1) P ∪ P′ a class of four', U22[la], P22[la] + TPP.get(la, 0) + A22, zm, la))
        else: r.append(('π2', '(π2) both pairs inside a class of %d' % sa, Q(l, a) + REST[la], Q(l, a) + REST[la], None, la))
    r.append(('π3', '(π3) P, P′ not congruent modulo 5^i', A22, A22, None, None))
    r.append(('π4', '(π4) both pairs split in the same two classes', NH22, NH22, None, None))
    return r
out = []
# ---- (A) Statement 5 with X'
xp = ['| list of B | \\|S\\| at most: as returned, with X′ | \\|Z(C)\\| may be | total with 32872 | total with 32428 | total with Z3 | closes by | to spare |', '|---|---|---|---|---|---|---|---|']
changed = {}
for l in HEAVY24:
    for tag, words, s0, s1, zm, la in rows(l):
        assert s1 <= s0
        if tag != 'π1' or s1 == s0: continue
        n = N24[l]; t7 = T + 4 * Z7 + s1 + n; t1 = T + 4 * ZALL + s1 + n; t3 = T + 4 * zm + s1 + n if zm else None; zmay = (TARGET - T - n - s1) // 4
        cl = 'Theorem 7' if t7 <= TARGET else 'Z1 with Theorem 7' if t1 <= TARGET else 'Z3'
        best = t3 if t3 is not None else t1
        assert best <= TARGET
        changed[l] = (s0, s1, cl, best)
        xp.append('| %s | %d, %d = %d + %d + 514 | %d | %d | %d | %s | %s | %d |' % (name(l), s0, s1, P22[la], TPP.get(la, 0), zmay, t7, t1, str(t3) if t3 else '-', cl, TARGET - best))
assert sorted(changed) == sorted([(10,4,4,4,2), (10,6,4,2,2), (12,4,4,2,2), (14,4,2,2,2)])
assert [changed[l][1] for l in ((10,4,4,4,2), (10,6,4,2,2), (12,4,4,2,2), (14,4,2,2,2))] == [7234, 6814, 6858, 6584]     # referee r20ha's four numbers
assert changed[(10,4,4,4,2)][3] == 501666 and (TARGET - T - 29800 - 7234) // 4 == 32250 and T + 4 * Z7 + 6584 + 27616 == 501608 <= TARGET
def bylist(l, xprime, zall, z2, z3):
    best = []
    for tag, words, s0, s1, zm, la in rows(l):
        if l == (6,6,4,4,4) and tag == 'π1': continue
        s = s1 if xprime else s0
        z = zall if zm is None else (z2 if zm == Z2 else z3)
        best.append((T + 4 * z + s + N24[l], words, T + 4 * Z7 + s + N24[l]))
    return best
needz1 = {}
for xprime in (False, True):
    needz1[xprime] = sorted(set(name(l) for l in HEAVY24 if l != (6,6,4,4,4) for tot, words, t7 in bylist(l, xprime, ZALL, Z2, Z3) if t7 > TARGET and not (words.startswith('(π1)') and l in ((8,4,4,4,4), (10,4,4,4,2)))))
assert len(needz1[False]) == 7 and len(needz1[True]) == 6 and set(needz1[False]) - set(needz1[True]) == {'(14,4,2,2,2)'}
xl = []
for l in HEAVY24:
    if l == (6,6,4,4,4): continue
    b0 = max(bylist(l, False, ZALL, Z2, Z3)); b1 = max(bylist(l, True, ZALL, Z2, Z3))
    if b0[0] != b1[0]: xl.append('%s: %d (%s) where the table above has %d' % (name(l), b1[0], b1[1], b0[0]))
out += ['(A) the rows of (pi1) that change with X\''] + xp + ['by list, the numbers that change with X\': ' + '; '.join(xl), 'lists that need Z1 as returned: %s; with X\': %s' % (needz1[False], needz1[True])]
open('tab-xprime.md', 'w').write('\n'.join(xp) + '\n\nBy list, the largest totals that change: ' + '; '.join(xl) + '. The lists that need Z1 are then six of twelve: ' + ', '.join(needz1[True]) + ' ((14,4,2,2,2) closes by Theorem 7 alone: its largest total with 32872 is %d).\n' % max(t7 for tot, w, t7 in bylist((14,4,2,2,2), True, ZALL, Z2, Z3)))
assert max(t7 for tot, w, t7 in bylist((14,4,2,2,2), True, ZALL, Z2, Z3)) <= TARGET
# ---- (B) the referees' arithmetic
# r20ha, change 3: with neither U22's Statement 7 nor R14a's Fact E16: 7704 = 7144 + 560, rho = 1698, and the two placements still close
assert 6006 + 544 + 80 + 514 == 7144 and 7144 + 560 == 7704 and 7704 - 6006 == 1698
assert T + 4 * Z1 + 7704 + 27616 == 500952 <= TARGET and T + 4 * Z7 + Q((16,2,2,2,2), 0) + 1698 + 26984 == 498928 <= TARGET
# r20hb, change 2: without the second sentence of Theorem 7 (the numbers that Theorem 7 gives in brackets), with the bounds for S as returned
def fails(zrow):
    return sorted((name(l), words[:4]) for l in HEAVY24 for tag, words, s0, s1, zm, la in rows(l)
                  if not (tag == 'π1' and l in ((6,6,4,4,4), (8,4,4,4,4), (10,4,4,4,2))) and T + 4 * Z7 + s0 + N24[l] > TARGET and (TARGET - T - N24[l] - s0) // 4 < zrow)
f626 = fails(32626); f458 = fails(32458)
assert f626 == sorted([('(6,6,6,4,2)', '(π1)'), ('(8,6,4,4,2)', '(π1)'), ('(8,4,4,4,4)', '(π4)'), ('(12,4,4,2,2)', '(π1)'), ('(6,6,4,4,4)', '(π4)')]), f626
assert f458 == [('(6,6,6,4,2)', '(π1)')], f458
nz1 = sum(1 for l in HEAVY24 for tot, words, t7 in bylist(l, False, ZALL, Z2, Z3) if t7 > TARGET and not (words.startswith('(π1)') and l in ((8,4,4,4,4), (10,4,4,4,2))))
assert nz1 == 10                                               # ten placements need the second sentence: the eight given Z1 of the twelve lists and two of (6,6,4,4,4) outside case (alpha)
assert (TARGET - T - 28552 - 6858) // 4 == 32656
# r20hb, change 3: with 32428 for every C, (pi4) closes only if |S| is at most ...
lim = [TARGET - T - 4 * ZALL - N24[l] for l in ((6,6,4,4,4), (8,4,4,4,4), (10,4,4,4,2), (6,6,6,4,2), (8,6,4,4,2), (12,4,4,2,2))]
assert lim == [5394, 5538, 6522, 7266, 7386, 7770] and 7450 + 560 == 8010 > max(lim)
# r20hb, change 6 (i): the six cells of the map's fifth column
right = [min((TARGET - T - N24[l] - s0) // 4 for tag, words, s0, s1, zm, la in rows(l) if tag == 'π2') for l in ((12,4,4,2,2), (10,6,4,2,2), (14,4,2,2,2), (12,6,2,2,2), (16,2,2,2,2), (10,8,2,2,2))]
assert right == [33386, 33414, 33634, 33716, 33772, 33891]
mapcol = [min((TARGET - T - N24[l] - (Q(l, l.index(sa)) + A22)) // 4 for sa in set(l) if sa >= 6) for l in ((12,4,4,2,2), (10,6,4,2,2), (14,4,2,2,2), (12,6,2,2,2), (16,2,2,2,2), (10,8,2,2,2))]
assert mapcol == [33458, 33486, 33732, 33814, 33924, 33971]     # what the map prints (Q + 514)
assert Q((12,4,4,2,2), 0) + A22 == 3650 and Q((12,6,2,2,2), 0) + A22 == 3454
out += ['(B) the referees\' arithmetic: all asserted (7704, 1698, 500952, 498928; the placements that fail with 32626: %s; with 32458: %s; 5394, 5538, 6522, 7266, 7386, 7770 against 8010; the six cells %s against the map\'s %s)' % (f626, f458, right, mapcol)]
# ---- (C) the joining: Z20b's Statement 3 (32328 for (16,2,2); with Theorem 7's second sentence 32346 for every C), Statement 9 (31778), Statement 10 (31792; 31778)
Z1J = 32328; ZJ = max(Z1J, Z7B); Z2J = 31778; Z3J = 31792; Z3JS = 31778
assert ZJ == 32346 and Z1J <= Z1 and Z2J <= Z2 and Z3J <= Z3
REF = {(6,6,6,4,2): 501624, (8,4,4,4,4): 501498, (8,6,4,4,2): 501474, (12,4,4,2,2): 501098, (10,6,4,2,2): 500654, (10,4,4,4,2): 500410, (14,4,2,2,2): 500048,
       (8,8,4,2,2): 499234, (8,6,6,2,2): 497734, (12,6,2,2,2): 497574, (16,2,2,2,2): 497462, (10,8,2,2,2): 497174}      # referee r20hb's part 6 (b)
tj = ['| list of B | with the bounds for \\|S\\| as returned (referee r20hb\'s number) | in the placement | below 501954 | with X′ and the 31778 of Z20b\'s Statement 10 | in the placement | below 501954 |', '|---|---|---|---|---|---|---|']
J0 = {}; J1 = {}
for l in HEAVY24:
    if l == (6,6,4,4,4): continue
    b0 = max(bylist(l, False, ZJ, Z2J, Z3J)); b1 = max(bylist(l, True, ZJ, Z2J, Z3JS))
    assert b0[0] == REF[l], (l, b0[0], REF[l]); assert b1[0] <= b0[0] <= TARGET
    J0[l] = b0[0]; J1[l] = b1[0]
    tj.append('| %s | %d | %s | %d | %d | %s | %d |' % (name(l), b0[0], b0[1], TARGET - b0[0], b1[0], b1[1], TARGET - b1[0]))
assert len(J0) == 12 and max(J0.values()) == 501624 == max(J1.values()) and J0[(6,6,6,4,2)] == J1[(6,6,6,4,2)] == 501624
assert T + 7682 + 30784 + 4 * Z2J == 501498 and T + 7522 + 29800 + 4 * Z3J == 500410 and T + 7522 + 29800 + 4 * Z3JS == 500354 and T + 7234 + 29800 + 4 * Z3JS == 500066
assert T + 4 * 32362 + 7264 + 29056 == 501688                    # with R20a's first 32362 in the place of Z20b's 32328 the largest would be this
assert TARGET - 501624 == 330 and T + 4 * 32626 + 7264 + 29056 == 502744
assert [TARGET - J0[l] for l in ((10,4,4,4,2), (12,4,4,2,2), (10,6,4,2,2), (14,4,2,2,2))] == [1544, 856, 1300, 1906]       # referee r20hb's second report, change 3
side = max(bylist((6,6,4,4,4), True, ZJ, Z2J, Z3JS))
open('tab-join.md', 'w').write('\n'.join(tj) + '\n')
out += ['(C) the joining: every C at most %d; the twelve lists' % ZJ] + tj + ['the largest: %d, %d below %d; (6,6,4,4,4) outside case (alpha) by these bounds: %d (%s)' % (max(J1.values()), TARGET - max(J1.values()), TARGET, side[0], side[1]),
        'lists whose number changes with X\' and 31778: %s' % sorted((name(l), J0[l], J1[l]) for l in J0 if J0[l] != J1[l])]
# ---- (D) the whole row: not heavy 493054; the twelve lists at most 501624; (6,6,4,4,4) by R20a's Theorem R24: (i) 501954, (ii) 501922, (iii) 500598 and 500526, (iv) 498850, (v) 500070
R24 = {'(i)': T + 4 * 31848 + 7714 + 30928, '(ii)': 501922, '(iii)': T + 4 * Z7B + 4366 + 30928, '(iii) with the 3-split (16,2,2)': T + 4 * 32328 + 4366 + 30928, '(iv)': T + 4 * Z7 + 514 + 30928, '(v)': T + 4 * Z7 + 1734 + 30928}
assert R24['(i)'] == 501954 == TARGET and R24['(iii)'] == 500598 and R24['(iii) with the 3-split (16,2,2)'] == 500526 and R24['(iv)'] == 498850 and R24['(v)'] == 500070
assert NOTHEAVY == 493054 < 501624 < max(R24.values()) == 501954 and TARGET + 2704156 == 3206110
out += ['(D) the whole row: not heavy %d; the twelve other heavy lists %d; (6,6,4,4,4) %d (R20a, Theorem R24: %s)' % (NOTHEAVY, max(J1.values()), max(R24.values()), R24), 'all assertions hold']
open('tabjoin.out', 'w').write('\n'.join(out) + '\n')
print(out[-1])
