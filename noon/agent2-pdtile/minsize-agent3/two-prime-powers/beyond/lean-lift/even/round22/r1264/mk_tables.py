"""R1264: the tables of part 3, made from the outputs of the tests (no number typed by hand)."""
import re, glob, sys
LEMMA = {'C1': 2920, 'C2a Y=(2, 2, 2)': 3096, 'C2a Y=(3, 3)': 2 * 932 + 2 * 154, 'C2a Y=(4, 1, 1)': 2 * 932,
         'C2b (6,4,2) O(X6) empty': 2880, 'C2b (6,4,2) v_6 < j_Y': 3072, 'C2b (6,4,2) v_6 >= j_Y': 3072,
         'C2b (7,5) v_5 != v_Y': 2992, 'C2b (7,5) v_5 = v_Y': 2352, 'C2b (8,2,2) O(X8) empty': 2840,
         'C2b (8,2,2) levels of O(X8) >= j_Y, v_Y < j_8': 3096, 'C2b (8,2,2) levels of O(X8) >= j_Y, v_Y >= j_8': 2920,
         'C2b (8,2,2) some level of O(X8) below j_Y': 3112}
PLAIN = {'(10, 2)': 2848, '(9, 3)': 2904, '(8, 4)': 1896, '(6, 6)': 2648, '(10, 1, 1)': 1840, '(8, 3, 1)': 1560, '(7, 4, 1)': 1400, '(7, 3, 2)': 2184,
         '(6, 5, 1)': 1600, '(6, 3, 3)': 2696, '(5, 5, 2)': 2176, '(5, 4, 3)': 2992, '(4, 4, 4)': 3032, '(11, 1)': 0, '(9, 2, 1)': 0}
for k, v in PLAIN.items(): LEMMA['C2b X=' + k] = v
runs = sorted(glob.glob('t_pairs22-*.out'))
tot = {}; best = {}; per_run = []
for f in runs:
    lines = open(f).read().split('\n')
    m = re.match(r'pairs \(X, Y\) checked \(all assertions held\): (\d+) in (\d+) s', lines[0]); assert m, f
    per_run.append((f, int(m.group(1)), int(m.group(2))))
    for l in lines[1:]:
        m = re.match(r'  case (.*?)\s+checked\s+(\d+)\s+largest number of pairs met\s+(\d+) \(P\+\s+(\d+)\)\s+\(its bound there\s+(\d+)\)', l)
        if not m: continue
        c = m.group(1).strip(); tot[c] = tot.get(c, 0) + int(m.group(2)); best[c] = max(best.get(c, 0), int(m.group(3)))
print('| run (output file) | pairs (X, Y) checked | seconds |\n|---|---|---|')
for f, n, s in per_run: print('| `%s` | %d | %d |' % (f, n, s))
print('| all runs | %d | %d |' % (sum(n for f, n, s in per_run), sum(s for f, n, s in per_run)))
assert sum(tot.values()) == sum(n for f, n, s in per_run)
print()
print('| case of Lemma A22 | pairs (X, Y) checked | largest number of pairs (η, κ) met | the lemma\'s number | met? |\n|---|---|---|---|---|')
for c in sorted(tot, key=lambda c: -LEMMA[c]):
    assert best[c] <= LEMMA[c], c
    print('| %s | %d | %d | %d | %s |' % (c, tot[c], best[c], LEMMA[c], 'MET' if best[c] == LEMMA[c] else 'from below'))
missing = [c for c in LEMMA if c not in tot]
print('\nCases of the lemma never met by a pair (X, Y) in these runs: %s.' % (', '.join(missing) if missing else 'none'))
print('@@SPLIT@@')
rr = sorted(glob.glob('test_row22-3*.out'))
print('| run (output file) | multisets of twenty-two checked | seconds |\n|---|---|---|')
T = 0; big = {}
for f in rr:
    lines = open(f).read().split('\n')
    m = re.match(r'multisets of the row checked \(all assertions held\): (\d+) in (\d+) s', lines[0]); assert m, f
    print('| `%s` | %s | %s |' % (f, m.group(1), m.group(2))); T += int(m.group(1))
    for l in lines[1:]:
        m = re.match(r"  largest (.*?)\s+(-?\d+)  on Z_", l)
        if m: big[m.group(1)] = max(big.get(m.group(1), -10 ** 9), int(m.group(2)))
print('| all runs | %d | |' % T)
NAMES = {'out': 'bad signings outside F_0', 'III0': '|III°|', 'Sp': '|S′|', 'Np': '|N′(B)|', 'Sp+Np': '|S′ ∪ N′(B)|', 'Wplus': 'W⁺(A)', "N'(A)": '|N′(A)|', "N'(A')": '|N′(A′)|',
         'Sp minus bound': '|S′| − W⁺(A) − |N′(A′)|'}
print('\nLargest values met in these runs: ' + '; '.join('%s: %d' % (NAMES[k], v) for k, v in big.items()) + '.')
