# fixlast.py -- the last replacements (after the second looks): edits to part1, part2, part3, part4, part5-8, part10.
# Quotations are cut from their files by this program (line breaks taken out).  The numbers come from salast.out,
# read by this program from the lines that salast.py printed (each pattern asserted to match once).
import re
E = '/home/agent3/lean/lift-check/even/'


def src(fn):
    return re.sub(r'\s+', ' ', open(E + fn).read())


def cut(fn, start, end):
    s = src(fn)
    i = s.index(start)
    j = s.index(end, i)
    return s[i:j + len(end)]


def rep(fn, old, new, count=1):
    s = open(fn).read()
    assert s.count(old) == count, (fn, old[:70], s.count(old))
    open(fn, 'w').write(s.replace(old, new))


st = lambda x: x.replace('*', '\\*')
out = open('salast.out').read()


def sci(x):
    """'2.2377e-07' -> '2.2377·10^(−7)'"""
    a, b = x.split('e')
    return '%s·10^(−%d)' % (a, -int(b))


def num(pattern, n=1):
    m = re.findall(pattern, out)
    assert len(m) == 1, (pattern, m)
    return m[0]


# ---- numbers of salast.out
q1 = num(r'quotient \(sum of all Direct\)/U\(m\): least, largest: \(\(([0-9.]+), (\d+)\), \(([0-9.]+), (\d+)\)\)')
q2 = num(r'summands \(groups on the branch NS holds\): least, largest: \(\(([0-9.]+), (\d+)\), \(([0-9.]+), (\d+)\)\)')
q3 = num(r'/U°\(m\), where every Direct is a summand: least, largest: \(\(([0-9.]+), (\d+)\), \(([0-9.]+), (\d+)\)\)')
pc = lambda x: '%.1f' % (100 * float(x))
Q1 = (pc(q1[0]), q1[1], pc(q1[2]), q1[3])
Q2 = (pc(q2[0]), q2[1], pc(q2[2]), q2[3])
Q3 = (pc(q3[0]), q3[1], pc(q3[2]), q3[3])
g25 = num(r'sum of T_J = ([0-9.]+), sum of T_C = ([0-9.]+), cost ([0-9.]+); with 8192 for Direct: cost ([0-9.]+) \(branch (NS fails|NS holds)\), saved ([0-9.]+) signings = ([0-9.]+) per cent')
n38 = num(r'without the tail term it would be (\d+): (\d+) less, ([0-9.]+) per cent')
p38 = num(r'least 2\(G-1\)\+P: (\d+) for (\d+) patterns; all of them with G = 1 and largest prime 37: (True|False) ; of them with one prime: (\d+) ; least Emin\(1\)\+1 among those with two primes or more: (\d+) ; next least size: (\d+)')
tl = num(r'over 35\.\.61 = ([0-9.e+-]+), over 63\.\.301 = ([0-9.e+-]+); by root/one\'s bound .*? is below ([0-9.e+-]+) \(floating point\)')
sx = num(r'largest quotient to NP\*: ([0-9.]+) at (\d+)')
rr = num(r'NP°/NP\*, 26 to 200: least ([0-9.]+) at (\d+), largest ([0-9.]+) at (\d+)')
jn = num(r'NP°\(26\) = (\d+); J\'s even number at 26: (\d+)')
assert g25[4] == 'NS fails' and p38[0] == '37' and p38[2] == 'True' and p38[3] == '1' and sx[1] == '110'
print(Q1, Q2, Q3, g25, n38, p38, tl, sx, rr, jn)

hyp = cut('kconst/two/result.md', 'at least two i with ρ_i ≥ 1 and at least two with γ_i ≥ 1', 'γ_i ≥ 1')
ints = cut('kpairs/p2/result.final.md', 'integers if a is integral', 'integral')
P2J = cut('kpairs/p2/result.final.md', 'Let L be odd, p ≠ q primes ≥ 5, p^a·q^b | L (a, b ≥ 1), d = p^a·q^b, k = k(d)', 'k = k(d)')

# ---------------- part 1
rep('part1-setting.md', 'Direct, T_C, T_J, old_k, new_k, BT_p, U(m), NP\\*(m);',
    'Direct, T_C, T_J, old_k, new_k, BT_p, U(m), NP\\*(m); since the revision U°(m) and NP°(m) (the row without the transfer; the finding is referee sac\'s);')

# ---------------- part 2
f = 'part2-statements.md'
s = open(f).read()
i = s.index('**Two footings (')
j = s.index('**Lemma A1 (a least divisor')
two = ('**Two footings (the first is referee saa\'s finding; checked by me against every "Given" line below; read by nobody but its referee and me).** '
       '*The prime power footing:* Lemmas A1 to A4 and Proposition A7 (0), (a) take none of the limit texts\' weights. They are given only `quarter/two`\'s Lemma 1 (cells) with its statement (1), the step inside the proof of its Lemma 2, c_a·c_b ≤ c_(a+b) (its §2), and Lemma J1 (i) and (F2) of J\'s text (J1 for Lemma A2 only, which the bounds for prime powers do not use); and, as definitions only, v_d and "new at d" of `kconst/one` (in Lemma A2) and NS(p, a) of `kpairs/p2` (in Lemma A4). '
       'On it the terms Direct(p, j, m) of U(m) and of U°(m) are proved: for even m, the number of the signings of N′(B) that have a least divisor which is a power of one prime with N(p^j) ≤ 33 is at most 2^m·Σ_(p, j) Direct(p, j, m). '
       'Three numbers on that sum, for the even m from 26 to 200 (`salast.out`): its quotient by U(m) is %s to %s per cent (least at %s, largest at %s; of the 91.8 at 26, Direct(5, 1, 26) is 74.6 points); this is a quotient and not a share, because at every even size from 30 on some group with Direct > 0 stands in U(m) on the branch "NS fails", where its Direct is no summand; the Direct terms that are summands of U(m) carry %s to %s per cent of it (least at %s; referee saa\'s finding and number at its second look, formed again by me; read by nobody); and in U°(m), where every Direct is a summand, they carry %s to %s per cent (least at %s, largest at %s; referee sac\'s numbers at its second look, formed again by me; read by nobody). '
       '*The full footing* adds, for the divisors with two primes or more, for the tail and for the even numbers: the additive form of the relations for g = pq (`kpairs/p2` §2.1, a few lines there from `kconst/one`\'s (1.3)), on which Lemma A5 and so the two-prime terms of both rows rest; Lemmas N and R of `kconst/one`; Lemma B and (T6) of `root/one`; the two numbers of the tail; (J3) of J\'s text, for the even numbers; and, for the row NP\\*(m) only, Lemma J (ii) and Lemma J′ of `kpairs/p2`. The row NP°(m) of Theorem B (b) does without these two and takes from `kpairs/p2` only its §2.1 (and the word "attached").\n\n'
       % (Q1[0], Q1[2], Q1[1], Q1[3], Q2[0], Q2[2], Q2[1], Q3[0], Q3[2], Q3[1], Q3[3]))
s = s[:i] + two + s[j:]
open(f, 'w').write(s)
rep(f, 'there for the least value q + r − 4 of |O| − m + 1. Read off here:',
    'there for the least value q + r − 4 of |O| − m + 1 over the sets of places whose graph has at least two components with rows and at least two with columns (the hypothesis of that lemma: "' + hyp + '"; one occupied place alone gives 1). Read off here:')
rep(f, 'For (0): nothing (the count of cells is proved here;',
    'For (0): `quarter/two`\'s Lemma 1, for "a cell of one element is not 0" in m ≥ 2(k − 1) + P; the count of cells k ≥ G needs nothing (it is proved here;')
rep(f, 'at most 1.0560 times, and still below both numbers', 'at most 1.0561 times (the largest quotient is %s, at m = %s), and still below both numbers' % (sx[0], sx[1]))
rep(f, 'carry (S1) at m = 26 and at no other even m up to 200.', 'carry (S1) at m = 26 and at no other even m from 26 to 200.')
rep(f, 'Without both: not at 26, 28, 30, 32; from 34 to 200.', 'Without both: not at 26, 28, 30, 32; from 34 to 200. (`mkrev.py` asserts the first three lists; `salast.py` asserts all four, the last as exactly 26, 28, 30, 32.)')
rep(f, 'It is needed from 38 on only: no pattern with N(d\\*) > 33 has 2(G − 1) + P ≤ 36.', 'It is not needed at 36 or below: no pattern with N(d\\*) > 33 has 2(G − 1) + P ≤ 36.')
rep(f, 'a table that takes the signings of sum 0 off would save 6624 signings, 4.6 per cent of NP\\*(26).',
    'the two table entries differ by 6624. A table that takes the signings of sum 0 off would save less than that: the group of 25 would then cost %s signings in the place of %s, because it moves to the branch "NS fails" (Σ_att T_C = %s is above 8192 + %s), a saving of %s signings, %s per cent of NP\\*(26). (The text as revised had "6624 signings, 4.6 per cent" here; the correction is referee saa\'s at its second look, formed again by `salast.py`; read by nobody.)'
    % (g25[3].split('.')[0], g25[2], g25[1].split('.')[0], g25[0], g25[5].split('.')[0], '%.1f' % float(g25[6])))
# Remark A10
rep(f, '**Remark A10 (four findings of the referees; each is its referee\'s own, checked by me as said, and read by nobody but its referee and me).**',
    '**Remark A10 (findings of the referees; each is its referee\'s own and read by nobody but its referee and me; (1) to (3) checked by me as said; of (4) the sums were formed by me only after the second looks; (5) and (6) are from the second looks).**')
rep(f, 'So below 70 elements a signing that the sum of Lemma A1 counts twice has a least divisor with two primes or more.',
    'So for even m below 70 a signing that the sum of Lemma A1 counts twice has a least divisor with two primes or more (for odd m the example on Z_35 above has two prime least divisors). *Seventy is attained (referee sab\'s example at its second look; counted again by `salast.py`; read by nobody):* Z_35 with every residue twice and all signs + has 70 elements, the sum 70, and is bad at exactly 5, 7 and 35, with the two least divisors 5 and 7. *Given:* the definitions only. *It does not reach:* whether a multiset of 70 elements has such a signing among those that matter for the largest |N′|.')
rep(f, '- (2) *Why no count below twenty elements can test the transfer (referee sab).*', '- (2) *Why no count below twenty elements can test the transfer at d = pq (referee sab).*')
rep(f, 'A signing bad at pq has s_(i,x) = f_i + g_x (additive form).',
    'A signing bad at pq has s_(i,x) = f_i + g_x (additive form), and f and g can be taken whole: f_i − f_(i′) = s_(i,x) − s_(i′,x) is whole, so after a shift (f + t, g − t) with f_0 = 0 all f_i and all g_x = s_(0,x) are whole (P2 §2.1 has it: "' + ints + '"; the line was asked for by referee saa at its second look, with these words).')
rep(f, 'The statement is for d = pq only; for higher ranks I have the counts alone.',
    'The statement is for d = pq only (one cell); for the divisors p^a·q^b with several cells, of rank 1 or higher, there are the counts alone (the divisor 175 with two cells has the ranks (1, 1); the precision is referee sab\'s).')
s = open(f).read()
i = s.index('- (4) *The size of the tail')
a104 = ('- (4) *The size of the tail (a lead of referee sab\'s, its offered 2 at the first look and offered 6 at the second; not taken into any number; read by nobody).* '
        'By `root/one`\'s product formula with the prime 3 left out, the patterns with 35 ≤ N ≤ 61 add %s and those with 63 ≤ N ≤ 301 add %s at the weights 2^(−(N−2)) (referee sab\'s sums, 2.2377·10⁻⁷ and 2.0·10⁻¹³; formed a second time by referee saa at its second look and a third time by `salast.py`, whose count agrees with a plain list of the patterns for N ≤ 33; the first agrees with the 2.24·10⁻⁷ of a remark that P2\'s text carries from its referee). '
        'Beyond 301, by `root/one`\'s own bound cnt(N)·√N·2^(−(N−2)) ≤ 2·√(2u + 1)·(u + 1)·x^u (u = (N − 1)/2, x < 0.5783) with its quotient 0.607 of consecutive terms, the rest is below %s (referee sab: below 1.7·10⁻³²; mine in floating point). So the three parts add up to about 2.24·10⁻⁷ where Theorem A allows 0.0000574, and the tail term would all but vanish: NP\\*(m) would fall by 1.8 per cent at 40 and 4.4 per cent at 200. '
        '*Given:* `root/one`\'s product formula for cnt(N) (checked against plain lists for N ≤ 33 only, by referee sab, referee saa at four further N, and me), its inequality above and the constant x < 0.5783, which rests on Lemma W of a text that nobody here opened. *It does not reach:* Theorem A, whose tail number is not changed; a check of the formula beyond the plain lists.\n'
        % (sci(tl[0]), sci(tl[1]), sci(tl[2])))
a105 = ('- (5) *The tail term could begin at 40 (a lead of referee saa\'s, its offered (a) at its second look, with its argument; checked by me by hand; NOT taken into the number NP\\*(38); read by nobody).* '
        'The count m ≥ 2(G − 1) + P is a necessary condition only. At 38 it allows the %s patterns with largest prime 37 and every rank 1 (the count of them is referee sac\'s; formed again by `salast.py`), and none of them has a signing at 38 elements: the pattern 37 alone needs 74 (Lemma A3 (iii)); and a pattern with 37 and a further prime q ≥ 5 has, by Lemmas N and R as in Proposition A7 (b), (c), ρ − 1 ≥ E_min(1) ≥ 35 + (q − 2) ≥ 38, so at least 39 occupied classes and more than 38 elements (`salast.out`: the least E_min(1) + 1 among them is %s). The next value of 2(G − 1) + P is %s, so the next even size that the count allows is 40. With the tail term from 40, NP\\*(38) would be %s in the place of 451888066 (%s less, %s per cent). '
        '*Given:* Lemma A3; Lemmas N and R of `kconst/one` as its Lemma C\'s proof uses them; Proposition A7 (0). *It does not reach:* any size from 40 on, where the count allows further patterns (128 with N(d\\*) = 35, by referee sac\'s table) and nothing is shown; and no number of `np-star.tsv` is changed.\n'
        % (p38[1], p38[4], p38[5], n38[0], n38[1], n38[2]))
a106 = ('- (6) *NP°(26) is below J\'s number (referee sac at its second look; looked up by me; read by nobody).* NP°(26) = %s is above 0.0034766·2^26 and below the 2·⌊0.0046355·2^25⌋ = %s of J\'s text. *Given:* what the row NP° is given. *It does not reach:* (S1) at 26, which only the row NP\\* gives.\n'
        % (jn[0], jn[1]))
s = s[:i] + a104 + a105 + a106
open(f, 'w').write(s)

# ---------------- part 3
f = 'part3-proofs.md'
rep(f, '(a sum of maxima is at least the maximum of the sum; for p = 5 the program takes the maximum of the sum itself)',
    '(for p = 5, X_5(R) is the largest value of this sum by its definition; for p ≥ 7 a sum of maxima is at least the maximum of the sum)')
rep(f, 'needs m ≥ 2(G − 1) + P, where G + P − 1 ≥ 35. For m ≤ 36', 'needs m ≥ 2(G − 1) + P, where G + P − 1 ≥ 35 (N(d\\*) is odd and above 33). For m ≤ 36')
rep(f, 'So at 36 elements or fewer no such pattern has a signing, and the first that can is the pattern 37, at 38 elements (`sanum2.py` finds the same least size over the patterns with N ≤ 41; the remark is referee sab\'s offered change 1, by its program; the two lines are mine).',
    'So at 36 elements or fewer no such pattern has a signing. The count does not exclude 38 for the %s patterns with largest prime 37 and every rank 1; it shows no signing there (the pattern 37 itself needs 74 elements: by Lemma A3 (iii) a p-full cell with even subclasses and a value other than 0 has at least 2p elements, and the cells with an odd number of elements are at least two, p-full, with at least p each). (`sanum2.py` and `salast.py` find 37 as the least value of 2(G − 1) + P over the patterns with 33 < N ≤ 41; that the term is not needed at 36 is referee sab\'s offered change 1, by its program; the two lines are mine; that the count is a necessary condition only, the %s and the 74 are referees saa\'s and sac\'s at their second looks, where the text as revised said wrongly "the first that can is the pattern 37, at 38 elements". Remark A10 (5) has the lead that follows from it.)'
    % (p38[1], p38[1]))
rep(f, '(`sanum.py`, the program of the text as returned, is kept',
    '`salast.py` (after the second looks) forms U(m) and U°(m) once more for the even m from 26 to 200, asserts that they give the NP\\*(m) and NP°(m) of `sanum2.py`, and asserts that the row without both lemmas fails exactly at 26, 28, 30, 32 (`mkrev.py` asserted only that the failing sizes run from 26 on; the remark is referee sab\'s). (`sanum.py`, the program of the text as returned, is kept')

# ---------------- part 4
rep('part4-tests.md', "**The referees' counts, by their reports**",
    "**Test 8 (added after the second looks; read by nobody): `salast.py`, `salast.out`.** It changes no file of numbers. (1) U(m) and U°(m) formed again with the terms of every group, even m from 26 to 200: the same NP\\*(m) and NP°(m) as `sanum2.py` (asserted); the three numbers on the prime power terms of \"Two footings\". (2) The group of 25 at 26 under referee saa's lead (Remark A9 (3) (vi)). (3) NP\\*(38) without the tail term (Remark A10 (5)). (4) The patterns with 33 < N(d\\*) ≤ 41 by their least size 2(G − 1) + P. (5) The sums of the tail without the prime 3 (Remark A10 (4)). (6) Z_35 with every residue twice and all signs +. (7) The four rows of Theorem B (c), asserted; the largest quotient of the other reading of X_5; NP°/NP\\*; J's number at 26. *Not done:* any count of signings beyond (6).\n\n**The referees' counts, by their reports**")

# ---------------- parts 5 to 8
f = 'part5-8.md'
rep(f, 'Lemma J (ii), stated for "L odd, p ≠ q primes ≥ 5, p^a·q^b | L, d = p^a·q^b, k = k(d)" under NS(p, a) (I use L = d);',
    'Lemma J (ii), stated for "' + P2J + '" under NS(p, a) (I use L = d; the words are now cut from P2\'s text: referee sab found at its second look that my quotation marks held a shortened sentence);')
rep(f, 'there for the least value q + r − 4 of |O| − m + 1 over all sets of places (I found Step 2',
    'there for the least value q + r − 4 of |O| − m + 1 over the sets of places whose graph has at least two components with rows and at least two with columns (its hypothesis: "' + hyp + '"; "over all sets of places", which stood here, was untrue and came from referee sab\'s first wording, as its second report says) (I found Step 2')
rep(f, 'Proposition A7, Theorems A and B, the programs and the numbers; Remark A8.',
    'Proposition A7 (a) to (d) (the count of its (0) at a prime power is referee saa\'s), Theorem A, Theorem B (a) (the row of (b) and the lists of (c) are referee sac\'s finding, formed again by me), the programs and the numbers; Remark A8.')
rep(f, '- **What I searched**',
    "- **The referees' own at their second looks** (each is told where it stands, marked \"read by nobody\"). Referee saa: that some Direct terms are no summands of U(m) from 30 elements on, with the 82.4 per cent; the right number of its own lead (6246 signings, 4.3 per cent); that the count for the tail is a necessary condition only, that the pattern 37 needs 74 elements, and that the tail could begin at 40; that f and g can be taken whole in Remark A10 (2); the sums of Remark A10 (4) formed a second time. Referee sab: that the lists of what is given lacked P2's §2.1; the hypothesis of the counting lemma of `kconst/two`; that seventy elements are attained; that the rest of the tail beyond N = 301 is tiny; that the argument of Remark A10 (2) is for one cell. Referee sac: that the additive form was missing from the head, also in its own first wording; the share of the prime power terms in U°(m); that 512 patterns share the least size 38; that NP°(26) is below J's number.\n- **What I searched**")
rep(f, "mine and the three referees', through Lemma A2:", "mine and referees sab's and sac's, through Lemma A2 (referee saa counted prime powers only, by its second report):")
rep(f, '(NP° is 1.395 to 1.671 times NP\\* for 26 ≤ m ≤ 200)', '(NP°/NP\\* lies between 1.395 and 1.671 for 26 ≤ m ≤ 200: %s at %s, %s at %s)' % (rr[0], rr[1], rr[2], rr[3]))
rep(f, "6. **What is given** (since the revision): `kconst/one`'s Lemmas N and R as its Lemma C's proof uses them;",
    "6. **What is given** (since the revision): the additive form of the relations for g = pq (`kpairs/p2` §2.1, from `kconst/one`'s (1.3)), under Lemma A5 and so under the two-prime terms of both rows (missing from this list until the second looks; found by all three referees, each alone); c_a·c_b ≤ c_(a+b) (`quarter/two` §2); `kconst/one`'s Lemmas N and R as its Lemma C's proof uses them;")
rep(f, 'm > 200; a second program for U(m).', 'm > 200. (A second program for U(m), which this list named when the text was returned, exists since the first reports: referee sac\'s; part 7, item 7.)')

# ---------------- part 10
f = 'part10-changes.md'
rep(f, 'and by Remark A10 (2) no small count can give it.', 'and by Remark A10 (2) no count below twenty elements can give it at d = pq; for the other two-prime divisors only the counts say so.')
rep(f, 'at most 1.0560 times NP\\*(m)', 'at most 1.0561 times NP\\*(m)')
rep(f, 'the share of the prime power terms (83.0 to 91.8 per cent)', 'the quotient of the sum of the prime power terms by U(m) (83.0 to 91.8 per cent for 26 ≤ m ≤ 200; part 11 has what it is and is not)')
print('ok')
