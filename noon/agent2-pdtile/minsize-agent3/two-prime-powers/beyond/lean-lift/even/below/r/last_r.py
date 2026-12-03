# Role R, last replacements after the second looks: builds result.md from result.as-at-second-look.md (read only)
# by replacements that are each asserted to match once; quotations are cut from their files by search (line breaks
# taken out) and asserted to stand there; numbers are read from need_r.out and asserted.
import re, datetime

E = '/home/agent3/lean/lift-check/even/'
def flat(p): return ' '.join(open(p, encoding='utf-8').read().split('\n'))
def must(text, q, name):
    assert q in text, (name, q[:70])
    return q

msg = flat(E + 'below/message-r-last.txt'); ra1 = flat(E + 'below/report-referee-ra.md'); rb1 = flat(E + 'below/report-referee-rb.md')
ra2 = flat(E + 'below/report-referee-ra-2.md'); rb2 = flat(E + 'below/report-referee-rb-2.md')
j24 = flat(E + 'round24e/j24/result.final.md'); t20 = flat(E + 'round20/t20/result.final.md'); t22 = flat(E + 'round22/t22/result.final.md')

RA2 = "Statement 4 is proved as written; I went through each rule against T24's part 2 and its proof of Lemma L996 and found no step that fails."
RB2 = "Statement 4 stands in my part: by counts of my own on 8242 multisets of an even number of elements no rule was exceeded, my own table at twenty-four equals T24's printed table in 61 of 61 rows, and the cover holds for every first split of every even m from 6 to 38."
must(msg, RA2, 'message'); must(ra2, RA2, 'ra-2'); must(msg, RB2, 'message'); must(rb2, RB2, 'rb-2')
must(msg, 'the reports came back 13 and 20 minutes after the referees were asked', 'message')
must(ra2, "The author's new programs: none read.", 'ra-2'); must(ra2, 'The unchanged paragraphs were not read again.', 'ra-2')
must(rb2, "The proofs of Statement 4 I read once, whole; I did not go through T24's part 2 beside them again.", 'rb-2'); must(rb2, "The author's new programs", 'rb-2')
Q_RA1 = must(ra1, '(R0) to (R3), (R5), (R6) for an even total other than twenty-four stand nowhere as statements.', 'ra')
Q_RB1 = must(rb1, 'This text states for every number only Statement 1.', 'rb')
Q_RB1B = must(rb1, 'said of its own families only, and is true of them', 'rb')
must(t20, 'Let B have twenty elements', 'T20'); must(t22, 'Let B have twenty-two elements', 'T22')
Q_J1 = must(j24, "This is the role's full statement, and it is a GIVEN statement", 'J24')
Q_JH = must(j24, '**Theorem J24.** *Given: the ten statements (1) to (10) quoted below, each with all that its own "Given" line names.', 'J24')
Q_JC = must(j24, 'Let n be odd and B a multiset of twenty-four elements of Z_n. Then at most 3206110 of the 16777216 signings of B are bad, that is at most 501954 outside "sum 0"; and a multiset on Z_467775 has exactly 3206110 bad signings. So, given the same, β(24) = 3206110/16777216.', 'J24')

# need_r.out
nd = open('need_r.out', encoding='utf-8').read()
assert "(1) T24's table: 61 rows; rows in which a cell holds two numbers: 9" in nd
dag = re.findall(r'    \((\d+(?:, \d+)*)\): cells \[[^\]]*\]; marked with a dagger: True; Statement 4 gives the first number in all five columns: True; it gives none of the second numbers: True', nd)
assert len(dag) == 9
DAG = ', '.join('(' + x.replace(' ', '') + ')' for x in dag)
assert DAG == '(21,3), (19,5), (14,6,4), (12,8,4), (12,6,6), (10,10,4), (10,8,6), (9,9,6), (8,8,8)', DAG
assert "      (24, 2) by (R2): b(24)\n      (23, 3) by (R3): os(23)\n      (24, 1, 1) by (R5): NU(25)\n      70 first splits; every one takes NP(26); 67 take nothing else beyond the \"Given\"" in nd
for m in range(25, 39):
    line = [l for l in nd.split('\n') if l.startswith(f'    m = {m} (')][0]
    if m % 2 == 0:
        exp = [f'NP({r})' for r in range(26, m + 1, 2)] + [f'NU({r})' for r in range(25, m, 2)] + [f'b({r})' for r in range(24, m - 1)] + [f'os({r})' for r in range(23, m - 2, 2)]
    else:
        exp = [f'NP({r})' for r in range(26, m, 2)] + [f'NU({r})' for r in range(25, m + 1, 2)] + [f'b({r})' for r in range(24, m - 1)] + [f'os({r})' for r in (m - 4, m - 2) if r >= 23]
    assert line.split('): ', 1)[1] == ', '.join(exp), (m, line, exp)
assert 'os(23): by (O6) 737202, with Remark O7 701110 (oddrows_r.out), or b(23) = 947100' in nd
assert '269 rows: the (O6) number is at most the row\'s number in every one' in nd
assert 'at most one prime beside 3: Z_9, Z_15, Z_21, Z_27, Z_45, Z_63, Z_75, Z_135, Z_147, Z_225; two primes beside 3: Z_105, Z_315' in nd
assert 'planted: Z_15 (1), Z_21 (1), Z_45 (1), Z_63 (1), Z_75 (1), Z_105 (2), Z_147 (1)' in nd and 'plantedD: Z_15 (1), Z_45 (1), Z_75 (1)' in nd and 'big: Z_15 (1)' in nd
druns = re.findall(r'      (count-[\w-]+\.out): three even classes (\d+), three odd classes (\d+)', nd)
assert [d[0] for d in druns if int(d[1]) + int(d[2]) > 0] == ['count-big.out', 'count-plantedD-21-23.out'], druns
uv = [int(x) for x in re.findall(r'm=\s*\d+: patterns\s+\d+; U\(m\) =\s+(\d+);', open('psi3_r.out', encoding='utf-8').read())]
assert len(uv) == 18 and all(u % 2 == 0 for u in uv)

now = datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M UTC on %Y-%m-%d')
d = open('result.as-at-second-look.md', encoding='utf-8').read()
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

# ---- title, first sentence ----
rep('(role R of the round "below"; revised after two referees)', '(role R of the round "below"; final: revised after two referees\' reports and after their second looks)')
rep("for every even number of elements, in T24's forms, which at twenty-four elements give T24's table row by row.",
    "for every even number of elements, in T24's forms with the halves rounded down, which at twenty-four elements give the Rules' numbers of T24's table row by row.")
rep('Two referees have read Statements 1 to 3 as returned, a part each, and found no gap; Statement 4, Remark F4 and everything else added at this revision have been read by nobody.',
    'Two referees have read Statements 1 to 3 as returned, a part each, and found no gap, and at short second looks the text as revised, where Statement 4 and Remark F4 stand with both; the last replacements, made after those looks and marked where they stand, have been read by nobody.')

# ---- part 0 ----
rep('and both said that the Rules for an even number of elements stand in no text as statements for every number.',
    'and of the Rules for an even number of elements referee ra said "' + Q_RA1 + '" (of the texts that it had read; no search of all texts was made) and referee rb "' + Q_RB1 + '" (changed after referee ra\'s second look, its change 5: as at the second looks "both said that the Rules for an even number of elements stand in no text as statements for every number", which neither had said; at that look referee ra looked up how T20\'s and T22\'s statements of the Rules begin: "Let B have twenty elements", "Let B have twenty-two elements"; both stand there).')
rep('**Added at this revision, and read by nobody:** Statement 4 with its proof and tests',
    '**Added at the first revision** (as at the second looks this list was headed "read by nobody"; the next paragraph tells what the second looks read): Statement 4 with its proof and tests')
insert_before('*What is proved* (part 2 has the statements',
    '*Second looks, and the last replacements.* Both referees took a second look at the text as revised (frozen for them as `result.as-at-second-look.md`), each also reading as new what was made of the other\'s findings. Referee ra, in its words: "' + RA2 + '" Its own program gives T24\'s printed table from Statement 4 in all 61 rows; it finds its changes made and Remark F4 as it drew it, and required six changes of wording. Referee rb, in its words: "' + RB2 + '" It read Remark F4 line by line and counted it, finds its changes made, and required five changes. Neither required a number or a bound of a numbered statement to change. Each second look was short (by the coordinator\'s files the reports came back 13 and 20 minutes after the referees were asked), and each report says at its end what was not read (among it: my new programs, by both; the unchanged paragraphs, by referee ra; T24\'s part 2 beside the proofs of Statement 4, which referee rb read once). The second reports are `../report-referee-ra-2.md` and `../report-referee-rb-2.md`; the differences since those looks are `result.changes-after-second-looks.diff`. All required changes of the second reports are made (part 9, the second list). **What I changed after the second looks (the sentences of that list, Remarks T26, OS≤ and P1, and the lines marked "added after the second looks") has been read by nobody.**\n\n')
rep('and a table takes U(25), …, U(37) with that slack (added after referee rb\'s report, its change 5; the ratios are in `dpairs_r.out`).',
    'and a table takes U(25), …, U(37) as they are; whether they lie as far above the truth is not known (T24\'s "Given" has no NU(m) for m ≥ 25, and I know of none) (the ratios were added after referee rb\'s first report, its change 5, and are in `dpairs_r.out`; the last clause is changed after its second look, its change 3, in its words: as at the second looks "with that slack", which said more than is shown).')
rep('for c = 1 the clause stands in four earlier texts: part 7);', 'for c = 1 its argument stands in four earlier texts, each for one size (15, 17, 19, 21): part 7);')
rep('5. **The Rules for every even number of elements** (Statement 4; new at this revision, read by nobody):',
    '5. **The Rules for every even number of elements** (Statement 4; new at the first revision; read at the second looks by both referees):')
rep('are given by proofs that this text had ((P2), (D3), the proofs of (O5) and (O4));', 'are given by proofs that this text had ((P2), the proof of (O1), (D3), the proofs of (O5) and (O4));')
rep('Statement 4 gives T24\'s printed table in all five columns of all 61 rows (`even24_r.out`).',
    'Statement 4 gives the numbers by the Rules of T24\'s printed table in these five columns ("equal sums", "II other", "III", "N′", "row") of all 61 rows; in the nine rows where a cell holds two numbers, the first (`even24_r.out`, `need_r.out`).')
rep("referee ra's argument, written out here; read by nobody but its referee and me): a signing of four elements that is bad at an odd d has sum 0.",
    "referee ra's argument, written out here; read at the second looks by both referees): a signing of four elements that is bad at an odd d has sum 0.\n7. *Added after the second looks, each read by nobody:* Remark T26 (what the table for twenty-six to thirty-eight takes beyond the numbers of T24's \"Given\": referee rb's list, formed again by program); Remark OS≤ (the number of (O6) is at most the row's number, so os ≤ O holds for the rule's numbers at every size: referee ra's argument); Remark P1 (on a modulus with one prime p beside 3, three different class sums of one parity cost at least 4p elements: referee rb's arithmetic); and in the clause (Halves) the line that b, O and os may be taken even as well, after which every half is whole (referee ra's remark).")
rep("at twenty-four it gives T24's table, 61 rows of 61.", "at twenty-four its formulas give the Rules' numbers of T24's table, 61 rows of 61 (no count reaches 24 elements).")
line_rep('*Times* (by command):', [l for l in d.split('\n') if l.startswith('*Times* (by command):')][0] + f' The last replacements after the second looks: from 21:33 UTC on 2026-12-02 (my first command of that step, by `date` then), put together at {now}.')

# ---- part 2 ----
rep('NU(r) for odd r ≤ m − 2 (x + y, x + z in (O4), and a + 1, c + 1 in (a, c, 1) with a, c even). So for m = 25 they take, beyond the numbers of T24\'s "Given", only NU(25); from m = 27 on also b(24), …, b(m − 2), NP(26), …, NP(m − 1) and NU(25), …, NU(m − 2), which this text does not give except NU through Statement 3',
    'NU(r) for odd r ≤ m − 2 (x + y, x + z in (O4), and a + 1, c + 1 in (a, c, 1) with a, c even); and, for the rule for os with Remark O7 only, os(m − 2) and os(m − 4) (this clause added after the second looks: both referees, offered). So for m = 25 they take, beyond the numbers of T24\'s "Given", only NU(25) (and os(23) for Remark O7); from m = 27 on also b(24), …, b(m − 2), NP(26), …, NP(m − 1) and NU(25), …, NU(m − 2) (and os(m − 4), os(m − 2)), which this text does not give except NU through Statement 3')
rep('written out and checked line by line by me; read by nobody but its referee and me.**',
    'written out and checked line by line by me; read at the second looks by referee ra, who finds it as it drew it, and by referee rb, line by line and counted.**')
rep("ADDED AFTER THE REPORTS, at the coordinator's request on the word of both referees (ra's change 4, rb's point 4); read by nobody.**",
    "ADDED AFTER THE REPORTS, at the coordinator's request on the word of both referees (ra's change 4, rb's point 4); read at the second looks by both referees (part 0); its \"Given\" and its clauses (Halves) and (At twenty-four) are changed after those looks, and the changes are read by nobody.**")
rep('the fact that a single element has no bad signing; for the last clause T24\'s table and the numbers of its "Given".*',
    'the fact that a single element has no bad signing; for the clause (os): Statement 2 with (O6), Remark O7 (with Remark F4), and the numbers b(r), os(r) of T24\'s "Given" (added after referee ra\'s second look, its change 1, in its words); for the last clause T24\'s table and the numbers of its "Given".*')
HALVES = ('- (Halves) The rules take halves of: the product (O(a) − os(a))·(O(c) − os(c)) in PP, so in (R3) and in the III part of (R6); the products NP(x+y)·NP(x+z), NP(x+y)·NP(y+z), NP(x+z)·NP(y+z) in t_X, t_Y, t_Z, so in (R4), (R4′); NU(a+1) and NU(c+1) in (R5); NU(x+z), NU(x+y) and NP(y+z) in (R6). (R0), (R1), (R2) and (R6″) take no half; beside (R4), δ takes no half (the u beside it do, through t). '
    'In t_X, t_Y, t_Z, in (R5) and in (R6) each half bounds a whole number of signings and is rounded down: the pairs counted by t_X number at most half of the product; the members of N(A ∪ {u}) with one last sign, and the members of N(X ∪ Z) or of N′(Y ∪ Z) with one part given, number at most half of the set. In PP the half is subtracted: there the whole expression is rounded down (the pairs outside F_0 are a whole number, at most the expression), which rounds that half up; with that half rounded down instead the number is larger by one when the product is odd, and still a bound. '
    '(These sentences are changed after the second looks: referee rb\'s change 1, in its words with the reasons added, and referee ra\'s change 4, in its words. As at the second looks: "(R0), (R1), (R2), (R6″) and rule D take no half. Each half bounds a whole number of signings, so it is rounded down where it is not whole, as written above"; the second sentence is not true of PP.) '
    'T24 writes the halves without rounding; all numbers of its "Given" (b, NP, NU, os) are even (`even24_r.out`), so there the halves are whole. A table that takes other numbers (a U(m) of Statement 3, an NP(r) of another text) rounds as here; and since |N(A)| and |N′(A)| are even ((H)), an odd NU(r) or NP(r) may also be lowered by one. '
    '*Added after the second looks (referee ra\'s remark, and referee rb\'s like one, each its own; checked by me; read by nobody):* the same holds for b(r), O(r) and os(r): the bad signings of a multiset, those outside F_0, and those with a sum other than ±3 each form a set closed under negation, which has no fixed point, so their numbers are even and an odd bound may be lowered by one. If NP, NU, O and os are all even, every half above is whole (in PP both factors are even, so their product is divisible by 4). The t of Statement 1 and of (O3), which part 1 writes without rounding, bound whole numbers and may be rounded down alike. Given: (H). It does not reach whether the numbers of a given table are even (the U(m) of Statement 3 are, for m = 5, …, 39: asserted by `last_r.py`).')
line_rep('- (Halves) The rules take halves of:', HALVES)
rep('the columns "equal sums", "II other", "III", "N′" and "row" of T24\'s table are |E|, the bound for S′ or (R5) or (R6), the bound for III \\ F_0, NP(24) and their sum, in every one of its 61 rows (by program, part 4);',
    '|E|, the bound for S′ or (R5) or (R6), the bound for III \\ F_0, NP(24) and their sum are the numbers by the Rules in the columns "equal sums", "II other", "III", "N′" and "row" of T24\'s table (in the nine rows where a cell holds two numbers, the first), in every one of its 61 rows (by program, part 4; the nine rows, marked † there, are ' + DAG + ', counted by `need_r.py`; changed after referee ra\'s second look, its change 2, in its words);')

REMARKS = '''**Remark T26 (what the table for twenty-six to thirty-eight elements takes beyond T24's "Given"). ADDED AFTER THE SECOND LOOKS: referee rb's list (its second report, point 3 (e)), by that report its own and unread; formed again by my `need_r.py` from the formulas of Statements 2 and 4; for the table's author; read by nobody.** *Given: Statements 2 and 4 with Remark O7, for which numbers each row takes; the lists of T24's "Given": b(r) for r ≤ 23, NP(r) for even r ≤ 24, NU(r) for odd r ≤ 23, os(r) for odd r ≤ 21.* (i) *Twenty-six.* Every one of the 70 first splits takes NP(26). Beyond NP(26) and the "Given", three rows take one number each and the 67 others none: (24,2) takes b(24) (by (R2), as O(24) = b(24) − Z(24)); (23,3) takes os(23) (by (R3)); (24,1,1) takes NU(25) (by (R5)). For os(23) each of three numbers serves: 737202 by (O6), 701110 with Remark O7 (`oddrows_r.out`), or b(23) = 947100. (ii) *The sizes up to thirty-eight.* Beyond the "Given" the rows of an even m from 26 to 38 take: NP(r) for the even r from 26 to m; NU(r) for the odd r from 25 to m − 1; b(r) for 24 ≤ r ≤ m − 2; os(r) for the odd r from 23 to m − 3. The rows of an odd m from 25 to 37 take: NU(r) for the odd r from 25 to m; NP(r) for the even r from 26 to m − 1; b(r) for 24 ≤ r ≤ m − 2; and, for the rule for os with Remark O7 only, os(m − 4) and os(m − 2) where these are 23 or more. (iii) *Where each comes from.* NP(r) for r ≥ 26: the other role's text. NU(r) for odd r ≥ 25: U(r) of Statement 3. b(r) and os(r) for odd r ≥ 25: the largest row's number of Statement 2 and the largest number of (O6), with Remark O7, each size after the smaller ones (os ≤ O then holds: Remark OS≤). b(r) for even r ≥ 26: the table's own rows, each size after the smaller ones. b(24): not from this text (part 6). *What it does not reach:* no number is formed here (referee rb's numbers for twenty-five are its own and are for the table's author); beyond twenty-six the list is of sizes, not of rows; T24's lemmas for single rows of twenty-four are not counted; whether the table closes is not said.

**Remark OS≤ (the number of (O6) is at most the row's number). ADDED AFTER THE SECOND LOOKS: referee ra's argument (its second report, point 3, under (os)), by that report its own and unread; checked line by line and by program by me; read by nobody.** *Given: Statement 2 with Remark O7.* For every first split of an odd m the number of (O6) is at most the row's number of Statement 2, both formed with the same NU, NP and b. So if for every odd r O(r) is the largest row's number and os(r) the largest number of (O6), also with Remark O7, then os(r) ≤ O(r) at every size, which is what the clause (os) of Statement 4 asks. *Proof.* In (O1), (O2), (O4) and in (O5) with a, c even the two numbers are the same. In (O3) the sum over the s with |s| ≥ 3 is a part of the sum for |E|. For (a, c, 1) with a, c odd write S for the bound for S′ and R for the (R5) number: the row's number is NU(m) + min(|E| + S, R) (or one of the two), the number of (O6) is NU(m) + min(S, R − |E|), and S ≤ |E| + S, R − |E| ≤ R (also R ≥ |E|, because ⌊NU(a+1)/2⌋ ≥ Z(a+1)/2 = C(a, (a+1)/2)). With Remark O7 the row (a, c), c ∈ {2, 4}, has b(c)·os(a) in the place of b(c)·b(a), which is not more as long as os(a) ≤ b(a): induction on the size. ∎ *Counted* (`need_r.py`, with the numbers of T24's "Given" for the classes): the 269 first splits of the odd m from 3 to 23, row by row; with Remark O7 the largest number of (O6) is at most the largest row's number and at most the exact b(m) for each of these m. *What it does not reach:* a pair (O(r), os(r)) taken from two sources (an exact b(r) beside the rule's os(r), for r ≥ 25): there the clause (os) lets O(r) stand for an os(r) that is larger.

**Remark P1 (a modulus with one prime beside 3). ADDED AFTER THE SECOND LOOKS: referee rb's arithmetic (its second report, point 2), by that report its own and unread; checked line by line by me; read by nobody.** *Given: (T=).* Let n = 3^a·p^k with one prime p ≥ 5, and let B have three classes of one parity at its split level. If a signing of II(B) has three pairwise different class sums, then two of the classes have together at least 4p elements: B has at least 4p + 1 elements, so at least 21 for p = 5 (22 if the classes are even, 23 if they are odd and each has at least three). On a power of 3 there is no such signing. *Proof.* By (T=) at e = 1 the signing is bad at 3^(j_0)·e with e > 1, so e = p^i, and the slices of the three classes at a root y of order p^i are equal. For two of the classes let d_r be the difference of their signed numbers of elements in the residue r modulo p^i; then Σ_r d_r·y^r = 0. The polynomials of degree below p^i that vanish at y are the multiples g·Φ of Φ = 1 + X^(p^(i−1)) + … + X^((p−1)·p^(i−1)) with g of degree below p^(i−1), so d_r depends only on r modulo p^(i−1), and Σ_r d_r, the difference of the two class sums, is p times a whole number. The two sums have one parity, so their difference is a multiple of 2p. Three pairwise different numbers that differ by multiples of 2p: the largest and the smallest differ by at least 4p, and those two classes X, Z have x + z ≥ |σ(X)| + |σ(Z)| ≥ |σ(X) − σ(Z)| ≥ 4p. The third class is not empty. On a power of 3 only e = 1 is left. ∎ *What my counts say* (`need_r.out`, (4)): a signing of D in a row of three classes of one parity was met in two runs only, the family big (Z_15) and plantedD of 21 to 23 elements (Z_15, Z_45, Z_75). *What it does not reach:* a modulus with two primes beside 3 (Z_105 and Z_315 in my families planted and random): there seventeen elements suffice (referee rb's multiset, part 4), and there my counts met no such signing.

'''
insert_before('## 3. The proofs', REMARKS)

# ---- part 3 ----
rep('(two elements: opposite signs; four elements: (8.4))', '(two elements: opposite signs; four elements: Remark F4)')
rep('Let ε be bad at d, ζ of order d, and z_i = ε(b_i)·ζ^(b_i) for the four elements:', 'Let ε be bad at d, ζ a root of unity of order d, and z_i = ε(b_i)·ζ^(b_i) for the four elements:')
line_rep('(Halves) By the proofs:',
    '(Halves) By the proofs: in t_X "n_2(α) ≤ |N′(X ∪ Z)|/2" (proof of Statement 1), so the pairs number at most half of the product; in (R5) "exactly half of N(A ∪ {u}) has the last sign −w"; in (R6) the halves of N(X ∪ Z) and of N′(Y ∪ Z) with one part given (proof of (O4)). Each of these bounds a whole number, so the integer part of the half serves. In (R3) exactly half of the b·b′ pairs give sum 0, and that half is subtracted: the number of pairs outside F_0 is whole and at most the expression, so the integer part of the whole expression serves, which rounds the subtracted half up. |N(A)| and |N′(A)| are even by (H). (Changed after the second looks, referee rb\'s change 1: as at the second looks this paragraph ended "Each bounds a whole number, so the integer part serves", without telling the two ways apart.)')
rep('*Of what is added at this revision, read by nobody:* in Statement 4 I am least sure of the clause (Halves) (the rounding in PP: the integer part of the whole expression, not of the half alone) and of the wording of (os); the proofs of (R2), (R3) and of the III part of (R6) follow T24\'s line by line and are met by counts, with equalities. Remark F4 is short and is met by an exhaustive count on eleven moduli.',
    '*Of what was added at the first revision* (read at the second looks): in Statement 4 I was least sure of the clause (Halves), and its sentence on PP was wrong, as referee rb found (the half is subtracted there; the definition of PP and the proof of (R3) were right); it is corrected. The proofs of (R2), (R3) and of the III part of (R6) follow T24\'s line by line and are met by counts, with equalities. Remark F4 is short and is met by an exhaustive count on eleven moduli. *Of what is added after the second looks, read by nobody:* Remarks OS≤ and P1 are short and I checked each line; of Remark T26 I am least sure of (iii), the sentence on where each number comes from, which is my reading of the two statements and of the round\'s plan and no count.')

# ---- part 4 ----
rep('In my families, which have one prime beside 3, a row of three classes of one parity with such a signing needs 21 elements or more (the class sums differ by multiples of 10 or 14; my arithmetic, not a search); with two primes seventeen suffice (referee rb\'s multiset, counted below; changed after its report):',
    'Where the modulus has at most one prime beside 3 (in my families Z_9, Z_15, Z_21, Z_27, Z_45, Z_63, Z_75, Z_135, Z_147, Z_225; all of plantedD and big), a row of three classes of one parity with such a signing needs 21 elements or more (Remark P1; arithmetic, not a search); on Z_105 and Z_315, which my families planted and random also draw, the arithmetic does not hold (seventeen suffice: referee rb\'s multiset, counted below), and there my counts met no such signing (changed after referee rb\'s second look, its change 4; the list of moduli is read off my program: `need_r.out`):')
rep('So my sentence on "21 elements or more" holds for families with one prime beside 3 only, as referee rb says.',
    'So the sentence on "21 elements or more" holds only where the modulus has at most one prime beside 3 (referee rb at its first look: "' + Q_RB1B + '"; at its second look it found that my families planted and random also draw Z_105 and Z_315; changed after that look, its change 4).')
rep('### Added after the reports (programs and counts of the revision; read by nobody)', '### Added after the reports (programs and counts of the first revision; part 0 tells what the second looks formed again)')
rep('all five columns (equal sums, II other, III, N′, row) equal in 61 of 61 rows (2 rows by (R1) alone,',
    'all five columns (equal sums, II other, III, N′, row) equal in 61 of 61 rows, where in the nine rows with two numbers in a cell the first is taken, the number by the Rules (2 rows by (R1) alone,')
insert_before('## 5. Where I departed from the plan, and what the odd tables state',
    '''### Added after the second looks (read by nobody)

`need_r.py`, `need_r.out` (integers; the formulas of `rules_r.py`, `rules4_r.py`). (1) *T24's table:* 61 rows read from T24's text; in nine a cell holds two numbers, each marked † there: ''' + DAG + ''' (the cells "III" and "row", for (9,9,6) "II other" and "row"); in each of the nine Statement 4 gives the first number in all five columns and none of the second numbers (asserted). (2) *What the rows take:* for every first split of 25 to 38 elements the numbers that the formulas of Statement 2 (odd totals, with Remark O7 for os) and of Statement 4 (even totals) take, less the lists of T24's "Given": the lists of Remark T26, each size asserted against the pattern stated there by `last_r.py`. (3) *The number of (O6) against the row's number:* 269 first splits of the odd m from 3 to 23: never larger; with Remark O7 the largest is at most the largest row and at most b(m) (asserted). (4) *The moduli of my families* by their primes beside 3, read off the generators of `count_r.py`: planted Z_15, Z_21, Z_45, Z_63, Z_75, Z_147 (one) and Z_105 (two); plantedD Z_15, Z_45, Z_75; random Z_9, Z_27 (none), Z_15, Z_45, Z_75, Z_135, Z_225 (one), Z_105, Z_315 (two); big Z_15. A signing of D in a row of three classes of one parity stands in two of the seven outputs `count-*.out` only: `count-big.out` (2 and 2 multisets of three even and three odd classes) and `count-plantedD-21-23.out` (8 and 7). *Not done:* no new count of signings; Remark P1 is checked by hand, and by these earlier counts only in that they do not contradict it.

''')

# ---- part 5 ----
rep('the clause for (a, c, 1) and Remark O7 are additions of mine in this text, and I did not search T12 to T22 for them (they are not among the texts I was given); T24\'s Lemma L213 (i) is the clause for (19, 1, 1).',
    'the clause for (a, c, 1) with c ≥ 3 and Remark O7 are additions of mine; for c = 1 the argument is that of T18\'s Lemma 15s, T20\'s Lemma L173 (i), T22\'s Lemma L193 (i) and T24\'s Lemma L213 (i), each for one size (15, 17, 19, 21), looked up at the first revision (parts 6 and 7); T12 to T17 and T19 I did not open, and in T18, T20, T22 I looked up these lemmas only and made no search for Remark O7. (Changed after the second looks, both referees, each alone: as at the second looks this bullet still told the old credit, "additions of mine in this text, and I did not search T12 to T22 for them".)')

# ---- part 6 ----
rep('A table for 27 or more elements takes b(24) from there, not from here.',
    'The table takes b(24) from twenty-six elements on: its row (24,2) takes O(24) = b(24) − Z(24) by (R2), and from twenty-seven on the odd rows take b(24) by (O2) (formed by `need_r.py`: Remark T26). It takes it from the texts on twenty-four elements, not from here. T24 has only the two-sided bound quoted above, so with T24 alone the number is at most 3261692. The value 3206110 is a joined statement, Theorem J24 of `round24e/j24/result.final.md`; I opened that text for its first sentence and the head of its theorem only. Its first sentence begins "' + Q_J1 + '"; its theorem begins "' + Q_JH + '" (that "Given" goes on; I do not quote the rest) and claims: "' + Q_JC + '" Of its standing I say no more than these lines say. (Changed after referee rb\'s second look, its change 2: as at the second looks "A table for 27 or more elements takes b(24) from there, not from here", which is false. The referee\'s wording names "the joining of the note\'s section 47" for the value; I did not open the note, and the coordinator\'s message names Theorem J24.)')
insert_before('## 7. Whose is what',
    '''**Read at the last replacements** (after the second looks): the two second reports, whole; of the two first reports the sentences on the Rules for even totals and on my families, by search; T20's and T22's openings of the Rules, by search; J24's first sentence and the head of its theorem with the first sentence of its "Given" and its claim (my look-up printed more than that: its title, its first paragraph and the theorem's "Given" in cuts; I quote and use only the lines given in the item on b(24)); T24's table once more by program. Nothing of the referees' folders at this step.

''')

# ---- part 7 ----
insert_before('## 8. Files',
    '''- *At the second looks, and after them.* The referees' at their second looks, each its own and by its report unread: the list of what the table for twenty-six takes and of what the sizes up to thirty-eight take (referee rb; formed again here as Remark T26); the argument that the number of (O6) is at most the row's number (referee ra; Remark OS≤); the remark that an odd O(r) or os(r) may be lowered by one and that then every half is whole (referee ra; referee rb has the like sentence for b, O, os); the arithmetic for one prime beside 3 (referee rb; Remark P1; my own sentence as returned had the differences "by multiples of 10 or 14" for my planted families, without the general form); the reading of PP's rounding, that the subtracted half is rounded up (referee rb; the definition of PP with the integer part of the whole expression was in Statement 4 as revised); the count of nine rows with a second number in T24's table (referee ra; counted again by `need_r.py`); that the row (24,2) of twenty-six takes b(24) (referee rb); the look-up of T20's and T22's openings (referee ra). The wording of the required changes is the referees' where the text says "in its words" and the second list of part 9 "word for word". That the value for twenty-four is Theorem J24's: the coordinator's message. Mine after the second looks: the reasons added in the clause (Halves); the patterns of Remark T26 (ii) as formulas in m; the list of my families' moduli by their primes; the proofs of Remarks OS≤ and P1 as written out; `need_r.py`.

''')

# ---- parts 8, 9 ----
d = d.rstrip('\n') + '''

*Added at the last replacements:* `need_r.py` (with `fix_need.py`, which anchored one pattern: a first run had read the line of S′ "with rule D" for the line of rule D in part (4) of its output, and was repeated), `last_r.py` (with `fix_last.py`, `fix_last2.py`, `fix_last3.py`, which changed it before its first run and after my reading of the text in place; it builds this text from `result.as-at-second-look.md`; every replacement asserted to match once, every quotation to stand in its file, the lists of Remark T26 asserted against `need_r.out`); output `need_r.out` (`need_r.err` is empty).

### The second list: changes after the second looks

Every numbered change of the two second reports, with what I did; the two ask for two things in common (ra's 3 and 6 are rb's 5), made once.

*Referee ra.*
1. (Statement 4's "Given" lacks what (os) takes.) **Made word for word.**
2. ("T24's table" in (At twenty-four), the first sentence, part 0 item 5.) **Made word for word** in the clause and the first sentence; in item 5 "in these five columns" with the five named and the nine rows told; the nine rows counted by `need_r.py` and listed.
3. (Part 5, the bullet on (O6), the old credit.) **Made otherwise:** with "the argument is that of" and the sizes, as part 7 has it and referee rb words it, and with "T12 to T17 and T19 I did not open, and in T18, T20, T22 I looked up these lemmas only" in the place of the offered "T12 to T17 and T19 were not searched", which would say that T18, T20, T22 were searched.
4. ((Halves): "rule D take[s] no half".) **Made word for word.**
5. (Part 0: what both referees said of the Rules for even totals.) **Made otherwise:** each referee's own sentence of its first report is quoted, with "of the texts that it had read; no search of all texts was made" for ra's; the offered "both said that T24 states the Rules for twenty-four elements only" is not taken, because referee rb's first report does not say it. T20's and T22's openings: looked up, stand there.
6. (Proof of Remark O7: "(8.4)".) **Made word for word.**

*Referee rb.*
1. ((Halves), and the same paragraph of the proof.) **Made word for word**, with the reason for each half added (which set or product each half is of), in the clause and in the proof.
2. (Part 6, where b(24) enters and where it is taken from.) **Made otherwise:** the first sentence word for word (formed by `need_r.py`); for the source, Theorem J24 as the coordinator's message names it, quoted from its text, in the place of the offered "the joining of the note's section 47", which I did not open.
3. (Part 0, item 3: "with that slack".) **Made word for word** but for the bracket: "(T24's "Given" has no NU(m) for m ≥ 25, and I know of none)" for "(no NU(m) is known for m ≥ 25)", which I cannot say of every text.
4. (Part 4: "21 elements or more", and "as referee rb says".) **Made otherwise:** the moduli are read off my program (ten with at most one prime beside 3, where the offered list has six; Z_105 and Z_315 with two); the referee's own words of its first look are quoted in the place of "as referee rb says".
5. (Two sentences that tell the old state.) **Made** (ra's 3 and 6).

*Offered, taken* (each looked up first): "with the halves rounded down" in the first sentence; the proof of (O1) named in part 0 item 5; os(m − 2), os(m − 4) in the list after Statement 2; "a root of unity of order d" in the proof of Remark F4; "its formulas give" in the tests paragraph of part 0; "its argument stands in four earlier texts, each for one size" in part 0 item 4; that b, O, os are even too and that the t of (O3) may be rounded down alike (in the clause (Halves)); what twenty-six takes (Remark T26). *Offered, made otherwise:* the heads of Statement 4 and of Remark F4 no longer say "read by nobody"; they say what the coordinator's message tells of the second looks and no more. *Sentences outside the numbered changes that I altered:* in part 0 item 1, "its own and read by nobody" of referee rb's evaluation of the row (12,12,12) now reads "by its first report its own and unread"; the heading of the first revision's tests in part 4 no longer says "read by nobody"; the paragraph "Less sure" tells the state after the second looks; part 0's list of what the first revision added is headed otherwise. *Not taken:* a clause on what referee rb's counts reached where my part 4 says "I did not count" and "not exercised" (those sentences are about my counts and stay).

*What the referees drew at the second looks:* the list for twenty-six and the sizes up to thirty-eight: **Remark T26**; that the number of (O6) is at most the row's number: **Remark OS≤**; that odd O, os may be lowered by one and then every half is whole: **the marked line of the clause (Halves)**; the arithmetic for one prime beside 3: **Remark P1**. Each is marked "read by nobody" where it stands.

*Numbers that changed after the second looks:* none of a numbered statement. New numbers: nine (rows of T24's table with two numbers in a cell); 70, 67 and three (the first splits of twenty-six and what they take); 269 (rows of the check of Remark OS≤); 4p, 21, 22, 23 (Remark P1); ten and two (my moduli by their primes).
'''
rep('"both said that the Rules for an even number of elements stand in no text as statements for every number", which neither had said;',
    '"both said that the Rules for an even number of elements stand in no text as statements for every number", which referee rb had not said, and referee ra only of the texts that it had read;')
rep("referee rb's evaluation, its own and read by nobody, formed again by `dpairs_r.py` with the same result)",
    "referee rb's evaluation, by its first report its own and unread, formed again by `dpairs_r.py` with the same result)")
rep('the last clause is changed after its second look, its change 3, in its words: as at the second looks "with that slack"',
    'the last clause is changed after its second look, its change 3, in its words but for the bracket: as at the second looks "with that slack"')
assert '@@' not in d
open('result.md', 'w', encoding='utf-8').write(d if d.endswith('\n') else d + '\n')
print('result.md written:', len(d), 'characters;', now)
