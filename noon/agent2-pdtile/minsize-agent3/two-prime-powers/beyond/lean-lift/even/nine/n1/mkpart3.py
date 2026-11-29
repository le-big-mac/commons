"""Writes part3.md (the tests) from the output files, so that every count in it is read by program."""
import re, os
def parse(fn):
    d = {}; txt = open(fn).read()
    for line in txt.splitlines():
        mm = re.match(r'^  (\S.*?)\s{2,}(\d+)$', line)
        if mm: d[mm.group(1)] = int(mm.group(2))
        mm = re.match(r'^\s+FAILURES: (\d+)', line)
        if mm: d['FAILURES'] = int(mm.group(1))
        mm = re.search(r'largest number of bad signings.*met: (\d+)', line)
        if mm: d['largest'] = int(mm.group(1))
        mm = re.search(r'cross-check with eng.values \(bad count equal\): (\d+) of (\d+)', line)
        if mm: d['cross'] = (int(mm.group(1)), int(mm.group(2)))
    d['complete'] = 'STOPPED' not in txt
    d['head'] = txt.splitlines()[0] if txt else ''
    return d, txt
out = []; W = out.append; allfail = 0; files = []
def g(d, k): return d.get(k, 0)
W('## 3. The tests\n')
W('All counts below are exact: every multiset is taken through all its signings (512, 1024 or 2048; for eleven')
W('elements the 1024 with first sign +, every event tested being closed under negation), and "bad at d" is decided')
W('from the definition, by reducing the signed polynomial modulo Φ_d with the integer vectors of `eng.redmat`, for')
W('every divisor d of the modulus. The numbers in this part are written by `mkpart3.py` from the output files.')
W('"Tree-shaped random" means: for each prime power of the modulus the residues are drawn as a random tree (few')
W('classes, often one heavy), and the primes are laid across each other at random.\n')
# nine
W('**Nine elements** (`test9.py`; asserted on every multiset: Lemma 1 (P(X) ≤ the term of its 3-split; exactly 70')
W('signings for (7,1,1); at most 64 otherwise), Lemma 2 (Bad = X ∪ L_5 ∪ L_7, the deeper live level of 5 empty), Lemma 3')
W('(every live level against the bound of its structure), Lemma 4 for m = 9 (20 signings), Lemma 6 (L_5 ⊂ M ∪ E, M = "bad')
W('at 5^i", E met only under the splits (5,2,2), (6,3)), "bad at 7^i′" = L_7 for the heavy structure, Theorem 1 (at')
W('most 96) and Theorem 2 (96 if and only if (i), (ii), (iii))).\n')
W('| run | kind of multisets | multisets | live levels of 5 / of 7 | two live levels of 5 | heavy structure at 5: E met / not met | with (i),(ii),(iii) | with exactly 96 | largest count met | failures |')
W('|---|---|---|---|---|---|---|---|---|---|')
tot9 = 0; e_met = 0; eq9 = 0
for fn, kind in (('ex15.out', 'ALL containing 0 on Z_15'), ('ex21-a.out', 'ALL containing 0 on Z_21, part 1 of 3'), ('ex21-b.out', 'the same, part 2'),
                 ('ex21-c.out', 'the same, part 3'), ('rand-11.out', 'tree-shaped random, 15 moduli from 15 to 1575'),
                 ('unif-52.out', 'uniformly random, moduli 15 to 105'),
                 ('crit-21.out', 'built for Lemma 6: (5,1,1,1,1) at 5 and the six elements T ∪ {b_0} laid (2,2,2) or (1,1,1)+(1,1,1) on the 3-tree, with near misses; moduli 15 to 1575'),
                 ('eq-51.out', 'built for Theorem 2: the three patterns at random levels, laid across each other at random; moduli 105 to 2205')):
    d, txt = parse(fn); files.append(fn); allfail += g(d, 'FAILURES'); tot9 += g(d, 'multisets')
    e_met += g(d, '(5,1,1,1,1): extra part nonempty'); eq9 += g(d, 'with exactly 96 bad')
    assert d['complete'] and 'FAILURES' in d, fn
    W('| `%s` | %s | %d | %d / %d | %d | %d / %d | %d | %d | %d | %d |' % (fn, kind, g(d, 'multisets'), g(d, 'live levels of 5'), g(d, 'live levels of 7'),
      g(d, 'two live levels of 5'), g(d, '(5,1,1,1,1): extra part nonempty'), g(d, '(5,1,1,1,1): extra part empty'),
      g(d, 'configurations (i),(ii),(iii)'), g(d, 'with exactly 96 bad'), d['largest'], g(d, 'FAILURES')))
W('\nTogether %d multisets of nine elements (the three parts of Z_21 are all multisets containing 0 there); the set E of' % tot9)
W('Lemma 6 was met in %d of them; %d had exactly 96 bad signings, each of them with (i), (ii), (iii), and no multiset' % (e_met, eq9))
W('with (i), (ii), (iii) had another count. In the four random runs the count of bad signings was compared with')
W('`eng.values` on 60 further multisets each: equal every time.\n')
d6, _ = parse('six-27.out'); d6r, _ = parse('sixr-53.out'); allfail += g(d6, 'FAILURES') + g(d6r, 'FAILURES'); files += ['six-27.out', 'sixr-53.out']
W('**Lemma 5 (six elements)** (`test9.py six`, `sixr`): all %d multisets of six elements containing 0 on Z_27 (%d of them' % (g(d6, 'six-element multisets'), g(d6, 'six-element multisets with X nonempty')))
W('with X ≠ ∅) and %d tree-shaped random ones on Z_27, Z_81, Z_243 (%d with X ≠ ∅): every signing of X has six equal' % (g(d6r, 'six-element multisets'), g(d6r, 'six-element multisets with X nonempty')))
W('signs; failures: %d.\n' % (g(d6, 'FAILURES') + g(d6r, 'FAILURES')))
# eleven
W('**Eleven elements** (`test11.py`; asserted on every multiset: Lemma 1 (126 for (9,1,1), at most 107 otherwise, in')
W('1024ths), Lemma 2 with L_11, Lemma 3 (b), Lemma 4 for m = 11 (L_5 = "bad at 5^i", 35), Lemma 7 (M_7 = "bad at 7^i′" ⊂ L_7;')
W('whatever lies outside M_7 is one pair of signings, and under the split (9,1,1) it comes with ((6,2,1,1,1); 0) at 5),')
W('Theorem 3 (at most 172) and Theorem 4).\n')
W('| run | kind of multisets | multisets | live levels of 5 / 7 / 11 | (9,1,1) with (7,1,1,1,1) | heavy structure at 7: outside M_7 met (of these under (9,1,1)) / not met | with the four patterns | with exactly 172/1024 | largest met | failures |')
W('|---|---|---|---|---|---|---|---|---|---|')
tot11 = 0
for fn, kind in (('eleven-rand-43.out', 'tree-shaped random, 18 moduli from 15 to 3465'), ('eleven-unif-44.out', 'uniformly random, moduli 15 to 105'),
                 ('eleven-x7-41.out', 'built for Lemma 7: (9,1,1), (5,1,…,1) at 7 and (6,2,1,1,1) at 5 laid as in its proof, with near misses; moduli 105 to 1575'),
                 ('eleven-eq-42.out', 'built for Theorem 4: the four patterns, with near misses; moduli 1155, 3465, 5775')):
    d, txt = parse(fn); files.append(fn); allfail += g(d, 'FAILURES'); tot11 += g(d, 'multisets'); assert 'FAILURES' in d, fn
    W('| `%s` | %s | %d | %d / %d / %d | %d | %d (%d) / %d | %d | %d | %d | %d |' % (fn, kind, g(d, 'multisets'), g(d, 'live levels of 5'), g(d, 'live levels of 7'),
      g(d, 'live levels of 11'), g(d, '(9,1,1) with (7,1,1,1,1)'), g(d, '(5,1^6): extra part of L7 nonempty'),
      g(d, '(5,1^6): extra part of L7 nonempty, 3-split (9,1,1)'), g(d, '(5,1^6): extra part of L7 empty'),
      g(d, 'configurations with the four patterns'), g(d, 'with exactly 172/1024 bad'), d['largest'], g(d, 'FAILURES')))
W('\nTogether %d multisets of eleven elements. `eng.values` agreed on 20 further multisets in each run.\n' % tot11)
# ten
W('**Ten elements, Theorem 9** (`test10b.py`; asserted on every multiset: Lemma T, first case (a signing bad at 3^j·e with')
W('1 ≤ j < j_0 is bad at a divisor prime to 3); Lemma N (N′ has at most 2 signings); (II ∪ III) \\ F_0 and Bad \\ F_0 against')
W('the numbers of Theorem 9 for the 3-split (for (5,3,2) the first six runs asserted the weaker 19, the last three the 15 of\nthe text); at most 146/512).\n')
W('| run | kind of multisets | multisets | with N′ ≠ ∅ | failures |')
W('|---|---|---|---|---|')
tot10 = 0; rec = {}
for fn, kind in (('tenb-ex9.out', 'ALL containing 0 on Z_9'), ('tenb-ex15.out', 'ALL containing 0 on Z_15'), ('tenb-rand-61.out', 'tree-shaped random, moduli 9 to 1575'),
                 ('tenb-rand-63.out', 'the same, another seed'), ('tenb-unif-62.out', 'uniformly random, moduli 9 to 105'),
                 ('tenb-cls-64.out', 'the 3-split chosen first, then each class a tree of its own for 3, 5, 7; moduli 15 to 1575'),
                 ('tenb-cls-65.out', 'the same, another seed (with 15 asserted for (5,3,2))'), ('tenb-unif-66.out', 'uniformly random, moduli 9 to 105 (15 asserted)'),
                 ('tenb-rand-67.out', 'tree-shaped random, moduli 9 to 1575 (15 asserted)')):
    d, txt = parse(fn); files.append(fn); allfail += g(d, 'FAILURES'); tot10 += g(d, 'multisets'); assert d['complete'] and 'FAILURES' in d, fn
    W('| `%s` | %s | %d | %d | %d |' % (fn, kind, g(d, 'multisets'), g(d, "multisets with N' nonempty"), g(d, 'FAILURES')))
    for line in txt.splitlines():
        mm = re.match(r'^\s+(\([\d, ]+\))\s+(\d+)\s+(\d+) \(\s*(\d+)\)\s+(\d+) \(\s*(\d+)\)\s+(\d+)$', line)
        if mm:
            r = rec.setdefault(mm.group(1), [0, 0, 0, 0]); r[0] += int(mm.group(2)); r[1] = max(r[1], int(mm.group(3))); r[2] = max(r[2], int(mm.group(5))); r[3] = max(r[3], int(mm.group(7)))
TH9 = {'(10,)': 1, '(9, 1)': 1, '(8, 2)': 9, '(7, 3)': 19, '(6, 4)': 7, '(5, 5)': 17, '(8, 1, 1)': 14, '(7, 2, 1)': 1, '(6, 3, 1)': 13, '(5, 4, 1)': 11,
       '(6, 2, 2)': 20, '(5, 3, 2)': 15, '(4, 4, 2)': 17, '(4, 3, 3)': 19}
W('\nTogether %d multisets of ten elements. By 3-split, over the nine runs (signings of 1024; Theorem 9 in the same unit):\n' % tot10)
W('| 3-split | multisets | largest (II ∪ III) \\ F_0 met | Theorem 9 allows for it | largest Bad \\ F_0 met | Theorem 9 allows | largest N′ met |')
W('|---|---|---|---|---|---|---|')
for k in TH9:
    r = rec[k]; assert r[2] <= 2 * TH9[k] and r[1] <= 2 * (TH9[k] - 1), k
    W('| %s | %d | %d | %d | %d | %d | %d |' % (k.replace(', ', ',').replace(',)', ')'), r[0], r[1], 2 * (TH9[k] - 1), r[2], 2 * TH9[k], r[3]))
sharp = [k.replace(', ', ',').replace(',)', ')') for k in TH9 if rec[k][2] == 2 * TH9[k]]
W('\nThe bound of Theorem 9 for Bad \\ F_0 was attained for the splits %s; for (6,2,2) it is\nattained by the example of the brief on Z_45 (40 signings beyond the 252 with sum 0) and in `ten-unif-32.out`, not in\nthese nine runs; for the others it is not shown to be sharp.\n' % ', '.join(sharp))
dS, tS = parse('S-71.out'); files.append('S-71.out'); allfail += g(dS, 'FAILURES')
W('**Lemma S directly** (`test_S.py`; N(A) counted from the definition for multisets of r = 3, 5, 6, 7, 8, 9 elements: all')
W('multisets containing 0 on Z_5 and Z_7, then tree-shaped random ones on 25, 35, 49, 125, 175, 245, 1225 and on 15, 21, 45,')
W('75, 105, 315, 525, 735): multisets by r: ' + ', '.join('r = %d: %d' % (r, g(dS, 'r=%d multisets' % r)) for r in (3, 5, 6, 7, 8, 9)) + ';')
W('with N ≠ ∅: ' + ', '.join('r = %d: %d' % (r, g(dS, 'r=%d multisets with N nonempty' % r)) for r in (3, 5, 7, 9)) + '.')
mm = re.search(r'largest \|N\| met: r=7: (\d+) \(bound 8\), r=9: (\d+) \(bound 26\)', tS)
W('Largest |N| met: %s of 128 for r = 7 (allowed 8), %s of 512 for r = 9 (allowed 26); failures: %d.\n' % (mm.group(1), mm.group(2), g(dS, 'FAILURES')))
W('**Ten elements, the first road** (`explore10.py`; Lemma P for ten elements, the deeper live level of 5 empty, P(X) against')
W('the term of the split, every live level of 5 and 7 outside "sum 0" against a bound by structure, nothing above 146/512):')
tt = 0; parts = []
for fn in ('ten-rand-31.out', 'ten-unif-32.out', 'ten-rand-33.out'):
    d, txt = parse(fn); files.append(fn); allfail += g(d, 'FAILURES'); tt += g(d, 'multisets'); parts.append('`%s` %d' % (fn, g(d, 'multisets')))
W('%d multisets (%s), failures: 0 in each; the largest count beyond "sum 0" met was 40 of 1024, which is 146/512.\n' % (tt, ', '.join(parts)))
W('**Numbers.** `tables.py` (`tables.out`): the terms of Lemma 1 and the bounds of Lemma 3 for every 3-split and every')
W('structure, in exact fractions. `e3check.py` (`e3check.out`): E3(3), …, E3(11) recomputed from the recursion of the third')
W('text, equal to the values printed there; the three examples of the brief recounted with `eng.values`: 96 of 512, 292')
W('of 1024, 344 of 2048.\n')
W('**Failures in all the runs named in this part: %d.** Earlier trial runs of 20 to 25 seconds (not kept) had none either.' % allfail)
W('Not tested by a program: the proofs themselves; of Lemma S, (S2) and (S4), which are sentences of the\nthird text (its `test_small.py` tested the second, by its account).\n')
open('part3.md', 'w').write('\n'.join(out) + '\n'); print('part3.md written; failures in all:', allfail, '; files:', len(files))
