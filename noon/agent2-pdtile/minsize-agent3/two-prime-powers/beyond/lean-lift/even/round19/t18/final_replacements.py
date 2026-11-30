"""T18: the last replacements, after the three referees' second looks.  No counting.  Run through the cap script.
The referees' replacements are parsed from their reports (Old and New word for word) and each Old is asserted to
stand exactly once; the places that two reports touch and the sentences about the readings are written here."""
import re, hashlib, datetime, subprocess
R = '/home/agent3/lean/lift-check/even/round19/'
s0 = open('result.as-at-second-look.md').read()
assert hashlib.sha256(open('result.md', 'rb').read()).hexdigest() == hashlib.sha256(s0.encode()).hexdigest()
def unquote(x):
    x = x.strip()
    if x.startswith('``'): return x[2:x.rindex('``')]
    assert x.startswith('`'), x[:40]
    return x[1:x.rindex('`')]
def parse(path, headre):
    out = {}; lab = None; text = open(path).read()
    for line in text.splitlines():
        m = re.match(headre, line)
        if m: lab = m.group(1); out.setdefault(lab, []); continue
        if lab and line.startswith('- Old: '): out[lab].append([unquote(line[7:]), None])
        if lab and line.startswith('- New: ') and out[lab] and out[lab][-1][1] is None and line[7:].lstrip().startswith('`'): out[lab][-1][1] = unquote(line[7:])
    return out, text.replace('**', '')
A, ta = parse(R + 'report-referee-t18a-2.md', r'^\*\*(R\d+), (?:REQUIRED|OFFERED)\*\*')
B, tb = parse(R + 'report-referee-t18b-2.md', r'^\*\*(R\d+), (?:REQUIRED|OFFERED)\*\*')
C, tc = parse(R + 'report-referee-t18c-2.md', r'^([RO]\d+)\. ')
assert sorted(A) == ['R1', 'R2', 'R3', 'R4', 'R5', 'R6'] and sorted(B) == ['R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'R7', 'R8'] and len(B['R8']) == 2
assert sorted(C, key=lambda k: (k[0], int(k[1:]))) == ['O1', 'O2', 'O3', 'O4', 'O5', 'O6', 'O7', 'O8', 'O9', 'O10', 'O11', 'R1', 'R2', 'R3', 'R4', 'R5', 'R6']
log = []
for name, D in (('first', A), ('second', B), ('third', C)):
    for lab, pairs in D.items():
        for old, new in pairs:
            assert s0.count(old) == 1, (name, lab, s0.count(old), old[:60])
s = s0
def rep(old, new, why):
    global s
    assert s.count(old) == 1, (why, s.count(old), old[:70]); s = s.replace(old, new); log.append(why)
for name, D, labs in (('first', A, ['R1', 'R2', 'R3', 'R4', 'R5', 'R6']), ('second', B, ['R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'R7', 'R8']),
                      ('third', C, ['R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'O1', 'O2', 'O3', 'O4', 'O6', 'O7', 'O8'])):
    for lab in labs:
        for old, new in D[lab]:
            assert new is not None, (name, lab); rep(old, new, '%s report %s, word for word' % (name, lab))
# ---- the third report's O5, after the first report's R3
o5old, o5new = C['O5'][0]; br = o5new[o5new.index('(the 4158'):o5new.rindex(')') + 1]
rep('(a) rests on statements only, and at most', '(a) rests on statements only ' + br + ', and at most', "third report O5: its bracket put after the first report R3's \"(a) rests on statements only\"")
# ---- quotations: each must stand in its report (bold marks removed)
def q(text, quote):
    assert quote in text, quote[:60]; return '"' + quote + '"'
third_words = {}
for lab in ('O9', 'O10', 'O11'):
    line = [l for l in open(R + 'report-referee-t18c-2.md').read().splitlines() if l.startswith('- New: ') and 'read since by the third referee' in l and l in open(R + 'report-referee-t18c-2.md').read().split(lab + '.')[1].split('\n\n')[0]][0]
    third_words[lab] = line[line.index('("') + 1:line.index('")') + 1]
for lab, key in (('O9', '8316 and 5592 recomputed'), ('O10', 'largest 976 at (6,2,2) alone'), ('O11', 'largest 816 at (4,2,2) alone')): assert key in third_words[lab]
heads = [
 ('(its change 1 (a)); of its three lemmas it says "written once and read by nobody; they need a reader before the table is changed"; written out and checked line by line by me; tested by me (part 3); READ BY NOBODY ELSE.',
  '(its change 1 (a)); of its three lemmas it says "written once and read by nobody; they need a reader before the table is changed"; written out and checked line by line by me; tested by me (part 3); read since, as new, by the first referee at its second look (' + q(ta, '(a) holds.') + ' and ' + q(ta, '(b) holds.') + '): an independent reading; and by the third referee, whose argument it is, at its second look (' + third_words['O9'] + '); by its word this is not an independent reading. (At the second looks this head ended "READ BY NOBODY ELSE".)', 'head of Lemma L153 (third report O9, with the first referee\'s reading)'),
 ('(its change 1 (b)); written out and checked case by case by me; tested by me (part 3); READ BY NOBODY ELSE.',
  '(its change 1 (b)); written out and checked case by case by me; tested by me (part 3); read since, as new, by the second referee at its second look (' + q(tb, 'Lemma P106: holds.') + '): an independent reading; and by the third referee, whose argument it is, at its second look (' + third_words['O10'] + '); by its word this is not an independent reading. (At the second looks this head ended "READ BY NOBODY ELSE".)', 'head of Lemma P106 (third report O10, with the second referee\'s reading)'),
 ('(its change 1 (c)); written out and checked case by case by me; tested by me (part 3); READ BY NOBODY ELSE.',
  '(its change 1 (c)); written out and checked case by case by me; tested by me (part 3); read since, as new, by the second referee at its second look (' + q(tb, 'Lemma P88: holds.') + '): an independent reading; and by the third referee, whose argument it is, at its second look (' + third_words['O11'] + '); by its word this is not an independent reading. (At the second looks this head ended "READ BY NOBODY ELSE".)', 'head of Lemma P88 (third report O11, with the second referee\'s reading)'),
 ('tested by me (part 3, the tests added after the reports); read by nobody else.**',
  'tested by me (part 3, the tests added after the reports); read since by the first referee, whose argument it is, at its second look (' + q(ta, 'Remark C18′ (252): holds; a proof as written.') + '; of its check: ' + q(ta, 'That is 50050 multisets; the largest value is 252, met once.') + '), which is not an independent reading (at the second looks: "read by nobody else").**', 'head of Remark C18′'),
 ('written out and checked by me; tested by me (part 3); read by nobody else.**',
  'written out and checked by me; tested by me (part 3); read since by the first referee, whose statements they are, at its second look (' + q(ta, 'Remark N18′ (i): holds, and the author\'s addition "nor 141 to 159" is right.') + ' ' + q(ta, 'Remark N18′ (ii): holds.') + ' ' + q(ta, 'Remark N18′ (iii): holds, in both directions.') + '), which is not an independent reading; the list behind (i) was recomputed by the second referee as well (part 0) (at the second looks: "read by nobody else").**', 'head of Remark N18′'),
 ('checked line by line by me; tested by me (part 3); read by nobody else.**',
  'checked line by line by me; tested by me (part 3); read since at the second looks: by the second referee, whose change 4 the road to 384 and 536 is (' + q(tb, 'Remark E666′: holds; a proof as written.') + ' Of that road: ' + q(tb, 'It has now been read by me, its originator, and by nobody else.') + '), and by the first referee for the part that rests on its numbers (' + q(ta, 'Remark E666′: 508 follows as written') + '; ' + q(ta, "I did not referee the second referee's road itself.") + ') (at the second looks: "read by nobody else").**', 'head of Remark E666′'),
 ('the multisets recounted by me (part 3); read by nobody else.**',
  'the multisets recounted by me (part 3); read since by the second referee, whose section 5 it is, at its second look (' + q(tb, 'Corollary M′: holds; a proof as written.') + '), which is not an independent reading (at the second looks: "read by nobody else").**', 'head of Corollary M′'),
 ('and they rest on these three lemmas, which are the third referee\'s, written out by me, and read so far by nobody else):',
  'and they rest on these three lemmas, which are the third referee\'s, written out by me, and read since, as new, by the first referee (Lemma L153) and by the second (Lemmas P106 and P88) at their second looks, each with "holds" (part 0); at the second looks this note said "read so far by nobody else"):', 'the † note of Theorem A18'),
 ('the new upper end rests on Lemmas L153 (a), P106 and P88.)',
  'the new upper end rests on Lemmas L153 (a), P106 and P88, which the first and the second referee have since read as new and found to hold: part 0.)', "Corollary B18's bracket"),
 ('**Tests added after the three reports** (all exact, with `lib18.py`; read by nobody).',
  '**Tests added after the three reports** (all exact, with `lib18.py`; at the second looks this head said "read by nobody"; the referees have since read the heads of these blocks and a few lines of the outputs, not the programs: part 0, what the second looks did not read).', 'head of the added tests in part 3'),
 ('but an author checking a referee\'s lemma is not a reading.',
  'but an author checking a referee\'s lemma is not a reading. (Since then the first referee has read Lemma L153 as new and the second referee Lemmas P106 and P88, and each found them to hold; their own counts, like mine, probe the constants "from below only", and 5592 and 8316 "only from far below": part 0. At the second looks this item called the lemmas unread.)', 'part 6, item 0 (the three lemmas)'),
 ('Remark C18′, Remark N18′, Remark E666′ and Corollary M′ are also unread; no number of a theorem rests on them.',
  'Remark C18′, Remark N18′, Remark E666′ and Corollary M′ have been read at the second looks by the referees whose statements they are, and Remark E666′ and the list behind Remark N18′ (i) in part by the other of the two (part 0; at the second looks: "are also unread"); no number of a theorem rests on them.', 'part 6, item 0 (the remarks)'),
 ("## 8. Changes after the three referees' reports (read by nobody)",
  "## 8. Changes after the three referees' reports (read by the three referees at their second looks, each for its part), and the last replacements after those looks (read by nobody)", 'heading of part 8'),
 ("These rest on Lemmas L153 (a), P106, P88, the third referee's, unread.",
  "These rest on Lemmas L153 (a), P106, P88, the third referee's, unread when this was written, and read since as new by the first referee (L153) and the second (P106, P88): part 0.", 'part 8, the numbers that changed'),
 ('*Revised after the reports of three referees. What was changed is listed in part 8 and marked where it stands; what was added carries its mark in its head. The copy as the referees read it is `result.as-returned.md`; the differences are in `result.changes-after-referees.diff`.*',
  '*Revised after the reports of three referees, and once more after their second looks. What was changed after the first reports is listed in part 8 and marked where it stands; what was added carries its mark in its head; the last replacements, made after the second looks, are listed at the end of part 8 (those that the referees gave word for word carry no mark in place). The copy as the referees first read it is `result.as-returned.md`; the copy as at the second looks is `result.as-at-second-look.md`; the differences are in `result.changes-after-referees.diff` and `result.changes-after-second-looks.diff`.*', 'the line under the title'),
 ('have read the text as returned, one look each so far.',
  'have read the text; two looks each: the first at the text as returned (`result.as-returned.md`), the second, a short one, at the text as revised after their reports (`result.as-at-second-look.md`). (At the second looks this read "have read the text as returned, one look each so far".) **First looks.**', 'part 0: two looks'),
]
for old, new, why in heads: rep(old, new, 'by hand: ' + why)
def notread(text, stop, skip=None):
    sec = text.split('## What this second look did not read')[1]; out = []
    for l in sec.splitlines():
        if l.startswith(stop): break
        if l.startswith('- ') and not (skip and skip in l): out.append(l[2:].strip())
    assert len(out) >= 4; return ' '.join(out)
nrA = notread(ta, 'Nothing of mine'); nrB = notread(tb, 'Process:'); nrC = notread(tc, 'New files in', 'One slip of mine')
second = ('**Second looks.** What I changed and added after those reports (part 8) has been read by the three referees at their second looks; their reports are `../report-referee-t18a-2.md`, `../report-referee-t18b-2.md`, `../report-referee-t18c-2.md`. (At the second looks this sentence said that it "has been read by nobody".) The first referee (its six changes; Remarks C18′ and N18′; the part of Remark E666′ that rests on its numbers; and, as new, Lemma L153), in its words: '
  + q(ta, "No point fails: all six changes are in, the three remarks and Lemma L153 are proofs as written, and 508 follows. The one error this look found is mine: my first-look change 3 was wrong in part, because I had not read the paragraph of part 3 that already held `test_c18b.py`.") + ' and ' + q(ta, "Yes: after R1 to R3 the Tools, Fact E, Lemmas A13, C18 and N18 with Remarks C18′ and N18′ may stand as they are.")
  + ' The second referee (its five changes; Remark E666′ and Corollary M′; and, as new, Lemmas P106 and P88), in its words: ' + q(tb, "My five changes are made, Remark E666′ and Corollary M′ are proofs as written, and Lemmas P106 and P88 hold with every quoted number standing at its source. Three replacements are required: two correct wording that came from my own first report, one a sentence of part 0. No statement or number changes.") + ' and ' + q(tb, "After R1, R2 and R4 my part may stand as it is, and Lemmas P106 and P88 may stand as they are.")
  + ' The third referee (its five changes; the table as it now stands; its own three lemmas as I wrote them out), in its words: ' + q(tc, "My part may stand after six required replacements, all in sentences about the open rows and in credits; no statement, proof or number of my part needs changing.") + ' and, of the three lemmas, ' + q(tc, "Hold: they are my arguments, rightly told and complete.") + ' ' + q(tc, "This is not an independent reading.")
  + ' **Read by a referee other than the one that drew them:** Lemma L153 by the first referee (' + q(ta, '(a) holds.') + ' and ' + q(ta, '(b) holds.') + '); Lemmas P106 and P88 by the second (' + q(tb, 'Lemma P106: holds.') + ' and ' + q(tb, 'Lemma P88: holds.') + '); of Remark E666′ the part that rests on the first referee\'s numbers, 450, 428 and 508, by the first (' + q(ta, 'Remark E666′: 508 follows as written') + '; ' + q(ta, "I did not referee the second referee's road itself.") + '); and the list behind Remark N18′ (i) was recomputed by the second referee (' + q(tb, 'the same eleven values between 130 and 260, none in 141 to 159 or 163 to 168') + '; ' + q(tb, 'I did not referee the extension of the proof of N18 (d) to them.') + '). For the other added pieces (Remarks C18′ and N18′, the first referee\'s; the road to 384 and 536 in Remark E666′ and Corollary M′, the second referee\'s; and the third referee\'s reading of its own three lemmas) a statement that a referee drew and that I wrote out was read at the second look by that same referee: that is not an independent reading.'
  + ' **What the tests of the three row lemmas show and do not show**, in the referees\' words: the second referee, after its own counts of pairs of classes for Lemmas P106 and P88 (largest numbers met 864 and 752, against 976 and 816): ' + q(tb, "So my tests, like the author's, probe the constants from below only.") + ' The first referee, after its counts for Lemma L153: ' + q(ta, 'So 5592 and 8316 are probed only from far below; the case bounds 2404 and 3500 are met or nearly met.')
  + ' **What the second looks did not read**, in their words (each list run together; the third without its line on a slip of its own). The first: "' + nrA + '" The second: "' + nrB + '" The third: "' + nrC + '"'
  + ' **The last replacements, made after those second looks (the last item of part 8), have been read by nobody.**')
i = s.index('**What I have changed and added after these reports (part 8) has been read by nobody.**'); j = s.index('and a referee should read these three lemmas as new.') + len('and a referee should read these three lemmas as new.')
assert s.count('and a referee should read these three lemmas as new.') == 1
s = s[:i] + second + s[j:]; log.append('by hand: part 0, the paragraph on what was added (now "Second looks")')
now = datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M')
rep('(by command, when this text was put together).\n', '(by command, when the text as at the second looks was put together). The last replacements after the second looks were made at ' + now + ' UTC (by command).\n', 'by hand: part 0, the time of the last replacements')
last = '''
**The last replacements, after the three referees' second looks (read by nobody).** Made by `final_replacements.py`, which reads each Old and New from the reports `../report-referee-t18a-2.md`, `../report-referee-t18b-2.md`, `../report-referee-t18c-2.md` and asserts that each Old stands exactly once; the differences are in `result.changes-after-second-looks.diff`.
- **Required, each word for word:** the first referee's R1 (part 0: what its first look had not read), R2 (part 3: its change 3 held of `test_c18.py` only) and R3 (Lemma L153: the row needs (R0), (R1) and Lemma N18 beside (a)); the second referee's R1 (which four of the seven clauses of Lemma N12 come from its paragraph "Exactness"), R2 (part 5: the proof of Lemma K6 goes case for case as T14's proof of its Lemma S6) and R4 (part 0: what the second and the third referee each confirmed of the multiset with 57594); the third referee's R1 and R2 (Remark M and part 7: (14,2,2) and (10,4,4) need pieces taken together, (8,6,4) is not shown to need it), R3 (the credit of (R5): the same formula, not word for word), R4 (what it searched for Lemma 15s), R5 and R6 (whose the two multisets of the row (14,2,2) are).
- **Offered, all taken, each word for word:** the first referee's R4 (254 is not attained), R5 (who read T15's Remark S′; I looked the quoted line up in T15's third referee's second look, where it stands) and R6 (part 8: its change 3 and `test_c18b.py`); the second referee's R3 (part 4), R5 ((F2) in the "Given" of Remark E666′), R6 (the "Given" of Corollary M′), R7 (an error of 15 pairs) and R8 (the "Given" of Lemmas P106 and P88 for their rows); the third referee's O1 to O8 (O5 as said next).
- **Three places written by me, because two reports touch the same words.** In the statement of Lemma L153 the first referee's R3 is made word for word and the bracket of the third referee's O5 follows its "(a) rests on statements only". The heads of Lemmas L153, P106 and P88 say both readings: the independent one (the first referee for L153, the second for P106 and P88, with "holds" in their words) and the third referee's own, in the words of its O9, O10, O11. In this part the first referee's R6 and the third's O7 stand in one sentence, one after the other; both fit.
- **Brought up to date by me** (each with what it said at the second looks): the line under the title; in part 0 "one look each so far" and the paragraph on what was added, which is now the account of the second looks (the verdicts in the referees' words; which added pieces were read by a referee other than the one that drew them; what the tests of the three row lemmas show; what each second look did not read; that these last replacements are unread), and the time of these replacements; the heads of Remarks C18′, N18′, E666′ and of Corollary M′; the † note of Theorem A18 and Corollary B18's bracket; the head of the added tests in part 3; item 0 of part 6; the heading of this part and its sentence on the three lemmas.
- Nothing else changed: no statement, no proof, no number.
'''
s = s.rstrip('\n') + '\n' + last
open('result.md', 'w').write(s)
h = hashlib.sha256(s.encode()).hexdigest(); open('result.final.sha256', 'w').write(h + '  result.md\n')
d = subprocess.run(['diff', '-u', 'result.as-at-second-look.md', 'result.md'], capture_output=True, text=True).stdout
open('result.changes-after-second-looks.diff', 'w').write(d)
open('final_replacements.log', 'w').write('\n'.join(log) + '\n')
print(len(log), 'replacements;', 'sha256', h[:16], '; diff lines', d.count('\n'), '; time', now)
