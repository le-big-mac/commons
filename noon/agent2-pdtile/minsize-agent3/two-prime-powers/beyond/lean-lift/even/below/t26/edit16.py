# edit16.py : the last replacements, after the referees' second looks (run once; stops without writing if an anchor is missing)
p = 'text26.src.md'
s = open(p, encoding='utf-8').read()
TRACE = '''**The tracing (ADDED AFTER THE SECOND LOOKS: referee tb's, from its second look, by its report its own and read by nobody; no proof read; the eight "Given" lines below opened at their sources and cut by my `formd26.py`; read by nobody).** Statement (I) takes eight numbers of lemma texts for sixteen to twenty-four elements at divisors prime to 3: NP(16), NP(18), NP(20), NP(22), NP(24) and NU(19), NU(21), NU(23) (NU(15), NU(17) and what lies below are numbers for at most seventeen elements). *What referee tb found* (its second report, "The tracing", with a table of the eight lemmas, each with its "Given" in its text's words and what stands one level down): none of the eight takes β(18), β(20), β(22), β(24) or a table's number for eighteen or more elements, by name or through a statement that its "Given" names; N24 names two lemma numbers for eighteen and nineteen elements at divisors prime to 3 (T18's Lemma N18 (a), T19's Lemma B19), which are among the eight; by its programs the proofs of the eight lemmas and of 34 statements one level down hold no stem of a value (two hits inside the proofs of B21 and B23 are a sentence on output lines and an output block). *What I did after it:* I opened each of the eight "Given" lines at its source; they follow, each whole, cut by program (one head asserted for each). My program finds in none of the eight a stem of a value or of a table for eighteen or more elements (β(18) to β(24), b(18) to b(24), O(18) to O(24), the exact numbers, "Theorem A18" to "Theorem A24", "Corollary B18" to "Corollary B24", "joined", "as the brief gives", "Theorem J": `formd26.out`); and the lists "the numbers for few elements listed above" that B21 and B23 name end, in T21 and in T23, at "Lemma B17 (seventeen: |N| ≤ 4448)" and hold no such stem (both bullets looked at to their ends). *What the tracing reaches:* the "Given" lines of the eight lemmas (the referee's reading and mine) and of the statements that they name (the referee's alone; I did not go one level down). *What it does not reach:* no proof was read by either of us (the referee searched them for stems); what a lemma takes from a proof and not from a "Given" line; the texts for at most seventeen elements (N1, Q3, T12 to T17), which the referee did not follow and I did not open; and Theorem V (a) under J's numbers, which is another footing altogether.

@@GEN_TRACE@@

'''
SECOND = '''
### The second list: changes after the second looks

Both referees took a second look at the text as revised (`result.as-at-second-look.md`); the differences since are `result.changes-after-second-looks.diff`. Each offered wording was again looked up at its source. Everything named here as made or added has been read by nobody.

**Referee ta, required.**
1. *Part 5, "statement (I) is" free of the joined values.* **Made otherwise**, once for both reports (tb's 2): the referee's words ("not traced") were right of the text as at its look; since then referee tb has traced it, so the sentence now reads "as far as that tracing reaches", in tb's wording, with the part "The tracing" of part 6 behind it.
2. *The title.* **Made otherwise**, once for both (tb's 1): one title that names all that the head names (R's Rules with its bound U, J's numbers, the lemma texts' NP(r), NU(r) for at most twenty-four elements, the values for at most seventeen).
3. *Part 7, the caution on the plan.* **Made otherwise**: I opened the plan and quote its words; 0.96290 is the share of 3297596 at twenty-four to the nearest (the referee's arithmetic, formed again: `formd26.out`); the plan does not have the number.

**Referee tb, required.**
1. *The title.* **Made** (ta's 2).
2. *"Statement (I) is" and "no joined statement".* **Made**, in its wording at the three places ((4-I), the line under it, the remark of part 5) and in the head, after opening the eight "Given" lines; its clause "and at those of the statements they name" is told as the referee's, since I did not go one level down.
3. *"Two comparisons that no text draws".* **Made**: both places now read "in no text that the referee read", as Remark B had it.
4. *Part 0 item 2.* **Made word for word.**

**The sentences that still told the old state** (both reports): part 8 item 1 ("A referee should form the table"), part 4 test 4, part 6 (the numbering of its headings: a bridging sentence), Remark S ("two programs"), part 9 ("the one run with four"), "I did not trace" at (4-I), Remark N, part 6, part 8 item 0 and part 9 (each now tells the referee's tracing beside it), part 8 item 4 ("was not run"), and "read by nobody" at statement (I): **each made.**

**What the referees drew at their second looks, each checked** (`formd26.out`): referee tb's tracing (part 6, "The tracing"; the eight lines opened; one level down not repeated); (I) with T24's os(15), os(17) changes no number (both referees, each alone: holds); (I) without (R6″) has 1.07639 at thirty-four (referee ta: holds); the shares of the largest rows with an odd class in (I) (referee ta: hold); J's formula at sixteen alone loses thirty-eight (referee tb: holds); 0.96290 as the share of 3297596 (referee ta: holds); 540 of the 1406 rows of 25 to 38 differ between (I) and (II) (referee ta: holds; not put into the text elsewhere); that the referees' programs never ask for b(1) where mine do, in 135 rows with a class of one element, as a factor of a product that is 0 (both: so by my program's count).

**Offered, taken** (each looked up): "follows from (I) already, given what (I) is given" (tb); part 0 item 8, "needs os(21) ≤ 230416 in the row (21,2)" (tb); part 0 item 1, "and no other row overtakes them" (ta); that the coordinator's line for b(24) was searched for by referee tb in seven texts and found in none (told as its search). **Offered, not taken:** NU(3), …, NU(23) for NU(1), …, NU(23) in the head and in (4-I) (the sentence under (I) (c) has the log's list); N22's words on its one referee and the mark at "β(19)" in (4-I) (not looked up); os(3), …, os(13) in part 0 item 1.

**Numbers that changed:** none of a numbered statement, of a table or of a remark. Added: 1.07639; the seven shares of the odd-class rows in (I); 302 and the share 1.00067; 0.96290 and 0.93619 as shares at twenty-four; 4384 and 15344 as T24's os(15), os(17); 540; 135.
'''
reps = [
 # ---- the title (ta 2, tb 1)
 ('# β(m) < 1/√m for m = 26, 28, …, 38, given the Rules of R, the numbers of J and values for at most seventeen elements: the table of first splits from 18 to 38 elements, in two statements (role T26 of the round "below"; revised after two referees\' reports)',
  '# β(m) < 1/√m for m = 26, 28, …, 38, given the Rules of R with its bound U, the numbers of J, the lemma texts\' numbers NP(r), NU(r) at divisors prime to 3 for at most twenty-four elements, and the values for at most seventeen elements: the table of first splits from 18 to 38 elements, in two statements (role T26 of the round "below"; final: revised after two referees\' reports and after their second looks)'),
 # ---- the first sentence
 ('so no value for eighteen to twenty-four elements: every multiset',
  'so no value for eighteen to twenty-four elements (none taken directly; and by referee tb\'s tracing at its second look, as far as that reaches, none through the lemma texts: part 6): every multiset'),
 ('β(m) < 1/√m for the seven sizes follows from (I) already. NOT proved:', 'β(m) < 1/√m for the seven sizes follows from (I) already, given what (I) is given. NOT proved:'),
 ('the text as returned was read by two referees, a part each, who found no gap (part 0); what is changed and added after their reports, statement (I) with it, has been read by nobody.**',
  'the text as returned was read by two referees, a part each, who found no gap, and the text as revised by the same two at short second looks, where statement (I) stands with both, each having formed it again by a program of its own (part 0); the last replacements, made after those looks and listed in part 11, have been read by nobody.**'),
 # ---- part 0
 ('**Everything that is changed or added after the reports, statement (I) with its proof and tests among it, has been read by nobody.**',
  '(As at the second looks this paragraph ended: "Everything that is changed or added after the reports, statement (I) with its proof and tests among it, has been read by nobody."; the next paragraph tells what the second looks read.)\n\n'
  '*Second looks, and the last replacements.* Both referees took a second look at the text as revised (frozen for them as `result.as-at-second-look.md`), each also reading as new what was made of the other\'s findings. Referee ta, in its words: "@@Q_TA2@@" It ran its program before it opened my new tables, formed every remark about (I) again, and required three changes of wording. Referee tb, in its words: "@@Q_TB2@@" It did the tracing that the text as revised left open: by its report none of the eight lemma texts whose numbers (I) takes is given a value or a table\'s number for eighteen or more elements, at its own "Given" line or one level down (its own look-up, read by nobody; no proof read); of its own fifth change, which I had made otherwise, it says that the text is right at the source and that it was wrong; it read Remark R5 line by line; it required four changes of wording. Neither required a number or a bound of a numbered statement to change. Each second look was short (by the coordinator\'s files the reports came back 12 and 13 minutes after the referees were asked), and each report says at its end what was not read. The second reports are `../report-referee-ta-2.md` and `../report-referee-tb-2.md`; the differences since those looks are `result.changes-after-second-looks.diff`. All required changes of the second reports are made (part 11, the second list). **What I changed after the second looks (the title, the sentences of that list, the part "The tracing" of part 6 and the lines marked "added after the second looks") has been read by nobody.**'),
 ('because their largest rows take b(r) only for r ≤ 16;', 'because their largest rows take b(r) only for r ≤ 16 and no other row overtakes them;'),
 ('(the exact values that (II) takes are 57604, 219190, 836930, 3206110)', '(the values that (II) is given, four joined statements, are 57604, 219190, 836930, 3206110)'),
 ('Remark O7 lowers os(r) at every odd size and changes no X(m).\n5. **Against the plan',
  'Remark O7 lowers os(r) at every odd size and changes no X(m). (*Added after the second looks; referee ta\'s run, by its second report its own, formed again by `formd26.py`; read by nobody:* in (I) the share at thirty-four without (R6″) is 1.07639 where (II) has 1.07624; the six other shares without (R6″) and the two without rule D are the same in (I) and (II).)\n5. **Against the plan'),
 ('"with Remark O7" takes os(21) from (O6) at twenty-one (at most 230416 is needed) and not from T24\'s list, which the remark does not say;',
  '"with Remark O7" needs os(21) ≤ 230416 in the row (21,2), which (O6) at twenty-one gives and T24\'s list does not, and the remark does not say so;'),
 # ---- part 2
 ('its numbers are formed by my program and agree with the referee\'s; read by nobody.)*',
  'its numbers are formed by my program and agree with the referee\'s; read at the second looks by both referees, each of whom formed its numbers again by a program of its own (part 0); the sentences marked "after the second looks" are read by nobody.)*'),
 ('Whether the lemma texts for eighteen to twenty-four elements (NP(18), …, NP(24), NU(19), NU(21), NU(23)) are themselves given a value for eighteen or more elements I did not trace (part 6).*',
  'What the lemma texts for sixteen to twenty-four elements are themselves given I did not trace for the text as revised; referee tb did at its second look: by its report the eight lemma texts (for NP(16), …, NP(24) and NU(19), NU(21), NU(23)) take no β(r) and no table\'s number for eighteen or more elements, at their "Given" lines and at those of the statements they name (its own tracing, read by nobody; the proofs searched for the stems, not read). The eight "Given" lines I opened after it and quote in part 6 ("The tracing"); one level down I did not go.*'),
 ('no os(15), os(17), and no joined statement.*',
  'no os(15), os(17), and none of the four joined statements of (II); J\'s numbers stay given Theorem V (a) of a combination text.*'),
 ('every number of (a) and (b) is the same* (`formc26.out`).',
  'every number of (a) and (b) is the same* (`formc26.out`). *Added after the second looks (both referees, each alone, by their second reports their own; formed again by `formd26.py`; read by nobody):* with T24\'s os(15) = 4384 and os(17) = 15344 in the place of the rule\'s 3538 and 13072 no X_I(m), no b_I(r) and no os_I(r) for r ≥ 19 changes.'),
 ('**β(m) < 1/√m for the seven sizes follows from (I) already;** (II) adds only the smaller numbers.',
  '**β(m) < 1/√m for the seven sizes follows from (I) already, given what (I) is given;** (II) adds only the smaller numbers.'),
 # ---- part 4
 ("Tests 1 to 3, test 7 and the checks against R's rule D numbers are what stands against that.",
  "Tests 1 to 3, test 7, test 9 (the referees' own programs) and the checks against R's rule D numbers are what stands against that."),
 # ---- part 5
 ('carry the theorem only through rows that are far from the largest.',
  'carry the theorem only through rows that are far from the largest. *Added after the second looks (referee ta\'s run, by its second report its own; formed again by `formd26.py`; read by nobody):* the same holds in (I), where the largest row with a class of odd size is the same row at each size, with the shares 0.95086, 0.95362, 0.96459, 0.96482, 0.96422, 0.96433, 0.96417.'),
 ('are free of the joined values only through a remark each and two comparisons that no text draws (Remark B below has the comparisons, formed again). So with the four numbers the footing is not yet free of the joined values; statement (I) is.',
  'are free of the joined values only through a remark each and two comparisons that are drawn in no text that the referee read (Remark B below has the comparisons, formed again). So with the four numbers the footing is not yet free of the joined values. Statement (I) takes none of the four joined statements of (II); and by referee tb\'s tracing at its second look the eight lemma texts whose numbers it takes for sixteen to twenty-four elements take no β(r) and no table\'s number for eighteen or more elements, at their "Given" lines and at those of the statements they name: statement (I) is free of the joined values, as far as that tracing reaches (part 6, "The tracing", says what it reaches and what not). (CHANGED AFTER THE SECOND LOOKS: as at those looks "statement (I) is.", which said more than the text showed: referee ta\'s change 1 and referee tb\'s change 2; and "that no text draws", which was wider than what was searched: referee tb\'s change 3.)'),
 ('the theorem is stated from eighteen, where two programs agree.',
  'the theorem is stated from eighteen, where three programs agree (referee tb\'s, mine and, at its second look, referee ta\'s).'),
 ("(NP(16) I did not run; J's formula gives 302 at sixteen, above the 292 up to which the seven sizes close).",
  "(*added after the second looks; referee tb's run, by its second report its own, formed again by `formd26.py`; read by nobody:* J's formula at sixteen, 302 for 136, alone loses thirty-eight, with the share 1.00067, and no other size)."),
 ('Whether those lemma texts are themselves given a value for eighteen or more elements I did not trace (part 6 quotes what J24\'s Remark E6 says of N22 and N24).',
  'Whether those lemma texts are themselves given a value for eighteen or more elements I did not trace; referee tb did at its second look (part 6, "The tracing").'),
 # ---- part 6
 ('In the order of what a reader must trust;',
  '(The numbers (1) to (5) of this list are those of the "Given" as returned: (4) is (4-II) of statement (II), and (5) holds (4-I) of statement (I) and (5-II) of statement (II); the line "Which statement takes what" below says it by the numbers.) In the order of what a reader must trust;'),
 ('the two comparisons at twenty-two and twenty-four that no text draws (Remark B of part 5, formed again)',
  'the two comparisons at twenty-two and twenty-four that are drawn in no text that the referee read (Remark B of part 5, formed again; as at the second looks "that no text draws": referee tb\'s change 3)'),
 ('In (I) the three theorems and the joined values are not taken; the lemma numbers are, and I did not trace their texts.',
  'In (I) the three theorems and the joined values are not taken; the lemma numbers are, and I did not trace their texts. (So as at the second looks; referee tb has traced them since: "The tracing" below.)'),
 ('which stands in no refereed text (referee tb\'s reading, point 1; I searched no text for it).',
  'which stands in no refereed text (referee tb\'s reading, point 1; at its second look it searched J24, J18, J20, J22, T24, R and J for the theorem names and for "in the place of the numbers" and found the line in none: its search, read by nobody; I searched no text for it).'),
 ('**What I read.**', TRACE + '**What I read.**'),
 ('Not opened: the four tables for odd sizes',
  '*After the second looks:* both second reports, whole; the head line with the "Given" of each of the eight lemmas (T16\'s N16, T18\'s N18, T20\'s N20, N22\'s N22, N24\'s N24, T19\'s B19, T21\'s B21, T23\'s B23), and the bullet "The numbers for few elements" of T21 (its first 700 characters) and of T23 (whole); the plan\'s sentence on the share at twenty-four; of referee tb\'s folder the head of one program and a search for the paths of the eight texts. Not opened: the four tables for odd sizes'),
 # ---- part 7
 ('By `assemble26.py` the numbers 59092, 224768, 861204, 3297596, 44519516880 stand in none of the plan, R, J and this text as returned (a search for the digits; the coordinator\'s message says the like of its briefs).',
  'By `assemble26.py` the numbers 59092, 224768, 861204, 3297596, 44519516880 stand in none of the plan, R, J and this text as returned (a search for the digits; the coordinator\'s message says the like of its briefs). But the plan has the share of one of them (ADDED AFTER THE SECOND LOOKS: a caution of referee tb\'s first report that I had dropped; referee ta\'s change 3, with its arithmetic): its §2 says "@@Q_PLAN24@@", and 0.96290 is the share of 3297596 at twenty-four to the nearest, as 0.93619 is that of 3206110 (`formd26.out`); so the plan\'s run had the largest row by the Rules at twenty-four, and not the number in print.\n'
  '- *Added after the second looks; each the referee\'s own by its second report, formed again by `formd26.py`.* The tracing of what the eight lemma texts are given: referee tb\'s; mine is only the opening and quoting of the eight "Given" lines and the stem search of those lines. That (I) with T24\'s os(15), os(17) changes no number: both referees, each alone. The share 1.07639 of (I) at thirty-four without (R6″), the shares of the odd-class rows in (I), the reading of the plan\'s 0.96290, the count of 540 rows: referee ta\'s. J\'s formula at sixteen alone, the search for the coordinator\'s line in seven texts: referee tb\'s. The one title in the place of the two offered ones is mine.'),
 # ---- part 8
 ('0. **Statement (I) and everything else added after the reports is unread.** Two programs, referee tb\'s and mine, give its numbers; its "Given", the start of its induction (os(15), os(17) by the rule beside the b(s) of the "Given") and Remarks S and N have been read by nobody.',
  '0. **Statement (I) rests on three programs and on two short second looks.** Referee tb\'s program, mine and, at its second look, referee ta\'s give its numbers; its "Given", the start of its induction (os(15), os(17) by the rule beside the b(s) of the "Given") and Remarks S and N were read at the second looks, which were short (part 0).'),
 ('and I did not trace what their texts are given.\n1. **A reading',
  'and what their texts are given is traced by one referee only, at "Given" lines and one level down, with no proof read (part 6, "The tracing"); that tracing and all else added after the second looks is unread.\n1. **A reading'),
 ('A referee should form the table with a program of its own; the odd rows matter little',
  'Both referees have formed the table with programs of their own, (II) at their first looks and (I) at their second; the odd rows matter little'),
 ('(for (I) that variant was not run; with no os given at all its numbers are the same)',
  '(for (I) both referees ran that variant at their second looks, each alone, and my program after them: no number changes; with no os given at all its numbers are the same too)'),
 # ---- part 9
 ('say nothing about two numbers rising together, except the one run with four.',
  'say nothing about two numbers rising together, except the run with four and the joint runs of Remarks S and N (the other starts; U(r) for every NU(r); J\'s formula for four NP at once).'),
 ('Not done: the tracing of what the lemma texts are given; I ran no program of a referee.',
  'Not done by me: the tracing of what the lemma texts are given, beyond opening their eight "Given" lines after referee tb had traced them (part 6); I ran no program of a referee.'),
 # ---- part 10
 ('`result.as-returned.md`, `result.changes-after-referees.diff`, `result.after-referees.sha256`.',
  '`result.as-returned.md`, `result.changes-after-referees.diff`, `result.after-referees.sha256`. After the second looks: `formd26.py` with `formd26.out` (the referees\' runs of their second looks formed again; the eight "Given" lines), `gen-trace.md` (those eight lines as cut), `edit16.py`, `result.as-at-second-look.md`, `result.changes-after-second-looks.diff`, `result.final.sha256`.'),
]
missing = [a[:80] for a, b in reps if s.count(a) != 1]
if missing:
    print('ANCHORS NOT FOUND ONCE:')
    for m in missing:
        print('   ', m, '| count', s.count([a for a, b in reps if a[:80] == m][0]))
    raise SystemExit(1)
for a, b in reps:
    s = s.replace(a, b)
s = s.rstrip('\n') + '\n' + SECOND
open(p, 'w', encoding='utf-8').write(s)
print('edited: %d replacements, the tracing and the second list added' % len(reps))
