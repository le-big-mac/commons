# Role R, revision after the two referees' reports: builds result.md from result.as-returned.md (read only) by
# replacements that are each asserted to match once, and by new parts whose numbers are read from the output files
# of this folder; quotations are cut from their files by search (line breaks taken out) and asserted to stand there.
import re, os, datetime, hashlib

E = '/home/agent3/lean/lift-check/even/'
def flat(p):
    return ' '.join(open(p, encoding='utf-8').read().split('\n'))
def must(text, q, name):
    assert q in text, (name, q[:70])
    return q

t24 = flat(E + 'round24e/t24/result.final.md'); t18 = flat(E + 'round19/t18/result.final.md')
t20 = flat(E + 'round20/t20/result.final.md'); t22 = flat(E + 'round22/t22/result.final.md')
q2 = flat(E + 'quarter/two/result.md'); r1 = flat(E + 'root/one/result.md'); r3 = flat(E + 'root/three/result.md')
plan = flat(E + 'below/plan/plan-below.md'); msg = flat(E + 'below/message-r-after-referees.txt')
ra = flat(E + 'below/report-referee-ra.md'); rb = flat(E + 'below/report-referee-rb.md')

# the referees' words, as the coordinator's message gives them, each asserted in the message and in its report
RA1 = 'The text stands in my part: the Facts, Statements 1, 2, 3 and Remark O7 are proved as written, given what their "Given" lines name.'
RA2 = "I followed each proof line by line against T24's, Q2's, R3's and R1's, found no step that fails, and every number I recomputed agrees."
RB1 = 'In my part the text stands as proved, given what its "Given" lines name.'
RB2 = "On 19872 multisets of 5 to 23 elements, counted from the definition by a program of my own (every signing, every divisor), no bound was exceeded and no inclusion or equality failed; my recomputation gives the text's numbers for the odd rows, for os and for U(m) to the unit."
for q in (RA1, RA2): must(msg, q, 'message'); must(ra, q, 'ra')
for q in (RB1, RB2): must(msg, q, 'message'); must(rb, q, 'rb')

Q_T24_24 = must(t24, 'Let B have twenty-four elements.', 'T24')
Q_T24_COVER = must(t24, '(Twenty-four is even, so a 3-split has no class of odd size or two of them: every first split falls under one of (R1) to (R6).)', 'T24')
Q_T24_EVERY = must(t24, 'The proofs do not use the number of elements, except in the names of the splits in (R1) and in this sentence; so the cover of (R0) and (R4)', 'T24')
Q_T24_OS21 = must(t24, 'os(21) = 248462 (trivial; it enters only PP(21,3), in whose place the table takes Lemma L213)', 'T24')
Q_T24_F = must(t24, 'at most f(T, o, T′, o′) = T·T′ − (T − o)·(T′ − o′)/2 pairs lie outside F_0, and f increases with each of the four', 'T24')
Q_T24_34 = must(t24, 'or in II, and then it has sum ±3 or is given by one of the at most 34 signings of N′ of fourteen elements', 'T24')
Q_T24_Q = must(t24, 'Two complex numbers z_1, z_2 of modulus 1 with the sum u ≠ 0 have the product u/ū', 'T24')
Q_T24_84 = must(t24, '(8.4): a bad signing of four elements has sum 0', 'T24')
Q_T24_L213 = must(t24, '(i) A multiset of twenty-one elements with 3-split (19,1,1) has at most 62838 + 2178 = **65016** bad signings with a sum other than ±3.', 'T24')
Q_T24_B24 = must(t24, '3206110/16777216 ≤ β(24) ≤ 3261692/16777216', 'T24')
Q_T18 = must(t18, 'A multiset of fifteen elements has at most 4384 bad signings with a sum other than ±3; at most 1236 if its 3-split is (13,1,1).', 'T18')
Q_T20 = must(t20, '(i) A multiset of seventeen elements with 3-split (15,1,1) has at most 4448 + 136 = 4584 bad signings with a sum other than ±3.', 'T20')
Q_T22 = must(t22, '(i) A multiset of nineteen elements with 3-split (17,1,1) has at most 16668 + 544 = 17212 bad signings with a sum other than ±3.', 'T22')
Q_Q2_L3 = must(q2, '**Lemma 3 (Sperner 1928; Erdős 1945 for real numbers; used for complex numbers).**', 'Q2')
Q_Q2_L5 = must(q2, 'N_k ≥ N_(k−1) + p − 1 if level k is live (the count of `sign-four-result.md`, Lemma L (4))', 'Q2')
Q_Q2_REF = must(q2, 'a fresh referee, briefed by the author of the brief; it read this file as it stood before this section', 'Q2')
Q_R1_REF = must(r1, 'since then this one referee has read the text', 'R1')
Q_R3_REF = must(r3, 'It required six changes of wording; none touches a statement, a proof or a number of Theorems 1, 1′, H or of Corollaries 2 to 4.', 'R3')
Q_PLAN_B24 = must(plan, 'b(24) = 3206110 on paper by sections 46, 47', 'plan')

# ---- numbers from the outputs ----
dp = open('dpairs_r.out', encoding='utf-8').read()
m1 = re.findall(r'each class of at least (\d): (\d+) rows \((\d+) of three even classes, (\d+) of three odd classes\); rule D makes the bound for S\' smaller in (\d+)', dp)
assert m1 == [('2', '84', '53', '31', '0'), ('1', '120', '53', '67', '0')], m1
m2 = re.findall(r'each class of at least (\d): (\d+) rows, of (\d+) to (\d+) elements; delta below every t in (\d+); the bound for S\' smaller in (\d+)', dp)
assert m2 == [('2', '161', '6', '36', '7', '3'), ('1', '203', '3', '36', '7', '3')], m2
chg = re.findall(r'CHANGED: \((\d+), (\d+), (\d+)\) \((\d+) elements; pairs [\d, ]+\): S\' at most (\d+) without rule D, (\d+) with it', dp)
assert chg[:3] == chg[3:] and [c[:3] for c in chg[:3]] == [('11', '11', '11'), ('13', '11', '11'), ('12', '12', '12')]
CH = {tuple(c[:3]): (c[4], c[5]) for c in chg[:3]}
assert CH[('11', '11', '11')] == ('41251562', '28179404') and CH[('13', '11', '11')] == ('155267816', '105792272') and CH[('12', '12', '12')] == ('535425536', '212413504')
below = re.findall(r'delta < min t: \((\d+), (\d+), (\d+)\)', dp)[:7]
BELOW = ', '.join('(' + ','.join(b) + ')' for b in below)
room = re.search(r'left for N\'\(B\) below 2\^36/6: (\d+) without rule D \(([\d.]+) of C\(36,18\)\), (\d+) with it \(([\d.]+) of C\(36,18\)\)', dp)
assert room.group(1) == '120812382' and room.group(3) == '443824414'
rat = re.search(r'smallest and largest ratio for m = 7, ..., 23: ([\d.]+), ([\d.]+)', dp)
assert rat.group(1) == '1.250' and rat.group(2) == '1.497'

e24 = open('even24_r.out', encoding='utf-8').read()
assert "T24's table: 61 rows read; first splits of 24 by my listing: 61; the same set: True" in e24
assert 'rows equal to the table in all five columns (equal sums, II other, III, N\', row): 61 of 61' in e24 and 'DIFFERENT' not in e24
assert "rows of one even and two odd classes: 25; (R6'') smaller than (R6) in 6" in e24 and 'rule D changes 0 rows of 24' in e24
six = re.findall(r"\((\d+), (\d+), (\d+)\): II (\d+) by \(R6\), (\d+) by \(R6''\); the row with \(R6''\): (\d+)", e24)
assert len(six) == 6
SIX = '; '.join(f"({a},{b},{c}): {v} for {u}, the row {w}" for a, b, c, u, v, w in six)
assert 'odd numbers among b(1..23): [] ; among NP: [] ; among NU (odd r): [] ; among os: []' in e24

es = open('even-summary.out', encoding='utf-8').read().split('\n')
ENMS = re.search(r'multisets in all: (\d+)', es[1]).group(1); EKINDS = es[2].replace('rows by rule: ', '')
erow = {}
for l in es[4:]:
    if ' | ' in l:
        p = l.split(' | '); erow[p[0]] = p[1:]
assert all(r[3] == '0' for r in erow.values()) and len(erow) > 40
def tr(name, label):
    r = erow[name]; return f"| {label} | {r[0]} | {r[1]} | {r[2]} |"
esel = [
 ("(R0): Bad outside F0 = N' + (II outside F0) + (III outside F0)", "(R0), as an equality of sets"),
 ("(R1), no split: II and III empty", "(R1), row (m): II = III = ∅"),
 ("(R1), (m-1,1): II and III empty", "(R1), row (m − 1, 1): II = III = ∅"),
 ("(R1), two classes: II inside N(B)", "(R1), two classes: II ⊂ N(B)"),
 ("(R2), two even classes: III outside F0, table numbers", "(R2), two even classes"),
 ("(R2), two even classes: III outside F0, own numbers", "(R2), two even classes, own numbers"),
 ("(R2), three even classes: III outside F0, table numbers", "(R2), three even classes"),
 ("(R2), three even classes: III outside F0, own numbers", "(R2), three even classes, own numbers"),
 ("(R3), two odd classes: III outside F0, table numbers (PP)", "(R3), PP with b and os of T24's \"Given\""),
 ("(R3), two odd classes: III outside F0, own numbers", "(R3), f with the classes' own numbers"),
 ("(R4): E inside II", "(R4): E ⊂ II"),
 ("(R4): the number of E is the sum over s other than 0 of the products of binomials", "(R4): the number of E by the formula"),
 ("(R4): S_C against u_C (table numbers), per class", "(R4): S_C against u_C, per class"),
 ("(R4), (R4'): S_C + D against t_C (table numbers), per class", "(R4), (R4′): S_C ∪ D against t_C, per class"),
 ("(R4), (R4'): S' against its bound without rule D (table numbers)", "(R4), (R4′): S′ against its bound"),
 ("(R4), (R4') with rule D (D3): S' (table numbers)", "(D3): S′ with rule D"),
 ("rule D: D against delta (table numbers), three even classes", "rule D, three even classes"),
 ("(R5): II, table numbers", "(R5): II"),
 ("(R5): II, own numbers", "(R5): II, own numbers"),
 ("(R5): III empty", "(R5): III = ∅"),
 ("(R6) (a): no signing of II is bad at 3^j0", "(R6″) (a)"),
 ("(R6'') (b): II with equal sums of Y, Z (table numbers)", "(R6″) (b)"),
 ("(R6'') (c): II with unequal sums of Y, Z (table numbers)", "(R6″) (c)"),
 ("(R6''): II (table numbers)", "(R6″): II"),
 ("(R6): II (table numbers)", "(R6): II"),
 ("(R6): II (own numbers)", "(R6): II, own numbers"),
 ("(R6): III outside F0, table numbers", "(R6): III outside F_0"),
 ("(R6): III outside F0, own numbers", "(R6): III outside F_0, own numbers"),
 ("N'(B) against NP(m) (the table number)", "N′(B) against NP(m)"),
 ("the whole row: Bad outside F0 against NP(m) + E + II + III, by (R0) to (R6) with (R4')", "the whole row by (R0) to (R6) with (R4′)"),
 ("the whole row: the same with (R6'') and rule D beside them", "the whole row with (R6″) and rule D beside them"),
]
ETABLE = "| check | cases | cases with a signing | largest count / bound |\n|---|---|---|---|\n" + "\n".join(tr(a, b) for a, b in esel)

r17 = open('rb17_r.out', encoding='utf-8').read().split('\n')
assert r17[0].startswith('(7,5,5): cosets 15k; 1 + 21k; 2 + 21k: 17 elements; signings of D: 4; delta with the numbers of T24\'s "Given": 256; with the multiset\'s own numbers: 192;') and all('violations of any check: 0' in l for l in r17 if l)
assert 'signings of D: 12; delta with the numbers of T24\'s "Given": 1024' in r17[2] and 'signings of D: 12' in r17[3]
f4 = open('four_r.out', encoding='utf-8').read()
f4l = re.findall(r'Z_(\d+): (\d+) multisets of four elements containing 0; bad signings in all: (\d+); multisets with a bad signing of a sum other than 0: (\d+)', f4)
assert len(f4l) == 11 and all(x[3] == '0' for x in f4l)
F4MOD = ', '.join('Z_' + x[0] for x in f4l); F4N = sum(int(x[1]) for x in f4l)

first_rev = datetime.datetime.fromtimestamp(os.path.getmtime('rules4_r.py'), datetime.timezone.utc).strftime('%H:%M UTC on %Y-%m-%d')
now = datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M UTC on %Y-%m-%d')

assert "rows by rule: [('(R1)', 2), ('(R1), (R2)', 6), ('(R1), (R3)', 5), (\"(R4), (R4'), (R2)\", 12), ('(R5)', 11), ('(R6)', 25)]" in e24
assert "E = 1258035376; III outside F_0 by (R2) = 463837528;" in dp and "C(36,18) = 9075135300; floor(2^36/6) = 11453246122" in dp
must(rb, 'my 40 multisets of 23 have N(B) empty', 'rb'); must(ra, '203 rows; δ < min t in 7; bound changes in 3', 'ra')
from rules_r import sp_parts, NPt
for (x, y, z) in ((10, 10, 10), (12, 10, 10), (12, 12, 10), (14, 10, 10)):
    tX, tY, tZ, uX, uY, uZ, dl = sp_parts(NPt(x + y), NPt(x + z), NPt(y + z), x, y, z)
    assert dl < min(tX, tY, tZ) and min(tX + uY + uZ, tY + uX + uZ, tZ + uX + uY) <= uX + uY + uZ + dl
def fr(name): return erow[name][2].replace(' / ', ' of ')
# ---- the text as returned, and the replacements ----
d = open('result.as-returned.md', encoding='utf-8').read()
def rep(old, new):
    global d
    assert d.count(old) == 1, ('not once', d.count(old), old[:80])
    d = d.replace(old, new)
def line_rep(start, new):
    global d
    ls = d.split('\n'); hit = [i for i, l in enumerate(ls) if l.startswith(start)]
    assert len(hit) == 1, (start, len(hit))
    ls[hit[0]] = new; d = '\n'.join(ls)
def insert_before(anchor, new):
    global d
    assert d.count(anchor) == 1, ('anchor', anchor[:60], d.count(anchor))
    d = d.replace(anchor, new + anchor)

# title and first sentence
rep('# Rule D, the rules for an odd number of elements, and odd sizes at divisors prime to 3 (role R of the round "below")',
    '# Rule D, the rules for an odd number of elements, odd sizes at divisors prime to 3, and the Rules for every even number of elements (role R of the round "below"; revised after two referees)')
line_rep('**This text proves three statements',
    '**This text proves four statements, on paper, given the statements of earlier texts that each "Given" line names, and tests them by exact counts: (1) rule D, a second count for the signings of II with three different class sums, beside (R4), for every number of elements; (2) the rules for a multiset of an odd number of elements, by its first split, with a rule for os; (3) a bound U(m) for |N(B)|, m odd, as a sum over the patterns prime to 3, with the finding that of the plan\'s two terms the second is never the smaller; (4) the Rules (R0) to (R6) with (R4′) and (R6″) for every even number of elements, in T24\'s forms, which at twenty-four elements give T24\'s table row by row. Two referees have read Statements 1 to 3 as returned, a part each, and found no gap; Statement 4, Remark F4 and everything else added at this revision have been read by nobody. It proves no bound for β(m) for any m ≥ 25, forms no table beyond twenty-four elements, and proves nothing about N′ of an even number of elements beyond one remark.**')

# part 0
insert_before('*What is proved* (part 2 has the statements',
    f'*Revised after the reports of two referees.* Part 9 lists every change; the copy as the referees read it is `result.as-returned.md`, the differences are `result.changes-after-referees.diff`. **Readings so far:** two referees, fresh instances, each briefed to assume that the text is wrong, have read the text as returned, a part each. Referee ra (the proofs, against the texts that they follow and take), in its words: "{RA1}" "{RA2}" Referee rb (counts of its own, the bounds for 5 to 23 elements again, rule D against (R4), what the table needs), in its words: "{RB1}" "{RB2}" Their reports are `../report-referee-ra.md` and `../report-referee-rb.md`. What they required: one clause that was false (both, each alone: where rule D matters), a "Given" line, credits and wording; and both said that the Rules for an even number of elements stand in no text as statements for every number. All required changes are made (part 9). **No statement of the text as returned has changed, and no number of a numbered statement.** **Added at this revision, and read by nobody:** Statement 4 with its proof and tests (asked for by the coordinator on the word of both referees); Remark F4 (referee ra\'s argument for the fact on four elements, written out and checked by me); the rows in which rule D makes a bound smaller; the count of referee rb\'s kind of multiset of seventeen elements; and every changed sentence.\n\n')
rep('For the rows of three classes of one parity with at most 24 elements rule D makes no number smaller (0 of 84 rows change, `oddrows_r.out`): it matters only where the pairs of classes have 26 elements or more.',
    f'For the rows of three classes of one parity with at most 24 elements in all rule D makes no number smaller (0 of 84 rows with each class of at least two, `oddrows_r.out`; 0 of 120 with classes of one element, `dpairs_r.out`). It does make numbers smaller in rows whose pairs of classes all have at most 24 elements: with the numbers of T24\'s "Given" alone (161 such rows with each class of at least two, of 6 to 36 elements; `dpairs_r.out`) the bound for S′ falls from 41251562 to 28179404 in the row (11,11,11), from 155267816 to 105792272 in (13,11,11) and from 535425536 to 212413504 in (12,12,12), and in none of the 158 others; δ is below all of t_X, t_Y, t_Z in seven of the 161: {BELOW}. (Changed after the reports, the first change of both referees: as returned the sentence ended "it matters only where the pairs of classes have 26 elements or more", which is false; it was drawn from the 84 rows and not computed. The three rows and their numbers are the two referees\', each alone; my program now gives the same.) *For the table:* in the row (12,12,12) of thirty-six elements these numbers leave {room.group(1)} for N′(B) below 2^36/6 without rule D and {room.group(3)} with it ({room.group(2)} and {room.group(4)} of C(36,18); referee rb\'s evaluation, its own and read by nobody, formed again by `dpairs_r.py` with the same result): that row needs rule D unless NP(36) is at most {room.group(1)}.')
rep('U(m) ≥ NU(m) of the texts for m ≤ 23.',
    'U(m) ≥ NU(m) of the texts for m ≤ 23: U(m) is 1.25 to 1.50 times NU(m) for m = 7, …, 23 (330946 against 240278 at 23) and equal to it at 5, and a table takes U(25), …, U(37) with that slack (added after referee rb\'s report, its change 5; the ratios are in `dpairs_r.out`).')
rep('in the rule for os, the rows (a, c, 1) with a, c odd may take the (R5) number without E (the plan\'s program takes the smaller of S′ and the whole (R5) number there; both are right);',
    'in the rule for os, the rows (a, c, 1) with a, c odd may take the (R5) number without E (the plan\'s program takes the smaller of S′ and the whole (R5) number there; both are right; for c = 1 the clause stands in four earlier texts: part 7);')
insert_before('*Where I departed from the plan* (part 5):',
    f'5. **The Rules for every even number of elements** (Statement 4; new at this revision, read by nobody): (R0), (R1), (R2), (R3), (R4), (R4′), (R5), (R6), (R6″) for every even m, in T24\'s forms with the halves rounded down, each with what it counts and which numbers of the classes it takes; the cover (every first split of an even number falls under one of them); which numbers each rule halves; and what the odd classes of an even row take for os. (R1), (R4), (R4′), (R5) and the II part of (R6), (R6″) are given by proofs that this text had ((P2), (D3), the proofs of (O5) and (O4)); (R0), (R2), (R3) and the III part of (R6) are proved in full, after T24\'s part 2. At twenty-four elements, with the numbers of T24\'s "Given", Statement 4 gives T24\'s printed table in all five columns of all 61 rows (`even24_r.out`).\n6. **Remark F4** (the fact on four elements that Remark O7 took at second hand; referee ra\'s argument, written out here; read by nobody but its referee and me): a signing of four elements that is bad at an odd d has sum 0.\n\n')
rep('for m = 15, 17, 19 it gives numbers below the os(r) of the texts\' lists (3722, 13756, 51456 against 4384, 15344, 57346), which is no contradiction: those three are the texts\' table numbers',
    'it is coarser than the texts\' lists for m = 5, …, 13 (6, 24, 82, 284, 1018 against 2, 8, 30, 124, 626; with Remark O7 2, 18, 74, 268, 954: equal at 5, coarser from 7 to 13) and finer for m = 15, …, 21 (3722, 13756, 51456, 193890 against 4384, 15344, 57346 and T24\'s os(21) = 248462, "trivial" there); a table takes the smaller for each size (changed after referee rb\'s report, its change 3: as returned only the three finer numbers were told). The finer numbers are no contradiction: those for 15, 17, 19 stand against the texts\' table numbers')
line_rep('*Tests* (part 4):', [l for l in d.split('\n') if l.startswith('*Tests* (part 4):')][0] +
    f' *Added after the reports:* Statement 4 on {ENMS} multisets of 8 to 22 elements (even numbers only), every signing and every divisor: no bound exceeded, every rule met with a signing ((R2) in {erow["(R2), two even classes: III outside F0, table numbers"][1]} and {erow["(R2), three even classes: III outside F0, table numbers"][1]} multisets, (R3) in {erow["(R3), two odd classes: III outside F0, table numbers (PP)"][1]}, the III part of (R6) in {erow["(R6): III outside F0, table numbers"][1]}); at twenty-four it gives T24\'s table, 61 rows of 61. Referee rb\'s kind of multiset of seventeen elements has 4 signings of D against δ = 256 by my count too. Remark F4: no exception among {F4N} multisets of four elements on eleven moduli.')
line_rep('*Not proved:*',
    '*Not proved:* any bound for β(m), m ≥ 25; any number NP(r) for r ≥ 26 (the other role\'s); the numbers b(r), os(r) for odd r ≥ 25 are not formed here (Statement 2 says what they take; referee rb formed them for 25, its own, for the table\'s author); that any bound here is attained beyond the equalities that the tests met; R3\'s and R1\'s lemmas and Q2\'s Lemmas 1, 3, 5 are quoted, not proved again. (8.4) is proved now (Remark F4). *Numbered hypotheses:* none.')
line_rep('*Times* (by command):',
    f'*Times* (by command): my first file is stamped 19:38 UTC on 2026-12-02; the text as returned was put together at 20:13 UTC on 2026-12-02 (its own line); revised after the two reports from {first_rev} (the stamp of the first file of the revision) and put together again at {now}.')

# part 1
rep('I do not use O(r), c_h, "decoration" or K_same.',
    '**O(r)** (T24, Statement 1; used in Statement 4 only): a number such that every multiset of r elements has at most O(r) bad signings outside its F_0; for even r, b(r) − Z(r) is one (every signing of sum 0 is bad, at 1), and for odd r O(r) is a b(r). **PP(a, c)** is defined in Statement 4. I do not use c_h, "decoration" or K_same.')

# part 2: Statement 2's "Given", the sentences after it, Remark O7, Remark F4, Statement 3, Statement 4
rep('*Given: the Facts; the fact that a single element has no bad signing.* Let m be odd and B',
    '*Given: the Facts; Statement 1 ((D2), (D3), with |S_A| ≤ u_A and |S_C ∪ D| ≤ t_C as proved there); the fact that a single element has no bad signing. (Statement 1 was missing here as returned: referee ra\'s change 2; (O3) rests on it.)* Let m be odd and B')
rep('Every first split of an odd number of elements falls under one of (O1) to (O5): the number of classes of odd size is one or three.',
    'Every first split of an odd number of elements falls under one of (O1) to (O5): the number of classes of odd size is one or three.\n\n*Two sentences added after referee rb\'s report (its change 6, offered).* The proofs of (O4) (a) to (c), (R6), (R6″) and of (O5) use nothing of the parity of m, and of the parities of the classes only that the sum of X has a parity other than those of Y and Z; for an even number of elements they are (R6), (R6″) and (R5) of Statement 4, which says so in its proof. *What the rows take of the classes:* NU(m); b(r) for r ≤ m − 2; NP(r) for even r ≤ m − 1 (the pairs of two odd classes, and a + 1, c + 1 in (a, c, 1) with a, c odd); NU(r) for odd r ≤ m − 2 (x + y, x + z in (O4), and a + 1, c + 1 in (a, c, 1) with a, c even). So for m = 25 they take, beyond the numbers of T24\'s "Given", only NU(25); from m = 27 on also b(24), …, b(m − 2), NP(26), …, NP(m − 1) and NU(25), …, NU(m − 2), which this text does not give except NU through Statement 3 (read off the formulas of Statement 2; referee rb\'s point 4 has the same list).')
rep('a bad signing of four elements has sum 0 (N1\'s (8.4) as T24 quotes it; not proved here).*',
    'a bad signing of four elements has sum 0 (Remark F4 below; it is N1\'s (8.4) as T24 quotes it; as returned it was taken from that quotation and not proved).*')
insert_before('**Statement 3 (an odd number of elements at divisors prime to 3).**',
    '**Remark F4 (four elements). ADDED AFTER THE REPORTS: referee ra\'s argument (its part "What is missing among what the statements rest on"), by its report its own and unread; written out and checked line by line by me; read by nobody but its referee and me.** *Given: nothing but the definitions.* A signing of four elements of Z_n, n odd, that is bad at some d | n has sum 0; more exactly, its four terms ε(b)·ζ^b cancel in two pairs, and the two elements of each pair have opposite signs. (The statement is N1\'s (8.4), in T24\'s words "' + Q_T24_84 + '"; N1 is not among the texts I was given, so I cannot say whether this is its proof. The step that two numbers of absolute value 1 are given by their sum stands in T24\'s proof of Remark R1842′ (iii), for T14\'s Fact Q, which T24 proves from (8.4): "' + Q_T24_Q + '". I searched T24, O21, T21, T23, O23, T18, T20, T22, R1, R3, Q2 and the plan for the stems "rhombus", "cancel in two pairs", "in two pairs", line breaks taken out, and found none.)\n\n')
rep('(All are statements of refereed texts; part 6 says which of their proofs I read; I did not prove them again.)*',
    '(All are statements of refereed texts, each read by one referee by its own last part; part 6 says which of their proofs I read and quotes what stands behind them: Sperner\'s theorem in Q2\'s Lemma 3, and the count of occupied classes in Q2\'s Lemma 5; I did not prove them again. The last clause added after referee ra\'s report, its part on what is missing.)*')
rep('(For m ≤ 23 these are not below the numbers NU(m) of T24\'s "Given".)',
    '(For m ≤ 23 these are not below the numbers NU(m) of T24\'s "Given": U(m) is 1.25 to 1.50 times NU(m) for m = 7, …, 23 (330946 against 240278 at 23), and equal to it at 5. Added after referee rb\'s report, its change 5.)')

S4 = f'''**Statement 4 (the Rules for an even number of elements). ADDED AFTER THE REPORTS, at the coordinator's request on the word of both referees (ra's change 4, rb's point 4); read by nobody.** *Given: the Facts with (P2), (P3), (P4); Statement 1 ((D3) with its proof, for (R4), (R4′)); the proofs of (O1), (O4) and (O5) in the proof of Statement 2, which use nothing of the parity of m; the fact that a single element has no bad signing; for the last clause T24's table and the numbers of its "Given".* (T24's Statement 1 begins "{Q_T24_24}" and says "{Q_T24_EVERY} … holds for every number of elements"; this statement is the same rules for every even number, with the halves rounded down.) Let m be even and B a multiset of m elements of Z_n. For a class size r let NP(r), NU(r), b(r), O(r) be numbers as in part 1, and for odd r let os(r) ≤ O(r) be a number such that every multiset of r elements has at most os(r) bad signings with a sum other than ±3. Put **PP(a, c) := ⌊O(a)·O(c) − (O(a) − os(a))·(O(c) − os(c))/2⌋** for odd a, c. Then:
- (R0) Bad(B) \\ F_0 = N′(B) ∪ (II \\ F_0) ∪ (III \\ F_0). So B has at most NP(m) + |II \\ (F_0 ∪ N′(B))| + |III \\ F_0| bad signings outside F_0. *Takes:* NP(m).
- (R1) 3-split (m) or (m − 1, 1): II = III = ∅. Two classes: II ⊂ N(B), so II \\ F_0 ⊂ N′(B). *Takes:* nothing.
- (R2) All classes (two or three) of even sizes r_t: |III \\ F_0| ≤ ∏_t (Z(r_t) + O(r_t)) − ∏_t Z(r_t). *Takes:* O(r_t).
- (R3) Two classes of odd sizes a, c: |III \\ F_0| ≤ PP(a, c). *Takes:* O and os of the two classes.
- (R4), (R4′) Three classes X, Y, Z of even sizes x, y, z: II \\ F_0 lies in E ∪ S′, where E = "the three class sums are equal and not 0" lies in II, |E| = Σ over the even s ≠ 0 of C(x, (x+s)/2)·C(y, (y+s)/2)·C(z, (z+s)/2), and S′ is the set of the signings of II outside F_0 whose three sums are not all equal; with t_X = ⌊NP(x+y)·NP(x+z)/2⌋, u_X = min(t_X, NP(x+y)·M(z), NP(x+z)·M(y)) (and t_Y, u_Y, t_Z, u_Z alike): |S′| ≤ min(t_X + t_Y + t_Z, u_X + u_Y + u_Z + min(t_X, t_Y, t_Z)), and (R4′) |S′| ≤ min over the class C of (t_C + u_A + u_B), A and B the two other classes. Beside them rule D ((D3) of Statement 1): |S′| ≤ u_X + u_Y + u_Z + δ. *Takes:* NP of the three pair sizes.
- (R5) 3-split (a, c, 1) (one of a, c is odd; (m − 2, 1, 1) included): III = ∅ and |II| ≤ 2·⌊NU(a+1)/2⌋·⌊NU(c+1)/2⌋. *Takes:* NU(a+1), NU(c+1), one of an even size (Z + NP) and one of an odd size.
- (R6) One class X of even size x and two classes Y, Z of odd sizes y, z: |II| ≤ min over the two orders of (Y, Z) of NU(x+y)·min(⌊NU(x+z)/2⌋, M(z) + ⌊NP(y+z)/2⌋, 2^z); |III \\ F_0| ≤ Z(x)·PP(y, z) + O(x)·O(y)·O(z). *Takes:* NU(x+y), NU(x+z), NP(y+z); O(x); O and os of Y and Z.
- (R6″) In the same rows: (a) no signing of II is bad at 3^(j_0); (b) |II_=| ≤ min(NU(x+y)·M(z), NU(x+z)·M(y)); (c) |II_≠| ≤ NP(y+z)·2^x; so |II| ≤ min(NU(x+y)·M(z), NU(x+z)·M(y)) + NP(y+z)·2^x. *Takes:* the same three numbers as (R6).
- (Cover) Every first split of an even number of elements falls under these rules: (m) and (m − 1, 1) under (R1); two classes of even sizes under (R1) and (R2); two classes of odd sizes, each of at least three elements, under (R1) and (R3); three classes of even sizes under (R4), (R4′) and (R2); three classes of which one has one element under (R5); one class of even size and two of odd sizes, each of at least three elements, under (R6), (R6″). (None or two of the classes have odd sizes.)
- (Rows) So the number of bad signings outside F_0 is at most: NP(m) for (m) and (m − 1, 1); NP(m) + (R2), or NP(m) + PP(a, c), for two classes; NP(m) + |E| + (the bound for S′) + (R2) for three even classes; NP(m) + (R5); NP(m) + min((R6), (R6″)) + Z(x)·PP(y, z) + O(x)·O(y)·O(z).
- (os) *What the odd classes of an even row take.* In (R3) and in the III part of (R6) every class of odd size r enters with a pair (O(r), os(r)), os(r) ≤ O(r) (if a given os(r) is larger, O(r) takes its place). Any two such bounds serve: the numbers of T24's "Given" for r ≤ 21, or, for any r, the largest row's number of Statement 2 for O(r) and the largest number of (O6), with Remark O7, for os(r); the smaller for each size. (T24's Remark OS′ goes further, by the first split of the class: "{Q_T24_F}"; with the numbers of Statement 2 that is the pair (row's number, (O6) number) of each first split, which referee rb points out; it is not part of this statement.)
- (Halves) The rules take halves of: the product (O(a) − os(a))·(O(c) − os(c)) in PP, so in (R3) and in the III part of (R6); the products NP(x+y)·NP(x+z), NP(x+y)·NP(y+z), NP(x+z)·NP(y+z) in t_X, t_Y, t_Z, so in (R4), (R4′); NU(a+1) and NU(c+1) in (R5); NU(x+z), NU(x+y) and NP(y+z) in (R6). (R0), (R1), (R2), (R6″) and rule D take no half. Each half bounds a whole number of signings, so it is rounded down where it is not whole, as written above. T24 writes the halves without rounding; all numbers of its "Given" (b, NP, NU, os) are even (`even24_r.out`), so there the halves are whole. A table that takes other numbers (a U(m) of Statement 3, an NP(r) of another text) rounds down as here; and since |N(A)| and |N′(A)| are even ((H)), an odd NU(r) or NP(r) may also be lowered by one.
- (At twenty-four) With the numbers of T24's "Given" (b(r) for r ≤ 23, NP(r), NU(r), os(r) with os(21) = 248462) and (R0) to (R6) with (R4′), the columns "equal sums", "II other", "III", "N′" and "row" of T24's table are |E|, the bound for S′ or (R5) or (R6), the bound for III \\ F_0, NP(24) and their sum, in every one of its 61 rows (by program, part 4); (R6″) is smaller than (R6) in six of the twenty-five rows of its kind, with the numbers of T24's Statement 5; rule D changes no row of twenty-four.

'''
insert_before('## 3. The proofs', S4)

# part 3: proofs
PF4 = '''**Proof of Remark F4** (referee ra's argument, in my words; the middle step is the one of T24's proof quoted in the remark). Let ε be bad at d, ζ of order d, and z_i = ε(b_i)·ζ^(b_i) for the four elements: four numbers of absolute value 1 with z_1 + z_2 + z_3 + z_4 = 0. Put w = z_1 + z_2 = −z_3 − z_4. If w = 0, then z_1 = −z_2 and z_3 = −z_4. If w ≠ 0: for two numbers z, z′ of absolute value 1 with z + z′ = w the conjugates are 1/z and 1/z′, so w̄ = (z + z′)/(z·z′) and z·z′ = w/w̄; so z, z′ are the two roots of X² − w·X + w/w̄, which w alone gives. Both {z_1, z_2} and {−z_3, −z_4} are such pairs, so they are equal as multisets: z_1 = −z_3 and z_2 = −z_4, or z_1 = −z_4 and z_2 = −z_3. In every case the four terms cancel in two pairs z_i = −z_j. For such a pair ε(b_i)·ζ^(b_i) = −ε(b_j)·ζ^(b_j), so ζ^(b_i − b_j) = −ε(b_i)·ε(b_j); a power of a root of odd order is not −1; so ε(b_i)·ε(b_j) = −1: the two signs are opposite. Two pairs of opposite signs: the sum of the four signs is 0. ∎ (Counted: part 4.)

'''
insert_before('**Proof of Statement 3.**', PF4)
PS4 = f'''**Proof of Statement 4.** (T24's proof of the Rules in its part 2 and its proof of Lemma L996, gone through line by line. "Twenty-four" stands there in the names (24) and (23,1) of (R1) and in the sentence "{Q_T24_COVER}"; no step of a proof uses the number. Where a step uses a parity it is said at the rule. For each rule: which proof of this text gives it, or the proof in full.)

(R0) (T) gives Bad(B) = N(B) ∪ II ∪ III; take F_0 out of both sides; N(B) \\ F_0 = N′(B) by definition. (T24: "(R0) is Lemma T".) No parity and no number of elements is used; for odd m it is the first line of Statement 2. The count: the three sets cover Bad(B) \\ F_0 and |N′(B)| ≤ NP(m).

(R1) Without a split II = III = ∅ by definition. (m − 1, 1): the proof of (O1). Two classes: (P2). None uses a parity.

(R2) (In full, after T24.) Let all classes C_t have even sizes r_t, and let ε ∈ III \\ F_0 be bad at d, v_3(d) > j_0. By (T>) every part ε|C_t is a bad signing of C_t, and ε is given by its parts ((P3)). The sum of ε is the sum of the sums of its parts and is not 0, so not all parts have sum 0. Every signing of C_t of sum 0 is bad (at 1), so C_t has exactly Z(r_t) bad signings of sum 0 (here the even size is used: a class of odd size has none), and o_t ≤ O(r_t) others. The tuples of bad parts that are not all of sum 0 number ∏_t (Z(r_t) + o_t) − ∏_t Z(r_t), and this increases with every o_t.

(R3) (In full, after T24.) Let the classes A, C have odd sizes a, c, and let ε ∈ III \\ F_0. By (T>) its parts η on A and κ on C are bad signings of A and of C, and ε is given by (η, κ); σ(η) + σ(κ) ≠ 0. Let T, T′ be the numbers of bad signings of A and of C, o, o′ the numbers of those with a sum other than ±3, and b = T − o, b′ = T′ − o′ the numbers of those with sum ±3. Negating all signs of η maps the bad signings of A with sum ±3 onto themselves ((H)), and among the b·b′ pairs (η, κ) with both sums ±3 it exchanges those with σ(η) = −σ(κ), which give ε the sum 0, and those with σ(η) = σ(κ); so exactly half of the b·b′ pairs give sum 0. All other pairs number T·T′ − b·b′. So at most f(T, o, T′, o′) := T·T′ − (T − o)·(T′ − o′)/2 pairs lie outside F_0. Now f increases with T and with T′ (the quotient of differences in T is (T′ + o′)/2), and with o as long as o′ ≤ T′, with o′ as long as o ≤ T. Raise T to O(a) and T′ to O(c); then o to os(a) (o′ ≤ T′ ≤ O(c)); then o′ to os(c) (os(a) ≤ O(a)): f(T, o, T′, o′) ≤ O(a)·O(c) − (O(a) − os(a))·(O(c) − os(c))/2. The number of pairs is whole, so it is at most the integer part, PP(a, c). (Parity: the sizes are odd, so the sums ±3 are those of the statement and no part has sum 0. If a class has one element, III = ∅ and the bound holds trivially. The condition os ≤ O is used in the last step; T24's numbers have it.)

(R4), (R4′) By (T=) at e = 1 a signing is bad at 3^(j_0) exactly if the three class sums are equal; the sizes are even, so the common sum s is even; for s ≠ 0 these signings form E, so E ⊂ II and |E| is the sum stated; for s = 0 they lie in F_0. A signing of II \\ F_0 has its three sums all equal, and then lies in E (their common value is not 0), or not, and then lies in S′. The bounds for S′ are (D3) of Statement 1, whose proof is T24's and uses no parity beyond this.

(R5) The proof of (O5), word for word: it uses (T=), (G) (i), (H) and (P3), and no parity. (Here a + 1 and c + 1 have different parities.)

(R6), (R6″), the signings of II. The proof of (O4), with X the class of even size: it uses that σ(X) has a parity other than those of σ(Y) and σ(Z) (here σ(X) is even and σ(Y), σ(Z) are odd), that |N| of x + y and of x + z elements is at most NU, and that |N′| of y + z elements, an even number, is at most NP; M(z) is C(z, (z+1)/2). T24's condition "y, z ≥ 3" is not used by these steps; it separates the rows from those of (R5).

(R6), the signings of III \\ F_0. (In full, after T24.) By (T>) such a signing ε has bad parts α on X, η on Y, κ on Z and is given by them. If σ(α) = 0 (α is one of the Z(x) signings of X of sum 0), then σ(η) + σ(κ) ≠ 0, and the pairs (η, κ) of bad signings of Y and Z whose sums do not add up to 0 number at most PP(y, z), by the proof of (R3), which counted exactly these. If σ(α) ≠ 0, α is one of at most O(x) bad signings of X outside F_0, and (η, κ) is any pair of bad signings: at most O(y)·O(z).

(Cover) The sizes add up to an even number, so none or two of them are odd. One class: (m). Two classes: both even, or both odd; if one of two odd classes has one element the split is (m − 1, 1). Three classes: all even; or one even and two odd, and then either an odd class has one element, which is (R5) (if both have, the split is (m − 2, 1, 1), still (R5) with c = 1), or both have at least three.

(Rows) (R0) with the bounds of the row; for two classes II \\ F_0 ⊂ N′(B) by (R1), so II adds nothing.

(os) The proofs of (R3) and of the III part of (R6) use of each odd class only that it has at most O(r) bad signings and at most os(r) ≤ O(r) of them with a sum other than ±3.

(Halves) By the proofs: in (R3) exactly half of the b·b′ pairs give sum 0; in t_X "n_2(α) ≤ |N′(X ∪ Z)|/2" (proof of Statement 1); in (R5) "exactly half of N(A ∪ {{u}}) has the last sign −w"; in (R6) the halves of N(X ∪ Z) and of N′(Y ∪ Z) with one part given (proof of (O4)). Each bounds a whole number, so the integer part serves. |N(A)|, |N′(A)| are even by (H).

(At twenty-four) By `even24_r.py`, which reads T24's table from T24's text (part 4). ∎

'''
insert_before('*Less sure:* in Statement 3', PS4)
rep('The Remark for even m is tested by nothing of mine (the plan\'s `chk_p3.out` holds its own, finer, numbers for even r against NP(r)).',
    'Of the Remark for even m, `live_r.py` tested (i) to (iii) on the even sizes among its multisets; the sum against |N′(B)| was not counted by me (referee ra counted it for even m ≤ 14 and referee rb on 9162 multisets: their counts). (Changed after referee ra\'s report, its change 5: as returned "tested by nothing of mine", which part 4 contradicted.)')
rep('Of Statements 1 and 2 I am sure; of Remark O7 for c = 4 only as far as (8.4), which I took from T24\'s quotation.',
    'Of Statements 1 and 2 I am sure; Remark O7 for c = 4 now rests on Remark F4. *Of what is added at this revision, read by nobody:* in Statement 4 I am least sure of the clause (Halves) (the rounding in PP: the integer part of the whole expression, not of the half alone) and of the wording of (os); the proofs of (R2), (R3) and of the III part of (R6) follow T24\'s line by line and are met by counts, with equalities. Remark F4 is three lines and is met by an exhaustive count on eleven moduli.')

# part 4
rep('In these families a row of three classes of one parity with such a signing needs 21 elements or more (the class sums differ by multiples of 10 or 14; my arithmetic, not a search):',
    'In my families, which have one prime beside 3, a row of three classes of one parity with such a signing needs 21 elements or more (the class sums differ by multiples of 10 or 14; my arithmetic, not a search); with two primes seventeen suffice (referee rb\'s multiset, counted below; changed after its report):')
old_ne = [m.group(0) for m in re.finditer(r'\*\*Not exercised:\*\* a row where δ is the smallest term of \(D3\);[^\n]*?\(0 of 84 rows\)\.', d)]
assert len(old_ne) == 1, old_ne
rep(old_ne[0], '**Not exercised:** a row where δ is the smallest term of (D3): among the rows that can be formed with the numbers of T24\'s "Given" the one with the fewest elements is (10,10,10), thirty elements (`dpairs_r.out`), and no row of thirty elements is within reach of an exact count. (Changed after the reports, referee rb\'s change 2: as returned "' + old_ne[0].split('(D3); ')[1].rstrip('.') + '", which is false.)')
rep('the texts\' lists have 0, 2, 8, 30, 124, 626, 4384, 15344, 57346 for m = 3, …, 19.',
    'the lists of T24\'s "Given" have 0, 2, 8, 30, 124, 626, 4384, 15344, 57346 for m = 3, …, 19, and for 21 "' + Q_T24_OS21 + '". So the rule for os is coarser than the texts\' lists for m = 5, …, 13 (6, 24, 82, 284, 1018 against 2, 8, 30, 124, 626; with Remark O7 2, 18, 74, 268, 954: equal at 5, coarser from 7 to 13) and finer for m = 15, …, 21 (3722, 13756, 51456, 193890 against 4384, 15344, 57346 and 248462); a table takes the smaller for each size. (Changed after referee rb\'s report, its change 3, in its words but for "equal at 5".)')
P4NEW = f'''### Added after the reports (programs and counts of the revision; read by nobody)

**Where rule D makes a bound smaller** (`dpairs_r.py`, `dpairs_r.out`; integers; the formulas of `rules_r.py`). (1) Rows of three classes of one parity with at most 24 elements in all: 84 with each class of at least two (53 of three even classes, 31 of three odd), 120 with classes of one element allowed (67 of three odd classes): rule D makes the bound for S′ smaller in none. (2) Rows whose pairs of classes all have at most 24 elements, so that NP of every pair is a number of T24's "Given": 161 with each class of at least two, of 6 to 36 elements (203 with classes of one element): δ is below all three of t_X, t_Y, t_Z in seven ({BELOW}), and the bound for S′ is smaller in three: (11,11,11), 28179404 for 41251562; (13,11,11), 105792272 for 155267816; (12,12,12), 212413504 for 535425536. In the four others of the seven a bound of (R4′) is not above the one with δ (asserted by `revise_r.py`), so the number does not change. These are the numbers of both referees (ra's `dmatters_ra.py`: 203 rows, 7, 3; rb's point 3). Rows with a pair of 26 elements or more were not formed: they need an NP(r) that this text does not have. (3) The row (12,12,12): |E| = 1258035376, (R2) gives 463837528, C(36,18) = 9075135300, ⌊2^36/6⌋ = 11453246122; left for N′(B): {room.group(1)} without rule D, {room.group(3)} with it: referee rb's numbers. (The plan's number for NP(36), 0.0046355·2^36, about 318.5 million, lies between the two; it is the plan's, and what the other role proves I did not open.)

**Referee rb's multiset of seventeen elements** (`rb17_r.py`, `rb17_r.out`; rb's point 1, by its report its own and unread; its multiset is not written out in its report, so I built one from its description: a coset of order 7 in one class modulo 3 and a coset of order 5 in each of the two others, on Z_105: the elements 15k (k = 0, …, 6), 1 + 21k and 2 + 21k (k = 0, …, 4); first split (7,5,5)). Counted by `count_r.py`, every signing and every divisor: **4 signings of D, where δ is 256** with the numbers of T24's "Given" (192 with the multiset's own); |S′| = 8 of 48; no check of the run failed. The same with the cosets shifted: the same counts. With two equal elements more in a class ((9,5,5) and (7,7,5), nineteen elements): 12 signings of D of 1024. So my sentence on "21 elements or more" holds for families with one prime beside 3 only, as referee rb says.

**Remark F4** (`four_r.py`, `four_r.out`): every multiset of four elements containing 0 (badness does not change under translation) on {F4MOD}, {F4N} multisets in all, every signing and every divisor: none has a bad signing with a sum other than 0. (Referee rb counted 218 classes of four in its own runs, with the same result.)

**Statement 4 by exact counts** (`even_r.py`, with `rules4_r.py` for the formulas; `agg4_r.py` puts the runs together: `even-summary.out`). Eight runs, {ENMS} multisets of an even number of elements, 8 to 22, every signing and every divisor, exact as above; N′, II, III from the definitions. Families: *three* (every class has counts of one parity on its three subclasses modulo 9, so that every class has a part bad at 9 and the multiset has signings of III; on Z_9, Z_27, Z_45, Z_63; sizes 8 to 18); *nine* (few residues modulo 9, lifted to Z_27, Z_45, Z_63, Z_135); *random*, *planted*, *plantedD* of `count_r.py` with the even sizes only (8 to 20; plantedD also thirty multisets of 22); and the six multisets of 20 and 22 elements of the family *big*. Rows by rule: {EKINDS}. "Table numbers" are b(r), NP(r), NU(r), os(r) of T24's "Given"; "own numbers" the multiset's own counts (for (R3) and the III part of (R6): f with the classes' own T and o). No check failed (every file ends with "VIOLATIONS: 0", asserted by `agg4_r.py`).

{ETABLE}

(The full table: `even-summary.out`.) *Exercised:* every rule with a signing. With the multisets' own numbers (R2), (R3), (R5), (R6) and its III part are met as equalities ({fr('(R2), two even classes: III outside F0, own numbers')}; {fr('(R3), two odd classes: III outside F0, own numbers')}; {fr('(R5): II, own numbers')}; {fr('(R6): II (own numbers)')}; {fr('(R6): III outside F0, own numbers')}); with the table numbers (R2) and the III part of (R6) are ({fr('(R2), two even classes: III outside F0, table numbers')}; {fr('(R6): III outside F0, table numbers')}), and (R3), (R5), (R6) are not ({fr('(R3), two odd classes: III outside F0, table numbers (PP)')}; {fr('(R5): II, table numbers')}; {fr('(R6): II (table numbers)')}). *Not exercised:* a multiset of 24 elements or more; rule D in a row of three even classes beyond the three multisets of 22 elements (4 of 8192); whether in (R3) both classes had bad signings with a sum other than ±3 was not counted apart; the whole row is met as an equality only in small cases (8 of 8).

**Statement 4 at twenty-four against T24's table** (`even24_r.py`, `even24_r.out`). The program reads the 61 lines of T24's table from T24's text (in a cell "A; B †" the first number is by the Rules) and forms every first split of 24 by Statement 4 with the numbers of T24's "Given". Result: the same 61 first splits; all five columns (equal sums, II other, III, N′, row) equal in 61 of 61 rows (2 rows by (R1) alone, 6 by (R2), 5 by (R3), 12 by (R4), (R4′), (R2), 11 by (R5), 25 by (R6)). (R6″) is smaller than (R6) in six of the 25 rows: {SIX}; these are the numbers of T24's Statement 5 (395096, 371812, 386108, 399952, 380660 and, for (9,9,6), 186268 and 376388). Rule D changes no row of 24. All numbers of T24's "Given" that the program takes are even. I did not run T24's `tables24.py` and did not open its output; the comparison is with the printed table.

'''
insert_before('## 5. Where I departed from the plan, and what the odd tables state', P4NEW)

# part 6, 7, 8
insert_before('## 7. Whose is what',
    f'''**Read at the revision** (after the two reports, both read whole): T24's Statement 13 and the proof of Remark OS′ (for the credit at c = 1: "{Q_T24_34}"), its table (by program) and its sentences on twenty-four; T18 (`round19/t18/result.final.md`: Lemma 15s and its proof, found by search: "{Q_T18}"), T20 (Lemma L173 and the first lines of its proof: "{Q_T20}"), T22 (Lemma L193 and the first lines of its proof: "{Q_T22}"), T24's Lemma L213 (i) ("{Q_T24_L213}"): the four statements behind the clause "(R5) without E" at c = 1, each looked up in place. The last parts of Q2, R1, R3 on their own refereeing. In the referees' folders: the names of rb's files and one line of its `rbagg.out`; no program of theirs.

**What the statements rest on beyond their "Given" lines** (the parts of that name in the two reports; each item looked up at its source).
- *Sperner's theorem and the count of occupied classes* (referee ra): Q2's Lemma 3 is "{Q_Q2_L3}", with a proof there; Q2's Lemma 5 takes "{Q_Q2_L5}", which is immediate from the definition of a live level (one class modulo p^(k−1) has all its p subclasses occupied). `sign-four-result.md` I did not open.
- *The standing of Q2, R1, R3* (referee ra: "I did not check"): each has been read by one referee, by its own last part: Q2 ("{Q_Q2_REF}"), R1 ("{Q_R1_REF}"), R3 ("{Q_R3_REF}"). I checked nothing more of their standing.
- *(8.4)* (both referees): proved here now (Remark F4); N1 not opened.
- *No count of Statement 3 reaches 25 elements* (referee rb): mine stop at 19 elements, rb's at 21 (its words: "my 40 multisets of 23 have N(B) empty"). Statement 3 for m ≥ 25 rests on R3's and Q2's lemmas alone.
- *b(24)* (referee rb): `rules_r.py` carries 3206110 for twenty-four elements. It enters no number of this text: the classes of a split multiset of at most 24 elements have at most 23, and no program of mine takes b of the whole multiset. Its source is the plan's line "{Q_PLAN_B24}" (sections of the note, which I did not open); T24 itself has "{Q_T24_B24}". A table for 27 or more elements takes b(24) from there, not from here.
- *NP(r) for r ≥ 26, and the standings of the numbers of T24's "Given"* (referee rb): outside this text; the first is the other role's.
- *b(r), os(r) for odd r ≥ 25* (referee rb): not formed here; Statement 2 with the sentence added after it says what they take.

''')
rep('in (O6) the clause "(R5) without E";',
    'in (O6) the clause "(R5) without E" for (a, c, 1) with c ≥ 3 (for c = 1 its argument is that of T18\'s Lemma 15s for fifteen elements, T20\'s Lemma L173 (i) for seventeen, T22\'s Lemma L193 (i) for nineteen and T24\'s Lemma L213 (i) for twenty-one, each looked up in place: part 6; changed after referee ra\'s report, its change 3);')
insert_before('## 8. Files',
    '''- *Added at the revision.* The Rules of Statement 4 are T24's Statement 1 and Lemma L996 (by T24's heads T22's, T20's and T18's rules; T14's and T16's counts for (R6″)); made here, at the coordinator's request on the word of both referees: their statement for every even number of elements with the halves rounded down, the clauses (Cover), (Rows), (os), (Halves), the proofs written out with what each takes from which proof, and the comparison with T24's table by program. That the halves need whole numbers was found by the other role's referee (the coordinator's message; I did not open that report). The three rows where rule D makes the bound smaller, and that δ is below every t at (10,10,10): the two referees', each alone (ra's `dmatters_ra.py`, rb's point 3); the room in the row (12,12,12): referee rb's. Remark F4: referee ra's argument; the middle step stands in T24's proof of Remark R1842′ (iii). The multiset of seventeen elements with D in three odd classes: referee rb's (built again here from its description). The sentence that (O4), (O5) hold for an even total, and the list of what the odd rows take: referee rb's (its change 6 and point 4). The comparison of the rule for os with the texts' lists at 5 to 13 and at 21, and the ratios U(m)/NU(m): referee rb's. Mine at the revision: "equal at 5" in the list with Remark O7; "in seven of the 161 rows" in the place of the referees' "from (10,10,10) on"; the programs `rules4_r.py`, `even_r.py`, `even24_r.py`, `dpairs_r.py`, `rb17_r.py`, `four_r.py` and their counts.

''')
d = d.rstrip('\n') + '''

*Added at the revision:* `rules4_r.py` (Statement 4 as formulas), `even_r.py` (with `patch_even.py`, which added the family three), `agg4_r.py` (with `fix_agg4.py`), `even24_r.py` (with `fix_e24.py`), `dpairs_r.py`, `rb17_r.py`, `four_r.py`, `revise_r.py` (builds this text from `result.as-returned.md`; every replacement is asserted to match once, every quotation to stand in its file; with `fix_rev.py`, `fix_rev2.py`, `fix_rev3.py`, `fix_rev4.py`, `fix_rev5.py`, which changed it before and after my reading of the text in place); outputs `even-three-8-18.out`, `even-nine-8-16.out`, `even-random-8-16.out`, `even-planted-10-16.out`, `even-planted-18-20.out`, `even-plantedD-12-20.out`, `even-plantedD-22.out`, `even-big.out`, `even-summary.out`, `even24_r.out`, `dpairs_r.out`, `rb17_r.out`, `four_r.out` (the `.err` files are empty). `result.draft.md` and `fill_r.py` are the text as returned and are not used any more. At the revision two runs stopped and one gave a wrong label: the first run of `even24_r.py` read a line of another table of T24 as a first split and stopped with an error (the reader was narrowed to lines whose first cell is a first split, and the run repeated); a first form of `agg4_r.py` cut one name of the list "rows by rule" (corrected, run again; no number of a check was touched); and one run of `revise_r.py` stopped with a syntax error that `fix_rev3.py` had put into it (a quotation mark inside a string; corrected by `fix_rev4.py`, run again).

## 9. Changes after the two referees' reports

Every numbered change of the two reports and every item of their parts "What is missing among what the statements rest on", with what I did. Where both reports ask for the same thing it is made once.

*Referee ra.*
1. (The false clause on where rule D matters.) **Made**, in part 0 item 1 and in part 4 (the bullet on rule D and the new paragraph "Where rule D makes a bound smaller"); the three rows formed again by my own `dpairs_r.py`, equal to the referee's numbers. **Made otherwise** in one clause: for the referee's "δ is below the three t from (10,10,10) on" the text says "in seven of the 161 rows" and lists them, because "from … on" is a rule drawn from the rows that were formed.
2. (Statement 2's "Given".) **Made as asked**, in the referee's words; checked at the proof of (O3), which takes (D3).
3. (The credit of "(R5) without E".) **Made**, with the four statements looked up in place in T18, T20, T22, T24 (part 6) where the referee's wording has "as T24 quotes them".
4. (What is not here for even totals.) **Made otherwise:** Statement 4 states and proves the Rules for every even number (the coordinator's request), so the line offered for "Not proved" is not needed.
5. (The stale sentence under "Less sure".) **Made as asked**, in the referee's words, checked at `live_r.py` (its header and the line that forms N′(B)), with a clause on whose counts of the sum exist.

*Referee rb.*
1. (Part 0, item 1.) **Made** with ra's 1; "0 of 120 with classes of one element" formed again by `dpairs_r.py`.
2. (Part 4, "Not exercised".) **Made**, worded as "among the rows that can be formed with the numbers of T24's 'Given' the one with the fewest elements is (10,10,10)".
3. (The rule for os against the texts' lists.) **Made** in part 0 and part 4, in the referee's words but for "equal at 5" in the list with Remark O7 (2 against 2), and with T24's own words for os(21).
4. ("m ≥ 26" in the first sentence.) **Made as asked.**
5. (How far U(m) lies above NU(m).) **Made** in part 0 item 3 and in Statement 3; the ratios formed again (1.250 to 1.497; equal at 5).
6. (Offered.) **Made:** the sentence that (O4), (O5) hold for an even total (after Statement 2, and Statement 4); the multiset of seventeen elements (part 4, counted by my program); the line on what Statement 2 takes for m ≥ 27 (after Statement 2).

*What is missing among what the statements rest on.* ra: Statements 1 and 2 rest on the definitions: nothing to do. (8.4): **Remark F4**. Sperner's theorem, the count of occupied classes, the standing of Q2, R1, R3: **part 6**, each quoted from its source, and a clause in the "Given" of Statement 3. The Rules for even totals: **Statement 4**. NP(r) for r ≥ 26: not here (the other role's). rb: no count of Statement 3 at 25 or more: **said in part 6**. (8.4): Remark F4. b(24), the NP(r) from 26 on, the standings of the "Given" numbers: **part 6**. rb's point 4 (b(r), os(r) for odd r ≥ 25; os ≤ O for PP; the pair by first split): **the sentence after Statement 2, and the clause (os) of Statement 4**; the numbers for 25 are not taken (they are for the table's author).

*Of the referees' own, unread:* (i) ra's argument for four elements: checked by hand, written out as Remark F4, counted exhaustively on eleven moduli. (ii) rb's multiset of seventeen elements: built from its description and counted by my program: 4 of 256, as it says. (iii) rb's sentence on (O4), (O5) for an even total: holds; it is (R5), (R6), (R6″) of Statement 4.

*Numbers that changed:* none of a numbered statement of the text as returned. New numbers: those of Statement 4's tests and of the paragraphs added to part 4.
'''
must(ra, 'The account says "it matters only from pairs of 26 elements on" and "none exists below pairs of 26".', 'ra')
must(rb, 'The rule for os in the rows (m) and (m − 1, 1), which the text marks "not exercised": 4701 and 754 multisets with a bad signing of sum other than ±3, equality met in both.', 'rb')
rep('**No statement of the text as returned has changed, and no number of a numbered statement.**',
    '**No clause and no number of a numbered statement of the text as returned has changed; the "Given" lines of Statement 2, of Remark O7 and of Statement 3 have, and a sentence was added after the numbers U(m).**')
rep('that row needs rule D unless NP(36) is at most 120812382.', 'by the Rules with these numbers that row needs rule D unless NP(36) is at most 120812382.')
rep('NP(r) for even r ≤ m − 1 (the pairs of two odd classes, and a + 1, c + 1 in (a, c, 1) with a, c odd);',
    'NP(r) for even r ≤ m − 1 (the pairs of two odd classes, y + z in (O4), and a + 1, c + 1 in (a, c, 1) with a, c odd);')
rep("stands in T24's proof of Remark R1842′ (iii), for T14's Fact Q, which T24 proves from (8.4):",
    "stands in T24's proof of Remark R1842′ (iii), where T24 proves T14's Fact Q again and takes (8.4) for the sum:")
rep('Remark F4 is three lines and is met by an exhaustive count on eleven moduli.', 'Remark F4 is short and is met by an exhaustive count on eleven moduli.')
rep('(in the rows of these two kinds no multiset of my families had a bad signing with a sum other than ±3: **not exercised**).',
    '(in the rows of these two kinds no multiset of my families had a bad signing with a sum other than ±3: **not exercised** by me; referee rb\'s counts met both: by its report 4701 and 754 multisets, equality met).')
rep("T22's Lemma L193 (i) (17212) as T24 quotes them, and of T24's Lemma L213 (i) (65016).",
    "T22's Lemma L193 (i) (17212) as T24 quotes them (each looked up in place at the revision: part 6), and of T24's Lemma L213 (i) (65016).")
rep('Not read: N24;', 'Not read (the state as returned; what was read since stands in the paragraph "Read at the revision" below): N24;')
rep("In the referees' folders: the names of rb's files and one line of its `rbagg.out`; no program of theirs.",
    "In the referees' folders: the names of rb's files, one line of its `rbagg.out` and the eight lines of its `rbcount.py` that a search for \"105\" gave (I looked for its multiset of seventeen elements, which is not written out there); nothing of ra's folder; no program of theirs was run. *Still not opened:* N1, N24, T12 to T17, T19, the note, the limit and kpairs texts, the other role's folder with its referees' folders and reports, the folder `search`, T24's `tables24.py` and its outputs.")
rep('equal to the referee\'s numbers. **Made otherwise** in one clause:',
    'equal to the referee\'s numbers. The two places of my account (my message as returned: "it matters only from pairs of 26 elements on", "none exists below pairs of 26") are false in the same way; that message is not mine to change, and the message that goes with this revision says so. **Made otherwise** in one clause:')
rep("*Numbers that changed:* none of a numbered statement of the text as returned. New numbers: those of Statement 4's tests and of the paragraphs added to part 4.",
    "*Numbers that changed:* none of a numbered statement of the text as returned. In side sentences: the sentence on where rule D matters (as returned \"0 of 84 rows\" and \"26 elements or more\"; now 0 of 84 and 0 of 120 rows of at most 24 elements, 161 rows with pairs of at most 24, seven of them with δ below every t, three with a smaller bound: 28179404 for 41251562, 105792272 for 155267816, 212413504 for 535425536; 120812382 and 443824414 for the row (12,12,12)); the comparison of os with the texts' lists (new: the five coarser numbers, and 193890 against 248462 at 21); the ratios of U(m) to NU(m) (1.25 to 1.50). New numbers: those of Statement 4's tests and of the paragraphs added to part 4.")
assert '@@' not in d
open('result.md', 'w', encoding='utf-8').write(d + '\n' if not d.endswith('\n') else d)
print('result.md written:', len(d), 'characters;', now)
