"""R10104: puts result.md together: part0.md, part1a.md, part1b.md, part2.md, part 3 (formed HERE from the outputs of
the runs, so that no count of a run is typed), part4.md (parts 4 to 7).  Asserts that every error file of the runs is
empty.  The table by heavy list of Theorem R10104 (V5) is formed here from the lines of N24's table.
usage: assemble.py [draft]"""
import glob, os, re, sys

def rd(f): return open(f).read()
def lines(f): return rd(f).rstrip('\n').split('\n')

draft_ok = len(sys.argv) > 1
errs = sorted(glob.glob('*.err'))
for f in errs: assert os.path.getsize(f) == 0, ('error file not empty', f)

out = []
P = out.append
P('## 3. The tests\n')
P('Every count is exact: integers only; where two halves are met by a hash, every match is compared entry by entry (the third way of 3.2 alone uses complex numbers with a tolerance, as a check of the two integer routines). Every program ran through the wrapper (2 GB, one thread), one process at a time, each run under fifteen minutes. **No assertion failed in any run**; the %d error files of the runs (`*.err`) are empty (asserted by `assemble.py`, which also wrote every number of this part from the outputs named).\n' % len(errs))
P('**3.1 The programs** (all in my folder). `r10lib.py` (the criterion for "bad at d": R1084\'s dense routine, and my sparse form of it); `t_lib.py` (the two against each other and against the definition); `a1010.py` (the table of the three numbers, the list of Lemma A1010, and `analyse`, the exact analysis of one pair of classes); `t_pairs10.py` (random pairs of classes of ten); `t_top10.py` (random pairs near the top of the list: both classes (6,2,2));`t_built10.py` (built pairs, and walks); `t_np.py` (the residues modulo 5 of one class, exhaustive); `cnt24.py` (twenty-four elements over all 16777216 signings with the pieces, by meeting the three classes); `t_row24.py` (random multisets of the row); `t_built24.py` (built multisets of the row); `single24.py` (the coordinator\'s multiset with single elements and second levels); `assemble.py`.\n')
P('**3.2 "Bad at d": three ways agree** (`t_lib.py`; ASSERTED).\n')
for f in sorted(glob.glob('t_lib-*.out')): P('- ' + rd(f).strip())
P('')
P('**3.3 Lemma A1010.**\n')
P('*The list, formed from the table of the three numbers* (`a1010.py`, output `caselist.out`, whole; its last line is ASSERTED):\n')
P('```\n' + rd('caselist.out').rstrip() + '\n```\n')
P("*What `a1010.analyse` ASSERTS for every pair (X, Y) that it is given* (all sets counted from the definitions over the 1024 signings of each class and every divisor of the modulus): for both classes |N′| ≤ 2, |O\\*| ≤ o\\*, |Z_≥| ≤ M, the number of signings bad above the split level ≤ m; Π = ∅ in (K0); in (K1), type by type, A ≤ |O\\*(X)|·|O\\*(Y)|, B ≤ |O\\*(X)|·|Z_≥(Y)|, C ≤ |O\\*(Y)|·|Z_≥(X)| with the exact sets of the pair, and |Π| ≤ the number of (K1) for the two 3-splits; in (K2), with the exact sets of the pair, types A and C together ≤ |O\\*(Y)|·|III(X)| + |N′(Y)|·(|O\\*(X)| + |W(X)|) and type B ≤ 252·|O\\*(X)|; for (6,2,2) first: |R_30| ≤ 30, |R_8| ≤ 8, |O(X_6)| ≤ 2 with ONE level v_6 ≥ j_6 > j_X, |Z_≥(X_6)| ≤ 8 if O(X_6) ≠ ∅; in (i): R_8 = ∅ and types A, C ≤ 80·|O\\*(Y)| + |N′(Y)|·(|O\\*(X)| + |W(X)|); in (ii): the same with 32; in (iii): type B ≤ 252·|R_30| + |R_8|·|Z_≥(Y)| and types A, C ≤ 88·|O\\*(Y)| + |N′(Y)|·(|O\\*(X)| + |W(X)|); then |Π| ≤ the number of the pair's own case (with its own |N′(Y)| and, in (K2), the o\\* and M of the 3-split of Y) and |Π| ≤ 11780. So every inequality of the proof is asserted with the exact sets, and every case number against the exact |Π|.\n")
P('*Random pairs of classes of ten* (`t_pairs10.py`; the generator is R1084\'s: random 3-trees, forced first splits with (6,2,2) favoured, residues modulo 5 and 7 by structure, ten elements as (2,2,2,2,2) modulo 5 so that N′ is not empty; moduli 3^K, 3^K·5, 3^K·7, 3^K·35; the family `top` is of `t_top10.py`: both classes with 3-split (6,2,2) at random levels on Z_1215, residues modulo 5 by structure, among them the five pairs in five classes and the residues of `t_np.py`; **a family marked "+" is analysed by `a1010p.analyse_plus`**, which asserts all of the above and Lemma A1010⁺: for (7,3) first, type B and types A, C with the exact sets by j_3 against j_Y, and the number of the case; for sub-case (iii) with (6,2,2), types A, C with 80 for 88, that every signing of O\\*(Y) is bad at exactly one level from j_Y on, and the number of the case; and |Π| ≤ 11476; **a family marked "R" (after the reports) is analysed by `a1010r.analyse_r`**, which asserts all of that and referee r10104a\'s Argument R, its steps on the pairs of sub-case (iii) and the number of the case and 11076 on every pair (3.7 says on how many); its family `topp` is both classes (6,2,2) on Z_93555 with the referee\'s pattern of residues modulo 7 and 11):\n')
tot = 0; totplus = 0; totR = 0; rows = {}
for f in sorted(glob.glob('tp-*.out')):
    L = lines(f)
    m = re.match(r"family (\S+), seed (\d+): (\d+) pairs \(X, Y\) counted exactly, no assertion failed; (\d+) of them with N' of a class not empty; largest \|Pi\| met: (\d+)", L[0])
    assert m, f
    tot += int(m.group(3))
    if m.group(1).endswith('+'): totplus += int(m.group(3))
    if m.group(1).endswith('R'): totR += int(m.group(3))
    P("- `%s`: family %s, seed %s: %s pairs of classes counted exactly; %s of them with N′ of a class not empty; largest |Π| met: %s" % (f, m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)))
    for l in [x for x in L[2:-1] if ' | ' in x]:
        c = [x.strip() for x in l.split(' | ')]
        key = (c[0], c[1]); r = rows.setdefault(key, [0, -1, 0, ''])
        r[0] += int(c[2])
        if int(c[3]) > r[1]: r[1], r[2], r[3] = int(c[3]), int(c[4]), c[5]
P('')
P('Together %d pairs of classes (the sum of the numbers above, by `assemble.py`), %d of them in the families marked "+" and %d in the families marked "R" (after the reports). By case, over all these runs (the last column is the number of the case for the pair that has the largest |Π| met, with its own |N′(Y)| and the 3-split of its Y, in a family marked "+" the number of Lemma A1010⁺; "MET" where the two are equal):\n' % (tot, totplus, totR))
P("| case | N′ of the class that splits later | pairs of classes | largest \\|Π\\| met | the number of its case | |")
P('|---|---|---|---|---|---|')
met = []
for key in sorted(rows):
    r = rows[key]
    P('| %s | %s | %d | %d | %d | %s |' % (key[0], key[1].replace("N' of the later class ", ''), r[0], r[1], r[2], 'MET' if r[1] == r[2] and r[1] > 0 else ''))
    if r[1] == r[2] and r[1] > 0: met.append((key[0], r[1]))
P('')
P('Largest |Π| met in the random runs: %d. Case numbers met exactly with |Π| > 0: %s.\n' % (max(r[1] for r in rows.values()), '; '.join('%s: %d' % x for x in sorted(set(met)))))
P('*Built pairs* (`t_built10.py`, output `built10.out`; every assertion of `analyse`; the expectations in the head of the program were written before the run; the equalities 10868, 10792, 9576 for b1, b2, b4 are ASSERTED, the others are printed as MET or NOT MET; after referee r10104b\'s report, its change 5: "written before the run" is shown only for this second run of the program: the kept first run, `built10-first-run.out`, already has 10868, 10792 and 9576 for b1, b2, b4 and prints no expectation, so for these three the expectation was written after a run had shown the number; for b10, b11, b12 there was no earlier run):\n')
for l in lines('built10.out'):
    if l.startswith('b'): P('- ' + l)
P('')
P('*Walks from built pairs* (the 3-trees stay, the residues modulo 5 and 7 move; a walk from one start bounds nothing):\n')
for l in lines('built10.out'):
    if l.startswith('walk'): P('- ' + l)
P('')
P('*The residues modulo 5 of a class and the partners of a signing of N′(Y)* (`t_np.py`, output `t_np.out`, whole; exhaustive over the residues of the three classes; used to build b12):\n')
for l in lines('t_np.out'): P('- ' + l)
P('')
P('**3.4 The row: Lemma III10104, Lemma S10104, Lemma S10104⁺, Theorem R10104.**\n')
P("*What `cnt24.row` ASSERTS for every multiset B that it is given* (all 16777216 signings; every divisor of the modulus): the 3-split is (10,10,4); a signing bad at d = 3^v·e with 0 < v < j_0 is bad at e (Lemma T); |E| = 381600 and E ⊂ II; the cover Bad(B) \\ F_0 ⊂ E ∪ S′ ∪ III° ∪ N′(B); S′ is the disjoint union of S_X, S_Y, S_ZD; |S_ZD| ≤ 578; |N′(X ∪ Z)|, |N′(Y ∪ Z)| ≤ 34; |S_X| ≤ Wt(X ∪ Z) ≤ 7560 and |S_Y| ≤ Wt(Y ∪ Z) ≤ 7560 (the weights computed from N′ of the fourteen elements, counted from the definition); |S′| ≤ 15698; |III°| ≤ 6·|Π(X, Y)| with Π(X, Y) counted from the definition; if the modulus is at most 3000, all assertions of `analyse` for (X, Y); |N′(B)| ≤ 30928; at most 498906 bad signings outside F_0 (the theorem in its form (b), which is the sharper). **Two assertions on single signings were added to `cnt24.row` after the first runs** (the runs with the seeds 1 and 21 were made before; the runs with the seeds 22 and 23 and `t_built24.py` after; the starts and the ends of the walks of 3.5 and the multisets c6 are counted without the set Π(X, Y), so for them only the second of the two is made): every signing of III° has a part of sum 0 on Z and its parts (η, κ) form a pair of Π(X, Y) (the proof of Lemma III10104); for every signing ε of S′ the signings (ε|X, −ε|Z) of X ∪ Z and (ε|Y, −ε|Z) of Y ∪ Z are bad at a divisor prime to 3 (Lemma S10104 (1) for the two unions with Z; not asserted for X ∪ Y).\n")
P('*Random multisets of the row* (`t_row24.py`; its head says how each family is made):\n')
tot24 = 0
names = ['bad signings outside F_0', "|S'|", '|S_X|', '|S_Y|', '|S_ZD|', '|III°|', "|N'(B)|", 'Wt(X u Z)', 'Wt(Y u Z)', '|Pi(X, Y)|']
best = {}
for f in sorted(glob.glob('tr-*.out')):
    L = lines(f)
    m = re.match(r'family (\S+), seed (\d+): (\d+) multisets', L[0]); assert m, f
    tot24 += int(m.group(3)); vals = []
    for l in L[1:11]:
        mm = re.match(r'largest (.*?) \(.*?\): (\d+) at \((\d+),', l); assert mm, l
        short = mm.group(1); vals.append('%s %s' % (short.replace('bad signings outside F_0', 'outside F_0').replace(' (the theorem: at most 498906)', ''), mm.group(2)))
        k = short.split(' (')[0]
        if int(mm.group(2)) > best.get(k, (-1, ''))[0]: best[k] = (int(mm.group(2)), 'Z_%s, `%s`' % (mm.group(3), f))
    g = re.match(r'least 6\|Pi\| - \|III°\| among the multisets with III° not empty: (\S+) at', L[11])
    P('- `%s`: family %s, seed %s: %s multisets, each counted over all signings; largest: %s; least 6·|Π| − |III°|: %s' % (f, m.group(1), m.group(2), m.group(3), ', '.join(vals), g.group(1) if g else '?'))
P('')
P('Together %d multisets of twenty-four elements (the sum of the numbers above). The largest values over all these runs: %s.\n' % (tot24, '; '.join('%s: %d (%s)' % (k, v[0], v[1]) for k, v in best.items())))
P('*Built multisets of the row* (`t_built24.py`, output `built24.out`; the expectations in its head and in its comments were written before the run; those of c1, c3 and c4 are ASSERTED, the others are printed as MET or NOT MET):\n')
if os.path.exists('built24.out'):
    for l in lines('built24.out'): P('- ' + l)
P('')
P('The line c3 is the count that holds my counter against the coordinator\'s: `twenty-four/recount-ends-1.out` has for this multiset "the search 3182924, EXACT 3182924 (EQUAL)", by a program that shares no routine with mine, and the planner\'s third map has its pieces 1112 + 65136 + 30920.\n')
P('**3.5 The coordinator\'s multiset (the best known when these runs were made; since the reports the best known is another: Remark L (1)) with single elements and a second level of 5 and of 7** (`single24.py`, outputs `sg-…`, and `single24b.py`, outputs `sgb-…`, which is the same program with a faster count: the sixteen parts on Z met at once; the head of `single24.py` says what moves; every multiset counted exactly over all signings; the start and the end of each walk counted again with the pieces by `cnt24.row`, the two totals asserted equal; **a walk from one start bounds nothing**). Kinds: `first`: on Z_8505, single elements move at the first levels (one element takes a new residue modulo 5 or 7 or a new residue modulo 243 inside its class modulo 27; or two elements exchange their residues modulo 5, or modulo 7, so that the lists stay); `25flat`, `49flat`, `2549flat`: every element singly takes a digit at the second level of 5 (Z_42525), of 7 (Z_59535) or of both (Z_297675), from the start in which all digits are 0; `25spread`, `2549spread`: the same from the start in which, in each class of six modulo 5, one pair keeps the digit 0 and the four other elements take the digits 1, 2, 3, 4.\n')
P('| output | kind | modulus | multisets counted | moves kept | of them upward | start | end | the end has E, S′, III°, N′ |')
P('|---|---|---|---|---|---|---|---|---|')
wsteps = 0; wtop = 0; wends = []
for f in sorted(glob.glob('sg*-*.out')):
    for l in lines(f):
        if 'multisets counted exactly' in l:
            m = re.match(r"(\S+), seed (\d+), Z_(\d+): (\d+) multisets counted exactly, (\d+) moves kept, (\d+) of them upward; the start has (\d+) bad signings, the end (\d+) \(([+-]\d+) against 3182924\); the end (\[.*?\]): (.*)", l)
            assert m, f
            pc = re.search(r"E (\d+), S' (\d+) .*?III° (\d+) .*?N' (\d+);", m.group(11)); assert pc, f
            P('| `%s` | %s, seed %s | %s | %s | %s | %s | %s | %s (%s) | %s, %s, %s, %s |' % (f, m.group(1), m.group(2), m.group(3), m.group(4), m.group(5), m.group(6), m.group(7), m.group(8), m.group(9), pc.group(1), pc.group(2), pc.group(3), pc.group(4)))
            wsteps += int(m.group(4)); wtop = max(wtop, int(m.group(8))); wends.append((int(m.group(6)), int(m.group(8))))
            # the sentences of Remark L (3), held against the outputs: no upward move; start = end = 3182924; the pieces
            # of the start at the end; at the second levels every move was kept
            assert int(m.group(6)) == 0 and m.group(7) == m.group(8) == '3182924', f
            assert (pc.group(1), pc.group(2), pc.group(3), pc.group(4)) == ('381600', '1112', '65136', '30920'), f
            if m.group(1) != 'first': assert int(m.group(5)) == int(m.group(4)) - 1, f
P('')
P('Together %d multisets counted in these %d walks; the largest number of bad signings at an end is %d; %d of the walks made an upward move; %d of them end above 3182924. The end of each walk and its pieces are in its output file.\n' % (wsteps, len(wends), wtop, sum(1 for u, e in wends if u > 0), sum(1 for u, e in wends if e > 3182924)))
P('*The whole neighbourhood of the coordinator\'s multiset under moves of single elements at the first levels of 5 and 7* (`nbhd24.py`, output `nbhd24.out`; an exhaustive list of single moves, each multiset counted exactly; x5, x7: two elements exchange their residues modulo 5, modulo 7; n5, n7: one element takes another residue modulo 5, modulo 7):\n')
for l in (lines('nbhd24.out') if os.path.exists('nbhd24.out') else ['x5 (NOT RUN YET)']):
    if l[:2] in ('x5', 'x7', 'n5', 'n7'):
        P('- ' + re.sub(r', at \[.*?\]', '', l))
        assert draft_ok or '; 0 of them have more than 3182924 bad signings' in l, l
P('')
P('*The two sharper cases of Lemma A1010⁺ as numbers* (`a1010p.py`, output `caselist-plus.out`, whole):\n')
P('- ' + (rd('caselist-plus.out').strip() if os.path.exists('caselist-plus.out') else 'NOT RUN YET') + '\n')
import asm_after
asm_after.section37(P)
if os.path.exists('part3-tail.md'): P(rd('part3-tail.md').rstrip() + '\n')
open('part3.md', 'w').write('\n'.join(out) + '\n')
tab = ['| list of B at 5 | N24 (b): at most | form (a): 381600 + 17714 + 70680 + it | form (b): 381600 + 15698 + 70680 + it | (a) below 501954 | N24 (b) without its Propositions T24 and P24 | then form (a); form (b) |', '|---|---|---|---|---|---|---|']
nl = 0
n24 = open('/home/agent3/lean/lift-check/even/round-n24/n24/result.final.md').read()
mw = re.search(r'Without the two propositions \(b\) has (\d+), (\d+), (\d+), (\d+) for the four lists with a class of twelve or more', n24.replace('\n', ' '))
assert mw
without = [int(mw.group(i)) for i in (1, 2, 3, 4)]; four = []
for l in n24.split('\n'):
    m = re.match(r'\| (\([0-9,]+\)) \| .*? \| \*\*(\d+)\*\* \|', l)
    if m and sum(int(x) for x in m.group(1).strip('()').split(',')) == 24:
        v = int(m.group(2)); a = 381600 + 17714 + 70680 + v; b = 381600 + 15698 + 70680 + v; nl += 1
        if int(m.group(1).strip('()').split(',')[0]) >= 12:
            w = without[len(four)]; four.append(v); assert w >= v
            extra = '%d | %d; %d' % (w, 381600 + 17714 + 70680 + w, 381600 + 15698 + 70680 + w)
        else: extra = 'the same | the same'
        tab.append('| %s | %d | %d | %d | %d | %s |' % (m.group(1), v, a, b, 501954 - a, extra))
assert nl == 13 and four == [28552, 27616, 26984, 27096], (nl, four)
text = ''.join(rd(f).rstrip('\n') + '\n\n' for f in ('part0.md', 'part1a.md', 'part1b.md', 'part2.md', 'part3.md', 'part4.md'))
assert text.count('@@BYLIST@@') == 1
text = text.replace('@@BYLIST@@', '\n'.join(tab))
import asm_last
assert text.count('@@N24PART6@@') == 1 and text.count('@@RCOUNT@@') >= 3
text = text.replace('@@N24PART6@@', asm_last.part6(n24)).replace('@@RCOUNT@@', asm_last.rcount(totR))
# the counts that Remarks C and L and part 0 quote from the runs are held against the outputs they come from
b24 = {l.split(' ')[0]: l for l in lines('built24.out') if l.split(' ')[1].startswith('[')}
for key, nums in (('b1 ', ['|Pi| = 10868 ']), ('b2 ', ['|Pi| = 10792 ']), ('b10 ', ['|Pi| = 10916 ']), ('b11 ', ['|Pi| = 10856 ']), ('b12 ', ['|Pi| = 10936 ', 'type A 40, B 7816, C 3080'])):
    l = [x for x in lines('built10.out') if x.startswith(key)]; assert len(l) == 1
    for s in nums: assert s in l[0], (key, s)
for key, nums in (('c1', ['3174724 bad', 'III° 65208 ', "N' 23760;"]), ('c5', ['3175012 bad', 'III° 65496 ', "N' 23760;"]), ('c7', ['3151372 bad', 'III° 65616 ', "N' 0;"]),
                  ('c3', ['3182924 bad', "S' 1112 (S_X 528, S_Y 512, S_ZD 72", 'III° 65136 ', "N' 30920;"]), ('c4', ['S_X 6720,', "N' 24024;"]),
                  ('c6a', ['3182932 bad', "N' 30928;", "S' 1112 ", 'III° 65136 ']), ('c6b', ['3182932 bad']), ('c6c', ['3182932 bad'])):
    for s in nums: assert s in b24[key], (key, s)
assert 'type A 0, B 8200, C 2656' in rd('built24.out') and 'its number 11544' in rd('built24.out')
assert '47250 structures' in rd('t_np.out') and 'is 40, at the residues ((0, 0, 0, 0, 0, 1), (0, 1), (0, 1)); with all residues equal it is 30' in rd('t_np.out')
for s in ('10868', '10916', '10936', '65208', '65496', '65616', '3174724', '3175012', '3151372', '23760', '24024', '3182932', '47250', '11544'):
    assert s in text, s
assert 'largest |Pi| met: 10936 at' in lines('tp-topplus-13.out')[0]
print('largest |Pi| in the random runs: %d' % max(r[1] for r in rows.values()))
wl = [l for l in lines('built10.out') if l.startswith('walk')]; assert len(wl) == 4
for l in wl:
    m = re.search(r'start (\d+), end (\d+), largest met (\d+)', l); assert m and m.group(1) == m.group(2) == m.group(3), l
draft = len(sys.argv) > 1                    # "assemble.py draft" writes result.draft.md and allows what is not yet run
assert draft or ('@@WALKS@@' not in text and 'NOT RUN YET' not in text and '@@' not in text)
name = 'result.draft.md' if draft else 'result.md'
open(name, 'w').write(text.rstrip('\n') + '\n')
print('%s written: %d characters; part 3: %d characters; %d error files, all empty' % (name, len(text), len(rd('part3.md')), len(errs)))
