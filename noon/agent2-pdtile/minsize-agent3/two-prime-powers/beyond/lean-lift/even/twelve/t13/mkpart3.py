"""Writes part 3 of the text (the tests) from the output files of the runs; every number comes from a file."""
import json, glob, os
KIND = {'tree': 'tree-shaped random (for each prime power a random tree of classes, often one heavy class and single elements; the primes laid across each other at random)',
        'unif': 'uniformly random residues',
        'b': '3-split (11,1,1) built in, the other primes tree-shaped',
        'eq': 'built for Theorem 2: (11,1,1) at 3, heavy at 5 and at 7 (nine times in ten each), (3,1,…,1) at 11, thirteen classes at 13; the single elements of 3, 5, 7 kept apart in half of the cases (in three of ten of these one single element moved onto another prime\'s), at random otherwise',
        'y4': 'built for the case of four signings in Y_7 of (E7): 3-split (11,1,1), heavy at 7 with u_1, u_2 in T_7, and the seven elements A′ laid at level 2 of 5 as a full group (1,1,1,1,1) with the two others congruent in another group; one element moved at random in a quarter of the cases',
        'nos': 'built for Lemma F: a full group of 5 without a single element at the first live level of 5 ((5,2,2,2,2) in a third of the cases, then mostly with a second live level inside the class of five), the other primes tree-shaped',
        'twelve7': 'twelve elements, built for Lemma C at 7: a structure with single elements at 7, these mostly congruent modulo 5, the others spread over the classes of 5',
        'twelve': 'twelve elements with a chosen structure at 7 or at 5, the other primes tree-shaped',
        'twelvetree': 'twelve elements, tree-shaped or uniformly random',
        'seven': 'seven elements, tree-shaped or uniformly random'}
out = []
runs = []
for fn in sorted(glob.glob('run-*.out')):
    lines = open(fn).read().splitlines()
    if not lines or not lines[0].startswith('{'): out.append('RUN %s HAS NO SUMMARY' % fn); continue
    st = json.loads(lines[0]); sm = {}
    for ln in lines[2:]:
        k, rest = ln.strip().split(') ', 1) if ') ' in ln else (None, None)
        if k is None: continue
        a, b, c = rest.split(); sm[k + ')'] = (int(a), int(b), c)
    runs.append((fn, st, sm))
out.append('**Thirteen elements** (`test13.py`). Asserted on every multiset: no signing adds up to 0; Lemma P (Bad = X ∪ the L_(q,i) of the live levels); the first text\'s Lemma 1 (|X| at most the term of the 3-split; exactly 924 for (11,1,1)); Lemma F (every first live level of 5, 7, 11, 13 against the number of its structure, the least over its full groups; a second live level of 5 empty unless the first is ((5,2,2,2,2); 0), then at most 32; a third level of 5 and a second of 7 empty); Lemma B (N = N_5 ∪ N_7 ∪ N_11 ∪ N_13; |N_5| ≤ 252 with 252 exactly when heavy at 5 and at most 210 otherwise; |N_7| ≤ 70, 70 exactly when heavy at 7, at most 64 otherwise; |N_11| ≤ 6 with 6 exactly for ((3,1,…,1); 0); |N_13| ≤ 2 with 2 exactly when 13 is live; |N| ≤ 330); Theorem 1 (at most 1260; at most 1226 for a 3-split other than (11,1,1)). On every multiset with 3-split (11,1,1) also: Lemma D ((D1) for every divisor; Bad = X ∪ N ∪ Y), Y = Y_5 ∪ Y_7 with the levels live for D = B \\ {u_2}, |Y_5| ≤ 8, |Y_7| ≤ 6, Lemma E (|N_5| + |Y_5| ≤ 252 and Y_5 = ∅ when heavy at 5; |N_7| + |Y_7| ≤ 76, at most 70 when not heavy at 7), and Theorem 2 (1260 if and only if (i) to (vi); otherwise at most 1258). Not asserted: the "then" descriptions of the sets in Lemma B beyond their sizes. (D2) as an equivalence was asserted in three later runs only (below). The second values 210 and 64 of (B5), (B7) were asserted as stated; of (B11) only "6 exactly for ((3,1,…,1); 0)", not the "otherwise at most 4". For ((3,2,2,2,2); 2) the three runs with seed 11 asserted 128, the later runs the 80 of Lemma F.')
out.append('')
out.append('| run | kind of multisets | multisets | with 3-split (11,1,1) | heavy at 5 / at 7 | first live levels of 5 / 7 / 11 / 13 | second live level of 5 (event nonempty) / third | Y ≠ ∅ | largest \\|Y_5\\|, \\|Y_7\\| met | with (i) to (vi) | with exactly 1260 | largest count met | largest for another split | largest under (11,1,1) without (i) to (vi) | failures |')
out.append('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
tot = 0; split = {}; struct = {}; eqc = 0; eq = 0; s11 = 0; sec = 0; ynon = 0
for fn, st, sm in runs:
    tot += st['multisets']; eqc += st['eq_cond']; eq += st['eq']; s11 += st['split11']; sec += st['second5_nonempty']; ynon += st['Ynonempty']
    n5 = sum(v[0] for k, v in sm.items() if k.startswith('5:')); n7 = sum(v[0] for k, v in sm.items() if k.startswith('7:'))
    n11 = sum(v[0] for k, v in sm.items() if k.startswith('11:')); n13 = sum(v[0] for k, v in sm.items() if k.startswith('13:'))
    mods = sorted(int(x) for x in st['by_modulus'])
    out.append('| `%s` | %s; %d moduli from %d to %d | %d | %d | %d / %d | %d / %d / %d / %d | %d (%d) / %d | %d | %d, %d | %d | %d | %d | %s | %d | %d |' % (
        fn, KIND[st['mode']], len(mods), mods[0], mods[-1], st['multisets'], st['split11'], st['heavy5'], st['heavy7'], n5, n7, n11, n13,
        st['two_live5'], st['second5_nonempty'], st['three_live5'], st['Ynonempty'], 2 * st['Y5max'], 2 * st['Y7max'], st['eq_cond'], st['eq'],
        2 * st['max_total'], str(2 * st['maxtotal_other']) if st['maxtotal_other'] else 'none met', 2 * st['max_noneq11'], st['failures']))
    for k, v in st['by_split'].items():
        r = split.setdefault(k, [0, 0]); r[0] += v[0]; r[1] = max(r[1], v[1])
    for k, v in sm.items():
        r = struct.setdefault(k, [0, 0, set()]); r[0] += v[0]; r[1] = max(r[1], v[1]); r[2].add(v[2])
out.append('')
out.append('Together %d multisets of thirteen elements, %d of them with 3-split (11,1,1); Y was nonempty in %d; %d had (i) to (vi), each of them with exactly 1260 bad signings, and no other multiset had 1260 (%d with exactly 1260 in all). The event of a second live level of 5 was nonempty in %d multisets. Counts are of signings of 8192 (the programs count the 4096 signings with first sign + and the numbers here are doubled).' % (tot, s11, ynon, eqc, eq, sec))
e7 = [(fn, st) for fn, st, sm in runs if 'e7_checked' in st]
out.append('')
out.append('The finer statements of (E7) (Y_7 = ∅ unless u_1, u_2 ∈ T_7; |Y_7| = 6 if and only if the four conditions hold, otherwise at most 4) were asserted in the runs %s only, on the multisets with 3-split (11,1,1) that are heavy at 7: %d multisets, %d of them with the four conditions (each with |Y_7| = 6, and no other with 6), %d with |Y_7| = 4.' % (
    ', '.join('`%s`' % fn for fn, st in e7), sum(st['e7_checked'] for fn, st in e7), sum(st.get('e7_cond', 0) for fn, st in e7), sum(st.get('e7_y4', 0) for fn, st in e7)))
d2 = [(fn, st) for fn, st, sm in runs if 'd2_multisets' in st]
out.append('')
out.append('(D2) as an equivalence (ε is bad at 3^(j_0)·e if and only if ε(u_1) = ε(u_2), e | u_1 − u_2 and η(ε) is bad at e for D, with "bad at e for D" counted from the definition on the twelve elements; this gives the map of (D3)) was asserted in the runs %s only: on %d multisets with 3-split (11,1,1) and every divisor e of the modulus prime to 3, %d pairs of a multiset and an e, in %d of which the set was not empty.' % (
    ', '.join('`%s`' % fn for fn, st in d2), sum(st['d2_multisets'] for fn, st in d2), sum(st.get('d2_pairs', 0) for fn, st in d2), sum(st.get('d2_nonempty', 0) for fn, st in d2)))
out.append('')
out.append('By 3-split, over these runs (signings of 8192):')
out.append('')
out.append('| 3-split | multisets | largest count of bad signings met | Theorem 1 allows |')
out.append('|---|---|---|---|')
for k in sorted(split, key=lambda k: -split[k][1]):
    out.append('| %s | %d | %d | %d |' % (k.replace(' ', '').replace(',)', ')'), split[k][0], 2 * split[k][1], 1260 if k == '(11, 1, 1)' else 1226))
out.append('')
out.append('First live levels of 5, 7, 11 and 13, by the structure of the full group with the least number (signings of 8192): for 5 the structures without a single element and those with a single element where an event of at least 100 signings was met; for 7 those where at least 36 were met; for 11 and 13 all that were met:')
out.append('')
out.append('| prime: structure | multisets | largest \\|L_(q,i)\\| met | Lemma F allows |')
out.append('|---|---|---|---|')
def nosingle(k): return ', 1' not in k.split(':')[1].split('),')[0] + ','
for k in sorted(struct, key=lambda k: (int(k.split(':')[0]), -struct[k][1])):
    q = int(k.split(':')[0]); r = struct[k]
    if q == 5 and not (nosingle(k) or 2 * r[1] >= 100): continue
    if q == 7 and 2 * r[1] < 36: continue
    b = sorted(2 * int(x) for x in r[2])
    out.append('| %s | %d | %d | %s |' % (k.replace(' ', ''), r[0], 2 * r[1], ' or '.join(str(x) for x in b) + (' (asserted in different runs)' if len(b) > 1 else '')))
out.append('')
out.append('')
r12 = []
for fn in sorted(glob.glob('run12-*.out')):
    ln = open(fn).read().splitlines()
    if ln and ln[0].startswith('{'): r12.append((fn, json.loads(ln[0])))
    else: out.append('RUN %s HAS NO SUMMARY' % fn)
out.append('**Lemma C and Lemma A7 directly** (`test12.py`; all signings with first sign +, "bad at e" from the definition for every divisor e of the modulus prime to 3). Asserted for twelve elements: N = F_0 ∪ N_5 ∪ N_7 ∪ N_11 ∪ N_13 with the levels live; N_11 = N_13 = ∅; |N_7| ≤ 6, and 6 only with ((6,1,…,1); 0) or ((4,3,1,…,1); 0) at 7, otherwise at most 4; |N_5 \\ F_0| ≤ 8, and 8 only with ((4,2,2,2,2); 0) at 5, otherwise at most 6. For seven elements: at most 6 signings bad at a power of 5, exactly 6 if and only if some level of 5 has ((3,1,1,1,1); 0), otherwise at most 4.')
out.append('')
out.append('| run | kind of multisets | multisets | twelve: N_7 ≠ ∅ / with 6 | twelve: N_5 \\ F_0 ≠ ∅ / with 8 | twelve: both nonempty | twelve: a live level of 11 | twelve: largest \\|N′\\| met | seven: some signing bad at a power of 5 / with 6 | failures |')
out.append('|---|---|---|---|---|---|---|---|---|---|')
for fn, st in r12:
    mods = sorted(int(x) for x in st['by_modulus'])
    out.append('| `%s` | %s; %d moduli from %d to %d | %d | %d / %d | %d / %d | %d | %d | %d | %d / %d | %d |' % (fn, KIND[st['mode']], len(mods), mods[0], mods[-1], st['multisets'],
        st['N7_nonempty'], st['with6at7'], st['N5p_nonempty'], st['with8at5'], st['both'], st['N11_levels'], 2 * st['max_Np'], st['seven_nonempty'], st['seven_with6'], st['failures']))
out.append('')
open('part3.md', 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
