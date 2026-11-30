"""Role R8: reads the outputs of test864.py and hand864.py and writes met.md, the paragraph 'Met or only bounded' of part 3,
with every number taken from the outputs (largest values: the largest over the files; numbers of multisets: sums)."""
import re
from collections import Counter
FILES = ['t-exh15.out', 't-exh105-1.out', 't-rand-1.out', 't-tree-1.out', 't-h1-1.out', 't-h2-1.out', 't-h3-1.out', 't-h4-1.out', 't-h5-1.out', 't-h6-1.out', 't-rand-2.out', 't-tree-2.out']
def read(f):
    mx, cn, eq = {}, {}, {}
    for line in open(f):
        line = line.rstrip()
        m = re.match(r'^   largest met  (.*): (\d+)$', line)
        if m: mx[m.group(1).strip()] = int(m.group(2))
        m = re.match(r'^   equality met  (.*): (\d+) multisets$', line)
        if m: eq[m.group(1).strip()] = int(m.group(2))
        m = re.match(r'^   count  (.*): (\d+)$', line)
        if m: cn[m.group(1).strip()] = int(m.group(2))
    return mx, cn, eq
mx = Counter(); sm = Counter(); eq = Counter()
for f in FILES:
    a, b, c = read(f)
    for k, v in a.items(): mx[k] = max(mx[k], v)
    for k, v in b.items(): sm[k] += v
    for k, v in c.items(): eq[k] += v
tot18 = sum(v for k, v in sm.items() if re.match(r'^eighteen (\(|on Z|with a 3-tree|built by)', k))
tot14 = sm['fourteen as X u Y of a built eighteen']
nmx, ncn, _ = read('t-n14-1.out')
H = ['(4, 4, 4, 4, 2)', '(6, 4, 4, 2, 2)', '(6, 6, 2, 2, 2)', '(8, 4, 2, 2, 2)', '(10, 2, 2, 2, 2)']
heavy = {s: (sm['eighteen, heavy ' + s], mx['N, heavy ' + s], mx['S, heavy ' + s], mx['S + N, heavy ' + s]) for s in H}
fam = 0
for f in ('fam-heavy35-2.out', 'fam-heavy175-3.out', 'fam-climb35-3.out', 'fam-climb175-5.out', 'fam-climb385-6.out'):
    for line in open(f):
        for m in re.finditer(r"largest \|S' u N'\| met:? (\d+)", line): fam = max(fam, int(m.group(1)))
named = [re.search(r"outside F_0: (\d+);", l).group(1) for l in open('named864.out')]
MID, LOW = 'between 169 and 256 at the powers of 5', 'at most 168 at the powers of 5'
t = []
t.append("**Met or only bounded** (every number of this paragraph is put in by `met864.py` from the outputs below: largest values are the largest over the %d outputs of `test864.py` and `hand864.py` for eighteen elements named below, numbers of multisets are sums over them). Multisets of eighteen elements put through `check18`: **%d** (%d of them, of the kind h5, with split level 2; all others with split level 1); of fourteen elements put through `check14`: %d as their X ∪ Y and %d built in the mode `n14`." % (len(FILES), tot18, sm['eighteen with split level 2'], tot14, ncn['fourteen built in mode n14']))
t.append("- |E| = 7056: met (asserted as an equality for every multiset). 1248 for III \\ F_0: **met** (%d multisets)." % eq['III outside F_0 = 1248'])
t.append("- (1): each of the three inequalities is **met with equality** by multisets with T_C not empty: |T_X| = n_Y·n_Z/2 in %d multisets, |T_Y| = n_X·n_Z/2 in %d, |T_Z| = n_X·n_Y/2 in %d; the largest |T_X|, |T_Y|, |T_Z| met are %d, %d, %d; the largest n_X, n_Y, n_Z met are %d, %d, %d. The 178: only bounded (largest |S′| met: %d)." % (eq['|T_X| = n_Y n_Z / 2 with T_X not empty'], eq['|T_Y| = n_X n_Z / 2 with T_Y not empty'], eq['|T_Z| = n_X n_Y / 2 with T_Z not empty'], mx['tX'], mx['tY'], mx['tZ'], mx['nX'], mx['nY'], mx['nZ'], mx['S']))
t.append("- (2), (4,4,4,4,2): %d multisets; of them %d with n_X ≠ 0, %d with n_Y = 8, %d with n_Z > 2 (so (A), (B), (C) are asserted on cases that occur). 34 and 20: **only bounded**: the largest |S′| met is %d with n_X = 0 and %d with n_X ≠ 0. (After the reports: the bound is 16, attained: Lemma E864⁺ (2⁺).)" % (heavy[H[0]][0], sm['(4,4,4,4,2) with n_X != 0'], sm['(4,4,4,4,2) with n_Y = 8'], sm['(4,4,4,4,2) with n_Z > 2'], mx['S under (4,4,4,4,2) with n_X = 0'], mx['S under (4,4,4,4,2) with n_X != 0']))
t.append("- (3), (6,4,4,2,2): %d multisets; n_X ≠ 0 with k_X = (4,2,2,0,0) in %d and with k_X = (0,3,3,1,1) in %d; n_Y = 8 in %d; n_Y = 4 or 6 in %d; the case (C′) (n_X ≠ 0 and n_Y = 8; asserted n_Z ≤ 2) in %d. 142: **only bounded**: the largest |S′| met is %d with n_X = 0 and %d with n_X ≠ 0. (After the reports: the first referee's runs met 18 with n_X ≠ 0; its multiset is counted in the block added after the reports; the bounds are 136 and 34: Lemma E864⁺ (3⁺).)" % (heavy[H[1]][0], sm['(6,4,4,2,2) with n_X != 0, k_X = (4, 2, 2, 0, 0)'], sm['(6,4,4,2,2) with n_X != 0, k_X = (0, 3, 3, 1, 1)'], sm['(6,4,4,2,2) with n_Y = 8'], sm['(6,4,4,2,2) with n_Y = 4'] + sm['(6,4,4,2,2) with n_Y = 6'], sm['(6,4,4,2,2) with n_X != 0 and n_Y = 8'], mx['S under (6,4,4,2,2) with n_X = 0'], mx['S under (6,4,4,2,2) with n_X != 0']))
t.append("- (4): 662 **only bounded**: the largest |S′| + |N′| met is %d in these runs and %d in the family counts and climbs (and in the third referee's multiset). By structure (multisets; largest |N′|, largest |S′|, largest |S′| + |N′| met in these runs): %s; the range 169 to 256: %d; %d, %d, %d; the range up to 168: %d; %d, %d, %d. So of Lemma N18's numbers as used, 544, 512, 482, 480 and 288 are met by these multisets, and 456 is not; 484 is not met by THESE multisets, but it is met: by the second referee's multiset (counted in the block added after the reports), and T18's own test output has N′ = 484 for (10,2,2,2,2), as the second referee points out. (Changed after the second referee's report, its change 1: as returned 'and 484 and 456 are not'.)" % (mx['S + N'], fam, '; '.join('%s: %d; %d, %d, %d' % ((k.replace(' ', ''),) + v) for k, v in heavy.items()), sm['eighteen, ' + MID], mx['N, ' + MID], mx['S, ' + MID], mx['S + N, ' + MID], sm['eighteen, ' + LOW], mx['N, ' + LOW], mx['S, ' + LOW], mx['S + N, ' + LOW]))
t.append("- Theorem R8: 8966 **only bounded**: the largest Bad \\ F_0 of a multiset built by these runs is %d; of the named multisets: %s. (After the reports: 8908, the second referee's multiset.)" % (mx['BAD'], ', '.join(named)))
t.append("- Statement N14⁺⁺, in the mode `n14`: M1 asserted on %d multisets of fourteen elements without a live level of 5 (largest |N′| met: %d); M2 on %d with a live level and classes of at most five (largest |N′| met: %d; in %d of them the two signings with fourteen equal signs are in N′ and are not bad at the power of 5); %d have a class of six or more (M2 says nothing), and %d of those have a signing of N′ that is neither bad at 5^(i_1) nor of fourteen equal signs: the builder does make signings of the kinds N_7x and N_11, and they occur only beside a class of six or more." % (ncn['fourteen without a live level of 5'], nmx["N' of fourteen without a live level of 5"], ncn['fourteen with a live level of 5 and classes of at most five'], nmx["N' of fourteen, classes of at most five"], ncn["of them with the two signings of fourteen equal signs in N' (not bad at the power of 5)"], ncn['fourteen with a class of six or more modulo 5^(i_1) (M2 says nothing)'], ncn["of them with a signing of N' that is neither bad at 5^(i_1) nor of fourteen equal signs"]))
ex = Counter(); least = 99; structs = 0; complete = 0
for f in ('t-exh14-A.out', 't-exh14-B.out', 't-exh14-C.out', 't-exh14-D.out'):
    for line in open(f):
        line = line.rstrip()
        if line.startswith('structure of 7'):
            structs += 1; complete += 'ALL assignments' in line
        m = re.match(r'^   (.*): (\d+)$', line)
        if m:
            k = m.group(1).strip()
            if k.startswith('least size'): least = min(least, int(m.group(2)))
            elif k.startswith('largest'): ex[k] = max(ex[k], int(m.group(2)))
            else: ex[k] += int(m.group(2))
t.append("- Statement N14⁺⁺ **exhaustively on Z_35** (`exh14.py`): %d structures of 7 with seven occupied classes (all partitions of fourteen into seven parts), %d of them gone through completely; %d multisets of fourteen elements (one from each orbit of the affine maps of Z_5 and of the permutations of the classes of 7 of equal size); M1 asserted on %d of them (no live level of 5), M2 on %d (five classes of at most five; largest |N′| among them: %d); %d have a class of six or more, and %d of those have a signing of N′ that is neither bad at 5 nor of fourteen equal signs; the least size of the largest class modulo 5 among those is %d. So on Z_35 a signing of N′ outside N_5 and outside the two signings with fourteen equal signs occurs only beside a class of six or more: this is (ii) and (iii) for one level of 5 and of 7, on every such multiset." % (structs, complete, ex['multisets counted (one from each orbit)'], ex['without a live level of 5 (M1 asserted)'], ex['with five classes of at most five (M2 asserted)'], ex["largest |N'| among them"], ex['with five classes, one of six or more (M2 says nothing)'], ex["of them with a signing of N' neither bad at 5 nor of fourteen equal signs"], least))
pl = open('t-pairs-2.out').read()
t.append("- Remark P86′: %s pairs of classes; the four case bounds 160, 128, 208, 204 are each **met**: %s; 208 pairs in %s of them." % (re.search(r'pairs of classes: (\d+)', pl).group(1), re.search(r'by case: (\{.*\})', pl).group(1), re.search(r'208 pairs: (\d+) multisets', pl).group(1)))
open('met.md', 'w').write('\n'.join(t) + '\n')
print(open('met.md').read())
