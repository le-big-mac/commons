"""Role R8, ADDED AFTER THE REPORTS: reads the outputs of after864.py (a-*.out) and of climb864.py (c-*.out) and writes
met2.md, the paragraph 'what the added runs met' of part 3, with every number taken from the outputs (largest values:
the largest over the files; numbers of multisets: sums over the files)."""
import re
from collections import Counter
FILES = ['a-exh15.out', 'a-exh105.out', 'a-tree.out', 'a-h1.out', 'a-h2.out', 'a-h3.out', 'a-h4.out', 'a-h5.out', 'a-h6.out', 'a-rand.out']
mx = Counter(); sm = Counter(); eq = Counter()
for f in FILES:
    txt = open(f).read(); assert 'no assertion failed' in txt, f
    for line in txt.split('\n'):
        m = re.match(r'^   largest met  (.*): (\d+)$', line)
        if m: mx[m.group(1).strip()] = max(mx[m.group(1).strip()], int(m.group(2)))
        m = re.match(r'^   equality met  (.*): (\d+) multisets$', line)
        if m: eq[m.group(1).strip()] += int(m.group(2))
        m = re.match(r'^   count  (.*): (\d+)$', line)
        if m: sm[m.group(1).strip()] += int(m.group(2))
H = ['(4, 4, 4, 4, 2)', '(6, 4, 4, 2, 2)', '(6, 6, 2, 2, 2)', '(8, 4, 2, 2, 2)', '(10, 2, 2, 2, 2)']
cl = {}
for tag, s in (('102222', '(10, 2, 2, 2, 2)'), ('66222', '(6, 6, 2, 2, 2)'), ('84222', '(8, 4, 2, 2, 2)')):
    runs = []
    for f in ['c-%s.out' % tag, 'c2-%s.out' % tag] + ([] if tag == '102222' else ['c3-%s.out' % tag]):
        m = re.search(r"(\d+) starts, (\d+) exact counts; asserted in every count: \|S'\| \+ \|N'\| <= (\d+); largest met: (\d+) \(\|S'\| (\d+), \|N'\| (\d+)\)", open(f).read())
        runs.append(tuple(int(x) for x in m.groups()))
    top = max(runs, key=lambda r: r[3])
    cl[s] = (sum(r[0] for r in runs), sum(r[1] for r in runs), runs[0][2], top[3], top[4], top[5])
t = []
t.append("**What the added runs met** (every number of this paragraph is put in by `met864b.py` from the outputs `a-*.out` of `after864.py` and `c-*.out`, `c2-*.out`, `c3-*.out` of `climb864.py` and `climb864b.py`; largest values are the largest over the %d outputs, numbers of multisets are sums). Multisets of eighteen elements through the added assertions S1, S2, R1 to R4 (after every assertion of `test864.py`): **%d**; no assertion failed in any run." % (len(FILES), sm['eighteen through the added assertions']))
t.append("- Fact (S) (S1) and the common divisor (S2) were asserted for every signing of S′ of every multiset. Signings of S′ with three different sums (half count over all multisets): %d. The pair counts: P_X below n_Y·n_Z/2 in %d multisets, P_Y below n_X·n_Z/2 in %d, P_Z below n_X·n_Y/2 in %d; |T_X| = P_X with T_X not empty in %d multisets, |T_Y| = P_Y in %d, |T_Z| = P_Z in %d (so the sharper form of (1) is met with equality)." % (sm["signings of S' with three different sums (half count)"], sm['multisets with P_X below n_Y n_Z / 2'], sm['multisets with P_Y below n_X n_Z / 2'], sm['multisets with P_Z below n_X n_Y / 2'], eq['|T_X| = P_X with T_X not empty'], eq['|T_Y| = P_Y with T_Y not empty'], eq['|T_Z| = P_Z with T_Z not empty']))
t.append("- (2⁺), (4,4,4,4,2): n_X = 0 in %d multisets, largest |S′| met **%d** (asserted at most 16); n_X ≠ 0 and n_Y = 0 in %d, largest |S′| met **%d** (asserted at most 8); n_X ≠ 0 and n_Y ≠ 0 in %d, largest |S′| met **%d** (asserted at most 4, with T_X and T_Y empty). |S′| + |N′| ≤ 560 asserted; 560 met in %d multisets." % (sm['(4,4,4,4,2): n_X = 0'], mx['S under (4,4,4,4,2), n_X = 0'], sm['(4,4,4,4,2): n_X != 0, n_Y = 0'], mx['S under (4,4,4,4,2), n_X != 0, n_Y = 0'], sm['(4,4,4,4,2): n_X != 0, n_Y != 0'], mx['S under (4,4,4,4,2), n_X != 0, n_Y != 0'], eq["|S'| + |N'| = 560 under (4,4,4,4,2)"]))
t.append("- (3⁺), (6,4,4,2,2): n_X ≠ 0 in %d multisets (asserted for each: |S′| ≤ 34 and n_Y is 0 or 8), largest |S′| met with n_X ≠ 0: **%d**; largest |S′| met in all: %d (asserted at most 136); largest |S′| + |N′| met: %d (asserted at most 648). So 34, 136 and 648 are only bounded." % (sm["(6,4,4,2,2): n_X != 0 (asserted |S'| <= 34 and n_Y in {0, 8})"], mx['S under (6,4,4,2,2), n_X != 0'], mx['S, structure (6, 4, 4, 2, 2)'], mx['S + N, structure (6, 4, 4, 2, 2)']))
t.append("- Largest |S′| and |S′| + |N′| met by structure in these runs: %s." % '; '.join('%s: %d, %d' % (s.replace(' ', ''), mx['S, structure ' + s], mx['S + N, structure ' + s]) for s in H))
t.append("- Remark N18′ (i), (ii) as used (R3): asserted for every multiset; with at most 140 signings at the powers of 5 the largest |N′| met is %d (bound 428) and the largest |S′| + |N′| is %d (bound 606): only bounded." % (mx['N with at most 140 at the powers of 5'], mx['S + N with at most 140 at the powers of 5']))
t.append("- Remark E864″ (b) (R4): |III \\ F_0| above 1224 in %d multisets, each with the 3-split (4,2,2) of X and Y splitting deeper (asserted); the largest |III \\ F_0| met is %d." % (sm['III above 1224 (asserted: X is (4,2,2), Y splits deeper)'], mx['III']))
t.append("- **The three largest sums from below** (`climb864.py` and `climb864b.py` together, the structure of 5 held, Z_525 and for the two last structures also Z_105, the SUM |S′| + |N′| as the aim; starts, exact counts, asserted bound, largest met as sum (|S′|, |N′|)): %s. So the climbs reached at most what was known (604 for (10,2,2,2,2) is the second referee's; my climbs, which have its deal among their starts, met %d), and 662, 660, 658 stay unprobed from near: the largest sums met for these three structures are %d, %d, %d below their bounds." % ('; '.join('%s: %d starts, %d counts, bound %d, largest %d (%d, %d)' % ((s.replace(' ', ''),) + cl[s]) for s in cl), cl['(10, 2, 2, 2, 2)'][3], 662 - max(604, cl['(10, 2, 2, 2, 2)'][3]), 660 - max(cl['(6, 6, 2, 2, 2)'][3], mx['S + N, structure (6, 6, 2, 2, 2)']), 658 - max(cl['(8, 4, 2, 2, 2)'][3], mx['S + N, structure (8, 4, 2, 2, 2)'])))
open('met2.md', 'w').write('\n'.join(t) + '\n'); print(open('met2.md').read())
