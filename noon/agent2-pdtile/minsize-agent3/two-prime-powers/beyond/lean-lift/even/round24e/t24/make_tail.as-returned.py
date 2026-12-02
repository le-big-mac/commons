"""T24: writes part3_tail.md (what the tests reach and do not reach; files) and part0_tests.md (the sentences of part 0 on
the tests and the search) with every count taken from the output files by pattern; a pattern that does not match stops the program."""
import re, os, glob
def get(f, pat, n=1):
    txt = open(f).read(); m = re.search(pat, txt)
    assert m, (f, pat)
    return m.group(1) if n == 1 else m.groups()
rows_n, rows_s = get('a-rows-1.out', r'rows, seed \d+: (\d+) built multisets of twenty-four elements in \d+ seconds, (\d+) first splits met', 2)
famA, famB, fam_s = get('a-fam-1.out', r'families, seed \d+: (\d+) multisets of family A and (\d+) of family B in \d+ seconds, (\d+) first splits met', 3)
fam_ii, fam_iii = get('a-fam-1.out', r'was met: (\d+); rows in which a signing of III outside F_0 was met: (\d+)', 2)
fam_n = get('a-fam-1.out', r'for \(9,9,6\): (\d+) of 34816')
l213i_n, l213i_best = get('a-l213i-1.out', r': (\d+) built multisets of twenty-one elements.*?sum other than \+-3: (\d+) of 65016', 2)
l213i_out = get('a-l213i-1.out', r'outside N with a sum other than \+-3: (\d+) of 2178')
l213i_N = get('a-l213i-1.out', r'largest \|N\(B\)\| met: (\d+) of 62838')
def two(tag, pat):
    out = []
    for f in sorted(glob.glob(tag)): out.append(get(f, pat, 2))
    return out
l213 = two('a-l213-?.out', r': (\d+) built multisets with first split \(21,3\).*?met: (\d+) of 431996')
l195 = two('a-l195-?.out', r': (\d+) built multisets with first split \(19,5\).*?met: (\d+) of 377412')
l996 = two('a-l996-?.out', r': (\d+) multisets with one even and two odd classes.*?for \(9,9,6\): (\d+) of 186268')
rows2 = two('a-rows-?.out', r'rows, seed \d+: (\d+) built multisets of twenty-four elements in \d+ seconds, (\d+) first splits met')
scans = []
for f in sorted(glob.glob('a-scan-*.out')):
    scans.append(get(f, r'scan (\w+) on Z_(\d+) around the best multiset of pairs \((\d+)\): (\d+) multisets in \d+ seconds, every one checked; the largest count (\d+) \(([+-]\d+)\)', 6))
pscans = []
for f in sorted(glob.glob('a-pscan-*.out')):
    pscans.append(get(f, r'scan of whole pairs( in the new digits)? on Z_(\d+) around the best multiset of pairs \((\d+)\): (\d+) multisets in \d+ seconds, every one checked; the largest count (\d+) \(([+-]\d+)\)', 6))
seeds = []
for f in sorted(glob.glob('a-seed-*.out')):
    seeds.append(get(f, r'seed (\d+) on Z_(\d+): climbs.*?: (\d+) multisets in \d+ seconds, every one checked; the largest: Z_\d+: (\d+) bad signings', 4))
named_n = sum(1 for l in open('a-named.out') if l.startswith('   Z_')); l195_built = get('a-exact.out', r'Lemma L195 on Z_9.*?F_0\| = (\d+) = 3')
x15015 = get('a-exact.out', r'the family with 11 and 13 on Z_15015: .*?\|II\| = (\d+),')
tot = lambda xs: sum(int(x[0]) for x in xs); mx = lambda xs: max(int(x[1]) for x in xs)
best_scan = max(int(s[4]) for s in scans + pscans); best_seed = max(int(s[3]) for s in seeds); n_scan = sum(int(s[3]) for s in scans + pscans)
t3 = '''**What the tests reach and do not reach.** (1) *Counted and asserted from the definition:* %d built multisets of twenty-four elements over all %s first splits in the rows test (%d run%s) and %s + %s in the two families (%s first splits; a signing of II outside F_0 and E was met in %s rows, a signing of III outside F_0 in %s); %d named multisets of pairs; %s multisets of twenty-one elements for Lemma L213 (i); %d of twenty-four for L213 (ii), %d for L195, %d (with the climbs) for L996; %d in the scans and %d in the climbs of the row (18,4,2). (2) *No lemma number is met by a count*, except |E| (exact in every row of three even classes), the 30928 of three rows and the 107808 of (18,4,2) (Remark X24), and the piece 101616 of Remark R1842′ (iii). The largest counts: Lemma L213 (i): %s of 65016 (of them %s outside N, of 2178; the largest |N| met %s of 62838); L213 (ii): %d of 431996, and the count a + 2o met exactly with o > 0 in one built case (`a-exact.out`); L195: %d of 377412 (the term 3·48620 of the sub-case "C is (17,1,1)"), and %s in the kind of its top case on one built multiset (`a-exact.out`); L996: %d of 186268 in the climbs and %s on Z_15015 (`a-exact.out`), all with equal sums of the two classes of nine (of 151452); with unequal sums the largest count is %s of 34816 (`a-fam-1.out`): (c) is far from anything counted; the row (18,4,2): 490232 of 495676 (the coordinator's multiset). (3) *The top cases of L213 (ii) and L195* take a number for ALL bad signings of the large class (215998; 57346); my built classes of twenty-one and nineteen elements with another 3-split have far fewer, so these cases are tested only as inequalities with much room. (4) *The rows test* meets few signings of II and III (its multisets are generic); the families meet them in more rows, by construction of one kind each. (5) *The search in the row (18,4,2)* is small: %d multisets in complete scans of two neighbourhoods and %d in climbs; **nothing above 3194388 was found in the row** (the largest count of the scans: %d; of the climbs from W18's class: %d).

**Files** (all in `round24e/t24/`): the table `tables24.py` (output `tables24.out`) and `sens24.py` (`a-sens.out`); the counters `lib24t.py` (T22's `lib22.py`, unchanged), `tlib24.py` (T22's `tlib22.py`), `fast24.py` (`fast24.out`); the tests `tests24.py` (`a-rows-*.out`, `a-named.out`, `a-l213i-1.out`, `a-l213-*.out`, `a-l195-*.out`, `a-l996-*.out`), `tests24b.py` (`a-fam-1.out`), `r1842.py` (`a-r1842-named.out`, `a-scan-*.out`, `a-seed-*.out`), `scanpair.py` (`a-pscan-*.out`), `exact_rows.py` (`a-exact.out`), `guess259.py` (`a-guess.out`); the chains `run_all.sh`, `run_all2.sh` and `run_one.sh` with the times of every run (`*.start`, `*.end`, `*.exit`); the text's parts `part*.md`, `make_part3.py`, `make_tail.py`, `assemble.sh`, `make_final.sh`, `finish.sh`, `apply_after_exact.sh`, `verify_numbers.sh`.
''' % (tot(rows2), rows_s, len(rows2), '' if len(rows2) == 1 else 's', famA, famB, fam_s, fam_ii, fam_iii, named_n, l213i_n, tot(l213), tot(l195), tot(l996), n_scan, sum(int(s[2]) for s in seeds),
       l213i_best, l213i_out, l213i_N, mx(l213), mx(l195), l195_built, mx(l996), x15015, fam_n, n_scan, sum(int(s[2]) for s in seeds), best_scan, best_seed)
assert best_scan <= 3194388 and best_seed <= 3194388, 'the sentence "nothing above 3194388" must be rewritten'
ties = [get(f, r'numbers of multisets: \[\(0, (\d+)\), \((-\d+), ', 2) for f in sorted(glob.glob('a-scan-*.out'))]; pties = [get(f, r'numbers of multisets: \[\(0, (\d+)\)\]') for f in sorted(glob.glob('a-pscan-*.out'))]
t3 = t3.replace('; of the climbs from W18\'s class: %d).' % best_seed, '; of the climbs from W18\'s class: %d). In the scans with one pair broken, %s multisets tie the count and every other move loses %s or more; in the scans of whole pairs in the new digits all %s multisets tie it: one move at a second level of 5 or of 7 gains nothing.' % (best_seed, ' and '.join(t[0] for t in ties), str(min(int(t[1].lstrip('-')) for t in ties)), ' and '.join(pties)))
sd = max(((int(get(f, r'the largest: Z_\d+: (\d+) bad signings')), f) for f in sorted(glob.glob('a-seed-*.out'))))[1]; sS, sIII, sN = get(sd, r"S' (\d+) \(4a.*?III outside F_0 (\d+) .*?\+ N' (\d+) ", 3)
t3 = t3.replace('one move at a second level of 5 or of 7 gains nothing.', 'one move at a second level of 5 or of 7 gains nothing. The best multiset of the climbs has S′ = %s, III \\ F_0 = %s (not the 101616 that W18\'s class allows with constant small classes) and N′ = %s.' % (sS, sIII, sN))
open('part3_tail.md', 'w').write(t3)
t0 = '''*The tests* (part 3): every count is exact and from the definition (all signings, every divisor of the modulus); no assertion failed in any run. The lemma numbers are not met; the largest counts: L213 (i) %s of 65016; L213 (ii) %d of 431996; L195 %d of 377412; L996 %s of 186268; the row (18,4,2) 490232 of 495676. *The search asked for* (the nearest closed row, (18,4,2), with single elements and a second level of 5 and of 7): complete scans of two neighbourhoods of the best multiset of pairs (one pair broken into two single elements, one of them moved in one digit, on Z_42525 and Z_59535; a whole pair moved in the second digit of 5 on Z_42525 or of 7 on Z_59535) and climbs from W18's class of eighteen with |Z(C)| = 8468 found **nothing above 3194388** (490232 outside "sum 0"). *What I am least sure of:* part 6; first Lemma L996, because it is short and closes what the map thought hard, then Remark R1842′ (iii).''' % (l213i_best, mx(l213), mx(l195), max(mx(l996), int(x15015)))
open('part0_tests.md', 'w').write(t0)
print('part3_tail.md and part0_tests.md written')
