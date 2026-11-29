"""writes the end of part 3 (runs and counts added after the three referees' reports) from the outputs"""
import json, glob, os
def load(f): return json.loads(open(f).read().strip().splitlines()[-1])
KIND = {'eq': 'the family `eq`, as above', 'main': 'the family `main`, as above', 'y': 'the family `y`, as above', 'h7': 'the family `h7` (built for the 254), as above',
        'other': 'the family `other`, as above', 'tree': 'tree-shaped random, as above', 'nbr': 'the family `nbr` (neighbours of the multisets of Theorem 2), as above',
        'h57': 'new: heavy at 5 and at 7 together; the single elements of 5 inside T_7 in half of the cases, at random otherwise (then they can meet S_7); one residue modulo the power of 5 or of 7 changed at random in three of ten cases; the 3-split (13,1,1) in six of ten cases where 3 divides the modulus; 11 and 13 by layout or tree',
        'eq2': 'new: (i), (ii), (iii) built in, the single elements apart in three quarters of the cases; at 11 a layout from (5,1^10), (3,3,1^9), (3,1^10) with two outside elements, (1^11) with four, (4,2,1^9) (in two cases of eleven with its class of four equal to S_5 and its class of two equal to {u_1, u_2}, which makes Y_11 nonempty); at 13 from (3,1^12), (1^13) with two outside elements, (2,2,1^11)',
        'r1131': 'new: 3-split (11,3,1) built in, the other primes with the heavy layouts in nine cases of ten each and the single elements of 5 and 7 apart in four of five; in half of the cases the class of three lies in T_7 outside S_5',
        's2': 'new: the 3-splits (15), (14,1), (12,2,1), (7,7,1) and the six with two classes built in (trees inside the classes where the power of 3 allows), the other primes as in `r1131`'}
out = []
def P(s=''): out.append(s)
def mods(r):
    ks = sorted(int(k) for k in r['by_modulus']); return '%d moduli from %d to %d' % (len(ks), ks[0], ks[-1])
runs = {os.path.basename(f): load(f) for f in sorted(glob.glob('runr-*-[78][0-9].out')) if os.path.getsize(f) > 0}
P('**Added after the three referees\' reports: counts of the named multisets, tables, and %d more runs.**' % (len(runs) + 1)); P()
P('*The multisets that the reports name, and the brief\'s multiset under other 3-splits* (`named15.py`, by `lib15.badvecs`, all signings; "N", "II", "III" are the numbers of signings bad at some e prime to 3, at some 3^(j_0)·e, at some 3^j·e with j > j_0; the three sets can overlap; for the 3-split (13,1,1) "II" contains X):'); P(); P('```'); P(open('named15.out').read().rstrip()); P('```'); P()
P('*Tables* (`tables15r.py`, output `tables15r.out`; its first lines: Proposition 5\'s numbers for fifteen elements beside this text\'s, for the credits of part 5; the complete lists for the levels of 11 and 13; the constants of the added statements):'); P(); P('```')
for line in open('tables15r.out'):
    if line.startswith('| 3-split'): break
    if line.startswith('fourteen, pure') or line.startswith('fourteen, level of 7'): line = line.split(', nonzero:')[0] + '\n'
    P(line.rstrip())
P('```'); P()
P('*Runs with the added statements as assertions* (`test15r.py`, made from `test15b.py` by `mk_test15r.py`; every assertion of `analyse15` named above stays, with the two stricter ones of `test15b.py`). Added, on every multiset of fifteen elements: Proposition B′ (|N| ≤ 1202; 1202 exactly with the four heavy structures; otherwise at most 1200; at most 1036 when not heavy at 5); every signing of N_11 has sum ±11 and of N_13 sum ±13, and, when heavy at 5 (and at 7), every signing of N_5 (of N_7) has sum ±5 (±7); |N_13| is 6, 4 or 0 by the structure as Corollary 5 says; |N_11| = 18 exactly with ((3,3,1^9); 0); Remark 3′ (|N_7| = 254 exactly when the condition on T_7 ∪ {b_0} holds at some level of 5; then |N_5| ≤ 96, and 0 in the second kind, and |N| ≤ 376); Remark S′ (the count at most the new row of its 3-split and at most 4158 for a 3-split other than (13,1,1); for two classes II ⊂ N; for (11,3,1): at most 3992, |II| ≤ 2790 when heavy at 5, at most 3832 when not). Added, on every multiset with 3-split (13,1,1): Proposition 4 ((a): with (ii), (iii), Y_7 = ∅ unless (vi); (c): with (ii), (iii) the count is exactly 4608 + |N_11| + |N_13| + |Y_11| + 20·[(vi)]; (b): more than 4634 only with (ii), (iii), (vi), and at most 4612 when heavy at 5 and not at 7; when heavy at 5 every signing of Y_11 has sum ±3); Corollary 5 (exactly 4652 if and only if its conditions hold); Remark 3′\'s last sentence (at most 3862 with |N_7| = 254; at most 4520 when not heavy at 5). Not asserted: the "then" descriptions of the sets beyond sizes and sums; Remark S″.'); P()
P('| run | family | multisets | with 3-split (13,1,1) | heavy at 5 and at 7 (largest \\|N_7\\| among them) | \\|N\\| = 1202 (= heavy at all four) | \\|N_7\\| = 254: first kind / second kind | two classes: multisets (II nonempty) | (11,3,1): multisets / with 3992 | formula of Proposition 4 (c) checked | with exactly 4652: first kind / second kind | with exactly 4654 | largest count | failures |')
P('|' + '---|' * 14)
tot = {}; cnts = {}; rows = {}
def add(k, v): tot[k] = tot.get(k, 0) + v
for k, r in runs.items():
    g = lambda x, d=0: r.get(x, d)
    assert g('N_1202') == g('heavy_at_all_four') and r['failures'] == 0 and g('with_i_to_vi') == g('with_4654')
    P('| `%s` | %s; %s%s | %d | %d | %d (%d) | %d | %d / %d | %d (%d) | %d / %d | %d | %d / %d | %d | %d | %d |' % (k, KIND[r['mode']], mods(r), '; (D2) asserted' if r.get('d2') else '', r['multisets'], g('split_13_1_1'), g('heavy5_and_heavy7'), g('max_N7_heavy5_heavy7'), g('N_1202'), g('N7_254_kind_first'), g('N7_254_kind_second'), g('two_class'), g('two_class_II_nonempty'), g('split_11_3_1'), g('with_3992'), g('formula_checked'), g('with_4652_first_kind'), g('with_4652_second_kind'), g('with_4654'), g('max_count'), r['failures']))
    for x in ('multisets', 'split_13_1_1', 'heavy5_and_heavy7', 'N_1202', 'N7_254_kind_first', 'N7_254_kind_second', 'N7_254', 'two_class', 'two_class_II_nonempty', 'split_11_3_1', 'with_3992', 'formula_checked', 'with_4652', 'with_4652_first_kind', 'with_4652_second_kind', 'with_4650', 'with_4654', 'big_with_Y11', 'heavy5_with_Y11', 'N5_96_with_N7_254', 'failures'): add(x, g(x))
    for x in ('max_N7_heavy5_heavy7', 'max_N5_with_N7_254', 'max_N_with_N7_254', 'max_count_with_N7_254', 'max_count_heavy5_not_heavy7', 'max_count_heavy_both_not_vi', 'max_count_13_1_1_not_heavy5', 'max_count_other_split', 'max_II_11_3_1_heavy5', 'max_count_11_3_1_not_heavy5', 'max_N'): tot[x] = max(tot.get(x, 0), g(x))
    for c, v in g('counts_i_ii_iii', {}).items(): cnts[c] = cnts.get(c, 0) + v
    for s, e in g('rows_r', {}).items():
        t = rows.setdefault(s, [0, 0, e[2], 0]); t[0] += e[0]; t[1] = max(t[1], e[1]); t[3] += e[3]
P()
assert tot['N7_254'] == tot['N7_254_kind_first'] + tot['N7_254_kind_second'] and tot['with_4652'] == tot['with_4652_first_kind'] + tot['with_4652_second_kind']
P('Together %d multisets of fifteen elements in %d runs, %d of them with 3-split (13,1,1); failures: %d. Heavy at 5 and at 7 together: %d multisets, the largest |N_7| among them %d (the limit named above, that the family for the 254 has no multiset heavy at 5, is met by the family `h57` and by these). |N| = 1202 in %d multisets, each of them with the four heavy structures, and no other multiset above 1200. |N_7| = 254 in %d multisets (%d of the first kind, %d of the second); beside it the largest |N_5| was %d (|N_5| = 96 in %d multisets), the largest |N| %d, the largest count %d. Two classes: %d multisets, II nonempty in %d, never outside N. 3-split (11,3,1): %d multisets, %d of them with exactly 3992; the largest |II| among those heavy at 5: %d; the largest count among those not heavy at 5: %d (allowed 3832). The formula of Proposition 4 (c) was compared on %d multisets with (i), (ii), (iii). Exactly 4652: %d multisets (%d with (v) and ((3,3,1^9); 0), %d with (iv) and ((1^13); 2)); exactly 4650: %d; exactly 4654: %d. Y_11 ≠ ∅ in a multiset heavy at 5: %d (with (ii), (iii), (vi): %d). Largest count: heavy at 5 and not at 7: %d (allowed 4612); (i), (ii), (iii) without (vi): %d (allowed 4634); (13,1,1) and not heavy at 5: %d (allowed 4520); a 3-split other than (13,1,1): %d (allowed 4158).' % (tot['multisets'], len(runs), tot['split_13_1_1'], tot['failures'], tot['heavy5_and_heavy7'], tot['max_N7_heavy5_heavy7'], tot['N_1202'], tot['N7_254'], tot['N7_254_kind_first'], tot['N7_254_kind_second'], tot['max_N5_with_N7_254'], tot['N5_96_with_N7_254'], tot['max_N_with_N7_254'], tot['max_count_with_N7_254'], tot['two_class'], tot['two_class_II_nonempty'], tot['split_11_3_1'], tot['with_3992'], tot['max_II_11_3_1_heavy5'], tot['max_count_11_3_1_not_heavy5'], tot['formula_checked'], tot['with_4652'], tot['with_4652_first_kind'], tot['with_4652_second_kind'], tot['with_4650'], tot['with_4654'], tot['heavy5_with_Y11'], tot['big_with_Y11'], tot['max_count_heavy5_not_heavy7'], tot['max_count_heavy_both_not_vi'], tot['max_count_13_1_1_not_heavy5'], tot['max_count_other_split'])); P()
P('The counts met under (i), (ii), (iii), with the number of multisets (Proposition 4 (c)): ' + '; '.join('%s in %d' % (c, cnts[c]) for c in sorted(cnts, key=int)) + '.'); P()
P('By 3-split, over these runs, against the rows of Remark S′:'); P()
P('| 3-split | multisets | largest count met | the row of Remark S′ | multisets that attain the row |'); P('|---|---|---|---|---|')
for s in sorted(rows, key=lambda s: -rows[s][1]):
    assert rows[s][1] <= rows[s][2]
    P('| %s | %d | %d | %d | %d |' % (s, rows[s][0], rows[s][1], rows[s][2], rows[s][3]))
P()
r13 = load('run13-rows-78.out')
P('*Thirteen elements, Remark S″ (d)* (`test13rows.py`, output `run13-rows-78.out`; a 3-split other than (11,1,1) built in, trees inside the classes, the other primes by layouts for thirteen elements ((9,1,1,1,1), (7,3,1,1,1), (5,2,2,2,2), …; (7,1^6), …; (3,1^10), …; (1^13)) or random trees, and some tree-shaped random multisets; %s; asserted: |N| ≤ 330, II ⊂ N for two classes, |II| and |III| at most their columns, the count at most its row and at most 1146). Multisets: %d; failures: %d; largest count met: %d.' % (mods(r13), r13['multisets'], r13['failures'], r13['largest'])); P()
P('| 3-split | multisets | largest count met | the row allows |'); P('|---|---|---|---|')
for s, e in sorted(r13['rows'].items(), key=lambda kv: -kv[1][2]):
    assert e[1] <= e[2] <= 1146
    P('| %s | %d | %d | %d |' % (s, e[0], e[1], e[2]))
P()
P('Before these runs: one trial of ten seconds for each of the four new families and one of eight seconds for the thirteen elements, one at a time; no failure. (The family `r1131` was changed once after its trial, which had met 3974 and no more: the placement "the class of three in T_7 outside S_5" was added, and then 3992 was met.)'); P()
open('part3r.md', 'w').write('\n'.join(out) + '\n')
print('part3r written:', len(out), 'lines;', len(runs), 'runs')
