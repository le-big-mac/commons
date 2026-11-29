"""writes part3.md from the output files (no number of part 3 is typed by hand)"""
import re, glob, ast, sys
from collections import OrderedDict
KIND = {'fam': 'built for Lemma N12 and for the row (8,2,2): the structures of the proofs laid as the proofs say, about 3 in 10 with one residue redrawn at random',
        'cls': 'the 3-split chosen first, then each class a tree of its own for 3, 5, 7', 'rand': 'tree-shaped random', 'unif': 'uniformly random', 'ex9': 'ALL multisets containing 0 on Z_9', 'y': 'the kind y alone: 3-split (8,2,2), both ten-element multisets C_8 ∪ P and C_8 ∪ P′ laid so that they carry the third kind of N′ of N1\'s Lemma N ((4,1^6) at 7 with (6,1,1,1,1) at 5), about 3 in 10 with one residue redrawn', 'z': 'the kind z alone: the same with the second kind of N′ (two full groups (1,1,1,1,1) of 5), about 3 in 10 with one residue redrawn', 'ex15s': 'ALL multisets on Z_15 with the 3-splits named, up to the translations by 5, 10 and the unit 11 (no III on Z_15)'}
runs = []; split = OrderedDict(); n5 = {}; n7 = {}; ii822 = 0; tot = 0; totfail = 0; cross = []
ORDER = [(12,), (11, 1), (10, 2), (9, 3), (8, 4), (7, 5), (6, 6), (10, 1, 1), (9, 2, 1), (8, 3, 1), (8, 2, 2), (7, 4, 1), (7, 3, 2), (6, 5, 1), (6, 4, 2), (6, 3, 3), (5, 5, 2), (5, 4, 3), (4, 4, 4)]
files = sorted(glob.glob('twelve-*.out'))
for fn in files:
    txt = open(fn).read()
    if 'seconds:' not in txt: print('UNFINISHED', fn, file=sys.stderr); continue
    kind = fn.split('-')[1].split('.')[0]; st = {}; mode = None; head = ''
    for line in txt.splitlines():
        if line.startswith('=='): head = line[3:]; continue
        mm = re.match(r'^   (\([0-9, ]+\))\s+(\d+)\s+(\d+) \(\s*(\d+)\)\s+(\d+) \(\s*(\d+)\)\s+(\d+) \(\s*(\d+)\)\s+(\d+)$', line)
        if mm:
            p = ast.literal_eval(mm.group(1)); v = [int(mm.group(k)) for k in range(2, 10)]
            r = split.setdefault(p, [0, 0, v[2], 0, v[4], 0, v[6], 0]); r[0] += v[0]; r[1] = max(r[1], v[1]); r[3] = max(r[3], v[3]); r[5] = max(r[5], v[5]); r[7] = max(r[7], v[7]); continue
        if line.startswith('  N5 nonempty'): mode = 5; continue
        if line.startswith('  N7 nonempty'): mode = 7; continue
        if line.startswith('  above 154'): mode = None; above = line.strip(); continue
        if line.startswith('  (8,2,2): largest'):
            ii822 = max(ii822, int(re.search(r'3\^j0: (\d+)', line).group(1))); continue
        if mode and line.startswith('    ('):
            s, v = line.strip().rsplit(' [', 1); a, b = [int(x) for x in v.rstrip(']').split(',')]
            d = n5 if mode == 5 else n7; r = d.setdefault(s, [0, 0]); r[0] += a; r[1] = max(r[1], b); continue
        mm = re.match(r'^  (FAILURES): (\d+)', line)
        if mm: st['FAILURES'] = int(mm.group(2)); continue
        mm = re.match(r'^  cross-check with eng.values \(bad count equal\): (\d+) of (\d+)', line)
        if mm: cross.append((fn, int(mm.group(1)), int(mm.group(2)))); continue
        mm = re.match(r'^  (\S.*?)\s+(\d+)$', line)
        if mm: st[mm.group(1)] = int(mm.group(2))
    sec = re.search(r'seconds: (\d+)', txt).group(1)
    runs.append((fn, kind, head, st, sec, above)); tot += st.get('multisets', 0); totfail += st['FAILURES'] + sum(v for k, v in st.items() if k.startswith('FAIL '))
out = []
out.append('**Twelve elements** (`t12test.py`; the docstring lists the assertions a) to e)). Asserted on every multiset: "bad at 1" = "sum 0"; Lemma T, first case; Lemma N12 whole (|N′| ≤ 8; N′ = N_5 ∪ N_7; not both nonempty; the sizes of the classes modulo 5^(i_1); "at most 6 unless ((4,2,2,2,2); 0)"); |II \\ F_0| and |III \\ F_0| each against its number in Theorem A, and |Bad \\ F_0| against the number of the row; for the split (8,2,2): exactly 112 signings outside F_0 are bad at 3^(j_0), and at most 2 further signings lie in II \\ F_0. On a part of the multisets (every fourth; in the exhaustive run every sixteenth), Lemma T, third case: for ε in III every ε|C_t is a bad signing of C_t. Not asserted by a program: the second case of Lemma T (equal slices), and the single steps inside the rows.\n')
out.append('| run | kind of multisets | multisets | with N′ ≠ ∅ | with N_5 ≠ ∅ | with N_7 ≠ ∅ | (8,2,2) with the two extra signings of II | with exactly 154 beyond sum 0 | third case of Lemma T checked on | failures |')
out.append('|---|---|---|---|---|---|---|---|---|---|')
for fn, kind, head, st, sec, above in runs:
    mods = re.search(r'multisets by modulus \{(.*)\}', head); ms = ''
    if mods: ks = [int(x.split(':')[0]) for x in mods.group(1).split(',')]; ms = '; moduli %d to %d' % (min(ks), max(ks))
    elif kind in ('y', 'z'): ms = '; moduli ' + head.split('moduli ')[-1]
    elif 'multisets by split' in head: ms = '; multisets by split ' + head.split('multisets by split ')[1]
    else: ms = ' (%s)' % head.split(': ')[-1]
    out.append('| `%s` | %s%s | %d | %d | %d | %d | %d | %d | %d | %d |' % (fn, KIND[kind], ms, st.get('multisets', 0), st.get("multisets with N' nonempty", 0), st.get('multisets with N5 nonempty', 0), st.get('multisets with N7 nonempty', 0),
               st.get("(8,2,2) multisets with II' nonempty", 0), st.get('multisets with exactly 154 beyond sum 0', 0), st.get('multisets on which the third case of Lemma T was checked', 0), st['FAILURES']))
out.append('\nTogether %d multisets of twelve elements in %d runs; failures: %d; multisets above 154: %s. Cross-check of the count of bad signings with `eng.values` on further multisets: %s.\n' % (
    tot, len(runs), totfail, 'none' if all(r[5].endswith('[]') for r in runs) else 'SEE THE FILES', ', '.join('%d of %d equal (`%s`)' % (a, b, fn) for fn, a, b in cross)))
rb = [(r[0], r[3].get("multisets with exactly 154 on which Remark B' was checked", 0)) for r in runs]
out.append('Remark B′ (a multiset with exactly 154 has 3-split (8,2,2) and its class of four modulo 5^(i_1) is P ∪ P′) was added to the program after the first three runs; it was asserted on every multiset with exactly 154 of the later runs: %d multisets (%s), and on the multiset of the brief.\n' % (sum(x[1] for x in rb), ', '.join('%d in `%s`' % (x[1], x[0]) for x in rb if x[1])))
out.append('The kinds y and z were added after the runs `twelve-fam-11.out` and `twelve-fam-31.out` (in those, the two extra signings of the row (8,2,2) come from the kind of the multiset on Z_45, where C_8 ∪ P is (2,2,2,2,2) at 5: the first kind of N′ of N1\'s Lemma N). `twelve-fam-41.out` contains the kind y; `twelve-y-44.out` and `twelve-z-45.out` are the kinds y and z alone (z is never drawn by the family itself).\n')
out.append('By 3-split, over these runs (signings of 4096):\n')
out.append('| 3-split | multisets | largest II \\ F_0 met | the proof allows | largest III \\ F_0 met | the proof allows | largest Bad \\ F_0 met | Theorem A allows | largest N′ met |')
out.append('|---|---|---|---|---|---|---|---|---|')
att = []
for p in ORDER:
    if p in split:
        r = split[p]; out.append('| %s | %d | %d | %d | %d | %d | %d | %d | %d |' % (str(p).replace(' ', '').replace(',)', ')'), r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7]))
        if r[5] == r[6]: att.append(str(p).replace(' ', '').replace(',)', ')'))
out.append('\nThe number of Theorem A for Bad \\ F_0 was met in the rows %s; in the other rows it is not shown to be attained. In the split (8,2,2) the largest number met of signings of II \\ F_0 that are not bad at 3^(j_0) was %d (allowed 2).\n' % (', '.join(att), ii822))
out.append('Lemma N12, what was met. N_5 ≠ ∅, by the structure of the first live level of 5 (sizes of the full groups; elements outside them): multisets, largest |N_5| met:\n')
for s in sorted(n5): out.append('- %s: %d multisets, largest %d' % (s, n5[s][0], n5[s][1]))
out.append('\nN_7 ≠ ∅, by the structure of the live level of 7 (sizes of the full group; elements outside): multisets, largest |N_7| met:\n')
for s in sorted(n7): out.append('- %s: %d multisets, largest %d' % (s, n7[s][0], n7[s][1]))
out.append('')
for fn, title in (('examples.out', '**The two multisets of the brief** (`t12ex.py`, `examples.out`), with the assertions of `t12test.py` on them:'),
                  ('small-r11.out', '**(8.11) directly** (`t12small.py r11`; "largest met" is the largest |N| met; allowed 94):'), ('small-nine.out', '**Lemma 9 directly** (`t12small.py nine`; (a) and (b) asserted on every multiset; "largest met": the largest number of bad signings, the largest number of bad signings with a sum other than ±3 (allowed 30), the largest sum of the two (allowed 126)):'),
                  ('small-seven.out', '**Lemma 7s directly** (`t12small.py seven`; asserted: the counts by sum, and "sum ±3" = "bad at a power of 3"; "largest met": the largest numbers of bad signings with sum ±3 (allowed 20), with sum ±1 or ±5 (allowed 6), with sum ±7 (allowed 2)):'), ('small-mix.out', '**Lemma X directly** (`t12small.py mix`; pairs of multisets on one modulus, every common divisor d, not only those of III; "largest met": the largest number of pairs bad at a common divisor whose sums do not add up to 0, for five and five elements (allowed 32) and for seven and five (allowed 128)):')):
    try: txt = open(fn).read()
    except FileNotFoundError: out.append(title + ' NOT RUN.\n'); continue
    keep = [l for l in txt.splitlines() if not l.startswith('  by 3-split') and not l.startswith('  N5 nonempty') and not l.startswith('  N7 nonempty') and not l.startswith('    (')]
    out.append(title + '\n\n```\n' + '\n'.join(l[:400] for l in keep) + '\n```\n')
open('part3.md', 'w').write('\n'.join(out) + '\n'); print('written; runs', len(runs), 'multisets', tot, 'failures', totfail)
