"""writes part 3 (the tests) from the outputs"""
import json, glob, os
from tables15 import ROW
def load(f): return json.loads(open(f).read().strip().splitlines()[-1])
KIND = {'eq': 'built for Theorem 2: (13,1,1) at 3; at 5, 7, 11, 13 the structures (ii) to (v) in most cases (each drawn afresh from the list of layouts of the run `main` in about one case in fourteen); the single elements of 3, 5, 7 kept apart in three quarters of the cases (one single element moved onto another prime\'s in some of these), at random otherwise',
        'main': '3-split (13,1,1) built in; at 5, 7, 11, 13 a layout from a list (the one of (ii) to (v) in roughly four to six cases of ten, by prime; others: (9,3,1,1,1), (7,5,1,1,1), (5,4,2,2,2), (3,4,4,2,2), (7,2,2,2,2), (3,3,3,3,3), several full groups, structures with outside elements; (7,3,1^5), (5,5,1^5), (6,4,1^5), (3,2^6), two full groups of 7; (3,3,1^9), (1^11), …) or, in about one case in eight, a random tree; the single elements apart in half of the cases',
        'y': 'built for Y: (13,1,1) with u_1, u_2 in one class at the other primes; layouts of 5 with even sizes or two full groups for the fourteen elements; the two kinds of 20 at 7 (heavy at 7; or (6,4,1^5) at 7 with the class of four as the single elements of a heavy structure of 5); the two kinds for Y_11 ((5,1^10) with (10,2,1,1,1) at 5; (4,2,1^9) with heavy at 5)',
        'h7': 'built for the 254: heavy at 7, and modulo 5 the ten elements T_7 + b_0 laid as (2,2,2,2,2) (B then has (7,2,2,2,2)) or as two full groups (B then has groups (6,1,1,1,1) and (1,1,1,1,1)), the other single elements of 7 congruent to b_0; one residue modulo the power of 5 changed at random in three of ten cases; the 3-split (13,1,1) in six of ten cases, a random tree otherwise',
        'other': 'another 3-split built in (drawn from the 25 rows with at least two classes other than (13,1,1); trees inside the classes where the power of 3 allows), the other primes by layout or random tree',
        'tree': 'tree-shaped random (T13\'s generator: for each prime power a random tree of classes, often one heavy class and single elements)',
        'unif': 'uniformly random residues',
        'sq': 'the family of the run `main` on moduli divisible by 121 or by 169 (second levels of 11 and of 13; `test15sq.py`)',
        'c14': 'fourteen elements: layouts of 5 ((4,4,2,2,2), (6,2,2,2,2), two full groups, …), of 7 ((8,1^6), (5,4,1^5), (6,3,1^5), (4,3,3,1^4), (2^7), two full groups, …), of 11 ((4,1^10), …), the single elements of the larger prime mostly congruent modulo 5; in about one case in seven (5,4,1^5) at 7 with (10,1,1,1,1) at 5 laid for the 20',
        'c14tree': 'fourteen elements, tree-shaped random or uniformly random',
        'nine': 'nine elements: a layout of 5 or a random tree or uniformly random residues'}
out = []
def P(s=''): out.append(s)
runs = {os.path.basename(f): load(f) for f in sorted(glob.glob('run-*.out')) if os.path.getsize(f) > 0}
def mods(r): 
    ks = sorted(int(k) for k in r['by_modulus']); return '%d moduli from %d to %d' % (len(ks), ks[0], ks[-1])
P('## 3. The tests'); P()
P('All counts are exact and are numbers of signings (the programs go through the signings with first sign + and double). "Bad at d" is decided from the definition for every divisor d of the modulus by `lib15.py`, which is T13\'s `lib13.py`, copied unchanged (the signed sum reduced in the tensor product of the rings Z[X]/(Φ_(p^a)), p^a ∥ d, integer vectors; T13 compared it with `eng.values` on thirteen and twelve elements). The levels and structures are read from the residues (`lib15.split3`, `lib15.live`). The test program is `test15.py`, the tables are `tables15.py` (output `tables15.out`).'); P()
P('**The brief\'s multiset, recounted from the definition** (`quick15.py`; a running time in seconds, each divisor with a signing bad at it and the number of signings bad at it, the total):'); P(); P('```'); P(open('quick15.out').read().rstrip()); P('```'); P()
if os.path.exists('cross15.out') and os.path.getsize('cross15.out'):
    P('**My count against the brief\'s `count14.count`** (`cross15.py`; another reduction, modulo Φ_d by `eng.redmat`; moduli up to 3465 only, because that program builds a matrix of the size of the modulus times φ):'); P(); P('```'); P(open('cross15.out').read().rstrip()); P('```'); P()
P('**The tables by structure** (`tables15.out`, its first lines; a structure is (sizes; R), for pure powers of 5 (the full groups; R)):'); P(); P('```')
for line in open('tables15.out'):
    if line.startswith('| 3-split'): break
    P(line.rstrip())
P('```'); P()
P('**Fifteen elements** (`test15.py`, function `analyse15`). Asserted on every multiset: no signing adds up to 0; N = N_5 ∪ N_7 ∪ N_11 ∪ N_13 with the levels live (the step-down); (B5): at most one level i with a signing bad at 5^i, every level against the number of its structure in the table, |N_5| ≤ 924, 924 exactly when heavy at 5, at most 756 otherwise; (B7): |N_7| against the number of the structure of the first live level of 7 (the least over its full groups), at most 254, at most 210 when not heavy at 7, 252 or 254 when heavy at 7, at most 252 when heavy at 5; every event of a later live level of 7 (and of 11, 13) empty; (B11): against the table, at most 20, 20 exactly for ((5,1^10); 0), otherwise at most 18; (B13): against the table, at most 6, 6 exactly for ((3,1^12); 0), otherwise at most 4; |N| ≤ 1204; the number of bad signings at most the number of the row of its 3-split (Lemma S; 4654 for (13,1,1)). On every multiset with 3-split (13,1,1) also: |X| = 3432; (D1) for every divisor; Bad = X ∪ N ∪ Y; Y = Y_5 ∪ Y_7 ∪ Y_11 ∪ Y_13 with the levels live for D = B \\ {u_2} and e | u_1 − u_2; |Y_5| ≤ 32, |Y_7| ≤ 20, |Y_11| ≤ 2, Y_13 = ∅; |N ∪ Y| ≤ 1222; if heavy at 5: Y_5 = ∅, |N_11| + |Y_11| ≤ 20, |N_7| + |Y_7| ≤ 272; if not heavy at 5: the seven numbers add up to at most 1090 and the count is at most 4522; if heavy at 5 and at 7: |Y_7| = 20 exactly when {u_1, u_2}, S_5, S_7 are pairwise disjoint, otherwise at most 18; Theorem 2: 4654 if and only if (i) to (vi), otherwise at most 4652. In the runs marked "(D2)": (D2) as an equivalence for every divisor e > 1 prime to 3 (if e does not divide u_1 − u_2 no signing is bad at 3^(j_0)·e; if it does, every such signing has ε(u_1) = ε(u_2), its η is bad at e for D by a count from the definition on the fourteen elements, and the number of signings bad at 3^(j_0)·e equals the number of signings of D bad at e). **Not asserted:** the "then" descriptions of the sets beyond their sizes; in these runs the bounds for II and III of Lemma S separately (only the total of each row; the three columns were set against their numbers in a run of their own, below); the "if and only if" of (E7) for multisets heavy at 7 and not at 5 (there only |Y_7| ≤ 20, and in three later runs, below, its first sentence); (E11)\'s "if Y_11 ≠ ∅ then N_11 = ∅" beyond the sum (asserted in the three later runs).'); P()
keys15 = [k for k in runs if runs[k]['mode'] in ('eq', 'main', 'y', 'h7', 'other', 'tree', 'unif', 'sq')]
P('| run | kind of multisets | multisets | with 3-split (13,1,1) | heavy at 5 / at 7 | \\|N_7\\| = 254 | Y ≠ ∅ | largest \\|Y_5\\|, \\|Y_7\\|, \\|Y_11\\| | \\|Y_7\\| = 20: heavy at 7 / not | with (i) to (vi) | with exactly 4654 | largest count | largest for another split | largest under (13,1,1) without (i) to (vi) | largest under (13,1,1), not heavy at 5 | (D2): pairs (multiset, e) checked / nonempty | failures |')
P('|' + '---|' * 17)
tot = {}
def add(k, v): tot[k] = tot.get(k, 0) + v
bysplit = {}
for k in keys15:
    r = runs[k]; g = lambda x, d=0: r.get(x, d)
    P('| `%s` | %s; %s | %d | %d | %d / %d | %d | %d | %d, %d, %d | %d / %d | %d | %d | %d | %s | %s | %s | %s | %d |' % (k, KIND[r['mode']], mods(r), r['multisets'], g('split_13_1_1'), g('heavy5'), g('heavy7'), g('N7_254'), g('Y_nonempty'), g('max_Y5'), g('max_Y7'), g('max_Y11'), g('Y7_20_heavy7'), g('Y7_20_not_heavy7'), g('with_i_to_vi'), g('with_4654'), g('max_count'), g('max_count_other_split', 'none met'), g('max_count_13_1_1_without_i_to_vi', 'none met'), g('max_count_13_1_1_not_heavy5', 'none met'), ('%d / %d' % (g('D2_pairs_checked'), g('D2_pairs_nonempty'))) if r.get('d2') else 'not asserted', r['failures']))
    for x in ('multisets', 'split_13_1_1', 'with_i_to_vi', 'with_4654', 'N7_254', 'Y_nonempty', 'Y11_2', 'Y5_32', 'Y5_30', 'Y7_20_heavy7', 'Y7_20_not_heavy7', 'N11_20', 'N13_6', 'heavy5_heavy7', 'heavy5_heavy7_apart', 'second_live_levels_of_7', 'D2_pairs_checked', 'failures'): add(x, g(x))
    for x in ('max_count_other_split', 'max_count_13_1_1_without_i_to_vi', 'max_count_13_1_1_not_heavy5', 'max_count_with_N7_254', 'max_N5_with_N7_254', 'max_N'): tot[x] = max(tot.get(x, 0), g(x))
    for s, (c, mxc) in r['by_split'].items():
        e = bysplit.setdefault(s, [0, 0]); e[0] += c; e[1] = max(e[1], mxc)
P()
P('Together %d multisets of fifteen elements, %d of them with 3-split (13,1,1); %d had (i) to (vi), each of them with exactly 4654 bad signings, and no other multiset had 4654 (%d with exactly 4654 in all); failures: %d. Y was nonempty in %d; |Y_5| was 32 in %d multisets and 30 in %d; |Y_7| was 20 in %d multisets heavy at 7 and in %d not heavy at 7 (by Lemma C14 the fourteen elements then have ((5,4,1^5); 0) or ((8,1^6); 0) at 7; which of the two was not recorded; the family `y` builds the first); |Y_11| was 2 in %d. Heavy at 5 and at 7 under (13,1,1): %d multisets, %d of them with the single elements apart. |N_7| = 254 in %d multisets (none of them heavy at 5, by the assertion); the largest |N_5| met beside it: %d; the largest count of bad signings met with it: %d. |N_11| = 20 in %d multisets, |N_13| = 6 in %d; the largest |N| met: %d. Second live levels of 7 met (event asserted empty): %d. Largest count for a 3-split other than (13,1,1): %d (Lemma S allows 4384); under (13,1,1) without (i) to (vi): %d; under (13,1,1) and not heavy at 5: %d (allowed 4522).' % (tot['multisets'], tot['split_13_1_1'], tot['with_i_to_vi'], tot['with_4654'], tot['failures'], tot['Y_nonempty'], tot['Y5_32'], tot['Y5_30'], tot['Y7_20_heavy7'], tot['Y7_20_not_heavy7'], tot['Y11_2'], tot['heavy5_heavy7'], tot['heavy5_heavy7_apart'], tot['N7_254'], tot['max_N5_with_N7_254'], tot['max_count_with_N7_254'], tot['N11_20'], tot['N13_6'], tot['max_N'], tot['second_live_levels_of_7'], tot['max_count_other_split'], tot['max_count_13_1_1_without_i_to_vi'], tot['max_count_13_1_1_not_heavy5'])); P()
assert tot['with_i_to_vi'] == tot['with_4654'] and tot['failures'] == 0
for k in keys15:
    r = runs[k]
    if r['mode'] == 'sq': P('In the run `%s` (moduli with 121 or 169) the values of |N_11| met, with the number of multisets: %s; of |N_13|: %s.' % (k, ', '.join('%s in %d' % kv for kv in r['N11_values'].items()), ', '.join('%s in %d' % kv for kv in r['N13_values'].items()))); P()
P('By 3-split, over these runs (%d of the 27 splits were met):' % len(bysplit)); P()
P('| 3-split | multisets | largest count of bad signings met | the row allows |'); P('|---|---|---|---|')
def tup(s): return tuple(int(x) for x in s.strip('()').split(',') if x)
for s in sorted(bysplit, key=lambda s: -bysplit[s][1]):
    P('| %s | %d | %d | %d |' % (s.replace(',)', ')'), bysplit[s][0], bysplit[s][1], ROW[tup(s)]))
    assert bysplit[s][1] <= ROW[tup(s)]
missing = [str(s).replace(' ', '').replace(',)', ')') for s in ROW if str(s).replace(' ', '') not in bysplit]
P(); P('Splits not met in any run: %s.' % (', '.join(missing) if missing else 'none')); P()
P('**Three more runs with two stricter assertions and one more family** (`test15b.py`, made from `test15.py` by `mk_test15b.py`; every assertion of `analyse15` stays; added: under (13,1,1) and heavy at 5, Y_11 ≠ ∅ only with N_11 = ∅ (the sharper half of (E11)); under (13,1,1) and heavy at 7, Y_7 = ∅ if u_1 or u_2 is a single element of 7 (the first sentence of (E7)). The family `nbr`: a multiset of the family `eq` with one, two or three residues changed at random, each modulo one prime power of the modulus.)'); P()
P('| run | family; moduli | multisets | with 3-split (13,1,1) | heavy at 5 with Y_11 ≠ ∅ | heavy at 7 with u_1 or u_2 a single element of 7 | with (i) to (vi) | with exactly 4654 | largest count | largest under (13,1,1) without (i) to (vi) | largest for another split | failures |'); P('|' + '---|' * 12)
for f in sorted(glob.glob('runb-*.out')):
    r = load(f); g = lambda x, d=0: r.get(x, d)
    assert g('with_i_to_vi') == g('with_4654') and r['failures'] == 0
    P('| `%s` | `%s`; %s | %d | %d | %d | %d | %d | %d | %d | %s | %s | %d |' % (os.path.basename(f), r['mode'], mods(r), r['multisets'], g('split_13_1_1'), g('heavy5_with_Y11'), g('heavy7_u_in_S7'), g('with_i_to_vi'), g('with_4654'), g('max_count'), g('max_count_13_1_1_without_i_to_vi', 'none met'), g('max_count_other_split', 'none met'), r['failures']))
P()
rr = load('run-rows-52.out')
P('**Lemma S, the three columns separately** (`test15rows.py`, output `run-rows-52.out`; multisets of the families `other`, `tree` and `h7` with a 3-split other than (13,1,1): %s; "N" = bad at some e prime to 3, "II" = bad at some 3^(j_0)·e, "III" = bad at some 3^j·e with j > j_0, e prime to 3; asserted: each of the three at most its column, Bad = N ∪ II ∪ III, and a signing bad at 3^j·e with 0 < j < j_0 is bad at e). Multisets: %d; failures: %d. Largest numbers met, with the column of Lemma S in brackets:' % (', '.join('%s %d' % kv for kv in sorted(rr['by_family'].items())), rr['multisets'], rr['failures'])); P()
P('| 3-split | multisets | largest \\|N\\| met (allowed) | largest \\|II\\| met (allowed) | largest \\|III\\| met (allowed) |'); P('|---|---|---|---|---|')
for k, e in sorted(rr['rows'].items(), key=lambda kv: -(kv[1][2] + kv[1][3])):
    assert e[1] <= e[4] and e[2] <= e[5] and e[3] <= e[6]
    P('| %s | %d | %d (%d) | %d (%d) | %d (%d) |' % (k, e[0], e[1], e[4], e[2], e[5], e[3], e[6]))
P()
P('**Fourteen elements, Lemma C14 directly** (`test15.py`, function `analyse14`; "bad at e" from the definition for every divisor e of the modulus prime to 3). Asserted: N = F_0 ∪ N_5 ∪ N_7 ∪ N_11 ∪ N_13 with the levels live; at most one level i with a signing outside F_0 bad at 5^i, each level against the table; |N_5 \\ F_0| ≤ 32; |N_7 \\ F_0| ≤ 20 and at most the number of the structure of the first live level of 7; |N_11 \\ F_0| ≤ 2 and at most the number of its structure; N_13 \\ F_0 = ∅; the events of later live levels of 7 empty outside F_0.'); P()
P('| run | kind of multisets | multisets | \\|N_5 \\ F_0\\| = 32 / = 30 | \\|N_7 \\ F_0\\| = 20: with ((8,1^6); 0) / with ((5,4,1^5); 0) / other | \\|N_11\\| = 2 | largest \\|N′\\| met | failures |'); P('|' + '---|' * 8)
for k in runs:
    r = runs[k]; g = lambda x, d=0: r.get(x, d)
    if r['mode'] in ('c14', 'c14tree'): P('| `%s` | %s; %s | %d | %d / %d | %d / %d / %d | %d | %d | %d |' % (k, KIND[r['mode']], mods(r), r['multisets'], g('N5p_32'), g('N5p_30'), g('N7p_20_with_8_1'), g('N7p_20_with_5_4'), g('N7p_20_with_other'), g('N11p_2'), g('max_Nprime'), r['failures']))
P()
P('**Nine elements, Lemma A9 directly** (`test15.py`, function `analyse_small`). Asserted: at most one level k with a signing bad at 5^k, each level against the table; |P5| ≤ 20, 20 exactly for ((5,1,1,1,1); 0), otherwise at most 18.'); P()
P('| run | kind of multisets | multisets | with a signing bad at a power of 5 | with 20 | largest met | failures |'); P('|' + '---|' * 7)
for k in runs:
    r = runs[k]; g = lambda x, d=0: r.get(x, d)
    if r['mode'] == 'nine': P('| `%s` | %s; %s | %d | %d | %d | %d | %d |' % (k, KIND[r['mode']], mods(r), r['multisets'], g('nine_nonempty'), g('nine_20'), g('max_nine'), r['failures']))
P()
P('Before these runs: short trial runs of each family (six to twelve seconds each, one at a time); the first three stopped on two slips of the test program (a table key for a full group with sizes of both parities; an empty list in a generator), repaired; after that no run, trial or final, failed.'); P()
open('part3.md', 'w').write('\n'.join(out) + '\n')
print('part 3 written:', len(out), 'lines;', len(runs), 'outputs read')
