"""T14, last replacements after the three referees' second looks.  Makes result.md from result.as-at-second-look.md (which is
not touched): the referees' replacements, whose Old and New are READ FROM THEIR REPORTS (the stretches between back quotes
after "Old:" and "New:"), and the sentences on the readings brought up to date.  Each old stretch must stand exactly once in
the text as at the second looks and in the text being made.  Writes revision2-log.txt (every replacement, old and new),
result.changes-after-second-looks.diff and result.final.sha256."""
import re, os, sys, difflib, hashlib
D = '/home/agent3/lean/lift-check/even/fifteen/t14/'
F = '/home/agent3/lean/lift-check/even/fifteen/'
src = open(D + 'result.as-at-second-look.md').read()
REP = {k: open(F + 'report-referee-t14%s-2.md' % k).read() for k in 'abc'}

# ---------- the referees' Old -> New, from the reports
def pairs(text): return re.findall(r"Old: `([^`]*)`\s*\n\s*(?:- )?New: `([^`]*)`", text)
PA, PB, PC = pairs(REP['a']), pairs(REP['b']), pairs(REP['c'])
assert (len(PA), len(PB), len(PC)) == (4, 7, 7), (len(PA), len(PB), len(PC))
assert PA[0][0].startswith('whose level of 7 has one full group') and PA[1][0].startswith('single elements of that group') and PA[2][0].startswith('and l its one live level of 7') and PA[3][0] == '(from the table of its verdicts)'
assert PB[0][0].startswith('So a multiset on a modulus') and PB[1][0].startswith('Let B, on Z_n') and PB[2][0].startswith('so on every other modulus') and PB[3][0].startswith('(the second referee found the same') and PB[4][0].startswith('(After the reports: it is now Statement') and PB[5][0].startswith('and it lacked (F2)') and PB[6][0].startswith('Statement N12⁺; Fact Q;')
assert PC[0][0] == 'The largest met is 594.' and PC[1][0].startswith('that the numbers of the other rows') and PC[2][0].startswith('the rows with three even classes') and PC[3][0].startswith('The largest number is 614') and PC[4][0].startswith('This is attained: the referee') and PC[5][0].startswith('*Given: Lemma S6 with its proof') and PC[6][0].startswith('Split (4,1,1): the case j > j_1')

# ---------- the second verdicts and "what this second look did not read", from the reports
def line(text, start):
    ls = [l.strip() for l in text.splitlines() if l.strip().startswith(start)]; assert len(ls) == 1, (start, len(ls)); return ls[0]
VA2 = line(REP['a'], '**Verdict.** All six of my required changes').replace('**Verdict.** ', '', 1)
VB2 = line(REP['b'], 'All five required changes and the optional sixth are made')
VC2 = line(REP['c'], '**Verdict.** All seven of my required changes').replace('**Verdict.** ', '', 1)
def notread(text):
    ls = text.split('## What this second look did not read')[1].splitlines(); out = []
    for l in ls[1:]:
        if l.strip().startswith('- '): out.append(l.strip()[2:])
        elif l.strip() and out: break
    assert out; return ' '.join(out)
NA2, NB2, NC2 = notread(REP['a']), notread(REP['b']), notread(REP['c'])
# quotations of the second looks used in titles
assert '**Remark N14′: holds as written, and it is a proof.**' in REP['a'] and "this look checks the author's writing-out and is not an independent reading of the argument" in REP['a']
assert '**Statement N12⁺ with its proof: holds as written.**' in REP['a']
assert '- **(1) Holds with changes.**' in REP['b'] and '- **(2) Holds as written.**' in REP['b'] and '- **(3) Holds as written; it is a proof.**' in REP['b']
assert '**Remark 66: holds as written.**' in REP['c'] and '**Remark 66′: holds as written.**' in REP['c']
# the third referee's O4: its multiset with 596 is its lift of my multiset with 594
R596 = [103, 132, 140, 168, 213, 316, 464, 501, 508, 582, 789, 790, 856, 871]; M594 = [5, 33, 42, 46, 46, 59, 61, 78, 96, 103, 103, 114, 115, 132]
assert sorted(b % 135 for b in R596) == sorted(M594) and sorted(sum(1 for b in R596 if b % 7 == k) for k in range(7)) == [2] * 7
assert str(R596) in src and str(M594) in src

REPS = []
def rep(name, old, new): REPS.append((name, old, new))
# the required replacements, word for word
rep("first referee, second look, required 1 (word for word): the definition of N_7x", *PA[0])
rep("first referee, second look, required 2 (word for word): the item N_7x", *PA[1])
rep("second referee, second look, required 1 (word for word): Remark D' (1)", *PB[0])
rep("second referee, second look, required 2 (word for word): Remark D', first sentence", *PB[1])
rep("second referee, second look, required 3 (word for word): part 0, the short form of Remark D'", *PB[2])
rep("second referee, second look, required 4 (word for word): part 3, what the second referee counted", *PB[3])
rep("second referee, second look, required 5 (word for word): part 6, item 2", *PB[4])
rep("third referee, second look, required R1 (word for word): part 6, item 4", *PC[0])
# the offered ones: all taken, word for word
rep("first referee, second look, offered (word for word): Statement N12+, if 7 has no live level", *PA[2])
rep("first referee, second look, offered (word for word): part 8, where its example stands", *PA[3])
rep("second referee, second look, offered 6 (word for word): the bracket of the Given of Theorem A14", *PB[5])
rep("second referee, second look, offered 7 (word for word): Lemma T in the Given of Remark D'", *PB[6])
rep("third referee, second look, offered O1 (word for word): part 0", *PC[1])
rep("third referee, second look, offered O2 (word for word): Remark 66", *PC[2])
rep("third referee, second look, offered O3 (word for word): end of the proof of Theorem A14", *PC[3])
rep("third referee, second look, offered O4 (word for word): Remark 66, whose multiset", *PC[4])
rep("third referee, second look, offered O5 (word for word): Remark 66, Given", *PC[5])
rep("third referee, second look, offered O6 (word for word): proof of Remark 66", *PC[6])
# the sentences on the readings, brought up to date (my words; the verdicts and the lists in the referees' words)
rep("head note: the readings",
 "*Revised after the reports of three referees (one look each). What was changed is listed in part 8 and marked where it stands; what was added carries its mark in its title. The copy as the referees read it is `result.as-returned.md`; this text was made from it by `revise.py`, whose log of every replacement is `revision-log.txt`; the differences are in `result.changes-after-referees.diff`.*",
 "*Revised after the reports of three referees, and once more after their second looks. What was changed after the first reports is listed in part 8 and marked where it stands; what was added carries its mark in its title; the last replacements, made after the second looks, are listed at the end of part 8 (those that the referees gave word for word carry no mark in place). The copy as the referees first read it is `result.as-returned.md`; the copy as at their second looks is `result.as-at-second-look.md`. `revise.py` made the second from the first (log `revision-log.txt`, differences `result.changes-after-referees.diff`); `revise2.py` made this text from the second (log `revision2-log.txt`, differences `result.changes-after-second-looks.diff`).*")
rep("part 0: two looks each",
 "each alone and each briefed to assume that the text is wrong; one look each so far. The first read",
 "each alone and each briefed to assume that the text is wrong; two looks each, the second a short one at the changes made after the first. The first read")
rep("part 0: the second looks, their verdicts, what they did not read",
 "Their reports are `../report-referee-t14a.md`, `../report-referee-t14b.md` and `../report-referee-t14c.md`; what each did not read or check is its part 5. **The changes made after their reports (part 8; among them the added Statement N12⁺ and the Remarks N14′, D′, 66, 66′) have been read by nobody yet.**",
 "Their first reports are `../report-referee-t14a.md`, `../report-referee-t14b.md` and `../report-referee-t14c.md`; what each did not read or check at its first look is its part 5. **The changes made after those reports (part 8; among them the added Statement N12⁺ and the Remarks N14′, D′, 66, 66′) have been read by the three referees at their second looks, each for its part; the reports are `../report-referee-t14a-2.md`, `../report-referee-t14b-2.md` and `../report-referee-t14c-2.md`.** The first referee (its six changes, Remark N14′, Statement N12⁺ with its proof, the note under Lemma R14), in its words: \"" + VA2 + "\" What its second look did not read, in its words (its list run together): \"" + NA2 + "\" The second referee (its changes, Statement N12⁺ in its wording and in its use in the row (10,2,2), Remark D′), in its words: \"" + VB2 + "\" What its second look did not read, in its words (its list run together): \"" + NB2 + "\" The third referee (its seven changes, Remark 66, Remark 66′), in its words: \"" + VC2 + "\" What its second look did not read, in its words (its list run together): \"" + NC2 + "\" **The last replacements, made after those second looks (the last item of part 8), have been read by nobody.**")
rep("part 0: the paragraph on what was added",
 "proofs at the end of part 2, tests at the end of part 3; read by nobody since): Statement N12⁺",
 "proofs at the end of part 2, tests at the end of part 3; read since by the referees at their second looks: Statement N12⁺ by the first (with its proof) and the second (its wording and its use), Remark N14′ by the first, Remark D′ by the second, Remarks 66 and 66′ by the third): Statement N12⁺")
rep("title of Remark N14' (the first referee's third offered point)",
 "written in this sitting and read by nobody\", in its words), written out and checked line by line by me, tested by me (end of part 3); read by nobody since.**",
 "written in this sitting and read by nobody\", in its words), written out and checked line by line by me, tested by me (end of part 3); read since by the first referee, whose argument it is, at its second look: it read the writing-out (\"holds as written, and it is a proof\"), and says that this \"is not an independent reading of the argument\".**")
rep("title of Statement N12+",
 "in its words; in the text as returned it stood inside the proof of the row (10,2,2).**",
 "in its words; in the text as returned it stood inside the proof of the row (10,2,2). Read at the second looks by the first referee, with its proof (\"holds as written\"), and by the second, for its wording and its use in the row; the bracket \"(if 7 has none, the second form does not occur)\" was added after those looks, in the first referee's words.**")
rep("title of Remark 66",
 "nobody has read it\", in its words), written out and checked line by line by me, tested by me (end of part 3); read by nobody since.**",
 "nobody has read it\", in its words), written out and checked line by line by me, tested by me (end of part 3); read since by the third referee, whose argument it is, at its second look (\"holds as written\").**")
rep("title of Remark 66'",
 "the referee's, written out and tested by me; read by nobody since.**",
 "the referee's, written out and tested by me; read since by the third referee at its second look (\"holds as written\").**")
rep("title of Remark D'",
 "and the proof below is made from it by me), written out and checked line by line by me, tested by me (end of part 3); read by nobody since.**",
 "and the proof below is made from it by me), written out and checked line by line by me, tested by me (end of part 3); read since by the second referee at its second look: (1) \"Holds with changes\", which are its two replacements below (fourteen elements, odd moduli), (2) \"Holds as written\", (3) \"Holds as written; it is a proof\".**")
rep("part 2: the heading of the added proofs",
 "**Proofs of what was added after the referees' reports** (read by nobody yet).",
 "**Proofs of what was added after the referees' reports** (read by the referees at their second looks, each for its part: part 0).")
rep("part 6, item 11",
 "11. (Added after the reports.) What was added after the reports, read by nobody: first Remark D′ (3), whose proof I made from the second referee's sketch; then Remark N14′ and Remark 66, each a referee's argument that nobody had read, by its own words, written out by me; Remark 66′; the proof of Statement N12⁺ as I wrote it; the step that N_7c and N_7x exclude each other, on which the 22 rests.",
 "11. (Added after the reports; brought up to date after the second looks.) What was added after the reports has now been read by the referees at their second looks, each for its part (part 0): Remark D′ (3), whose proof I made from the second referee's sketch, by that referee; Remark N14′ and Remark 66, each by the referee whose argument it is and by no other reader; Remark 66′ by the third referee; the proof of Statement N12⁺ as I wrote it, and the step that N_7c and N_7x exclude each other, on which the 22 rests, by the first. Read by nobody: the last replacements, made after the second looks (the end of part 8).")
rep("part 7: readings",
 "three have read it since, one look each (part 0).",
 "three have read it since, two looks each (part 0).")
rep("part 8: its title",
 "## 8. Changes after the three referees' reports (read by nobody yet)",
 "## 8. Changes after the three referees' reports (read by the three referees at their second looks, each for its part), and the last replacements after those looks (read by nobody)")
rep("part 8: what the referees drew",
 "with its proof at the end of part 2 and its tests at the end of part 3; read by nobody).",
 "with its proof at the end of part 2 and its tests at the end of part 3; read at the second looks, each by the referee whose it is).")

LAST = r"""

**The last replacements, made after the referees' second looks (read by nobody).** The second-look reports are `../report-referee-t14a-2.md`, `../report-referee-t14b-2.md` and `../report-referee-t14c-2.md`; their verdicts, and what each did not read, are quoted in part 0. The replacements were made by `revise2.py` from `result.as-at-second-look.md` (read-only), each old stretch asserted to stand exactly once; the Old and New of the referees' replacements are read by the program from their reports; the log is `revision2-log.txt`, the differences are `result.changes-after-second-looks.diff`.
- *Required, made word for word.* The first referee's 1 (the definition of N_7x: "exactly one full group, and that group has a single element"; its own loose wording, which as it stood let N_7x hold N_7c's signings) and 2 (the item N_7x now names "the one full group at level l of 7"). The second referee's 1 and 2 (Remark D′ (1) and its first sentence: "of fourteen elements", "odd"; without them (1) was false for even moduli), 3 (the short form of Remark D′ in part 0), 4 (part 3: what the second referee counted, for which family, at which look), 5 (part 6, item 2: what each of the two referees did about the point). The third referee's R1 (part 6, item 4: "The largest met is 594." had been made false by Remark 66).
- *Offered, all taken.* Word for word: the first referee's bracket in Statement N12⁺ for the case that 7 has no live level, and its bracket in this part on where its example on Z_75 stands; the second referee's 6 (the bracket of the "Given" of Theorem A14) and 7 (Lemma T in the "Given" of Remark D′); the third referee's O1 (part 0), O2 ("the other rows with three even classes"), O3 (the end of the proof of Theorem A14), O4 (its multiset with 596 is its lift of my multiset with 594: `revise2.py` checks that it reduces to that multiset modulo 135 and has two elements in each class modulo 7), O5 (the "Given" of Remark 66), O6 (the proof of Remark 66 names Lemma S6 (a)). In my words, as the first referee asked without giving words: the title of Remark N14′ now says that the first referee read the writing-out at its second look.
- *Brought up to date* (my words; the verdicts and the lists in the referees' words): every sentence that said "one look each", or "read by nobody" of what was changed after the first reports: the note under the title; part 0 (the readings, with the second verdicts and what each second look did not read; the paragraph "Added after the reports"); the titles of Statement N12⁺ and of the Remarks N14′, D′, 66, 66′; the heading of the added proofs in part 2; part 6, item 11; part 7 ("two looks each"); the title of this part and its sentence on what the referees drew.
- Nothing else is changed. No number changes, and no test was added or run again."""

# ---------- apply, log, write
out = src; log = []
for name, old, new in REPS:
    k = src.count(old); assert k == 1, (name, 'old stretch stands %d times in the text as at the second looks' % k)
    k2 = out.count(old); assert k2 == 1, (name, 'old stretch stands %d times in the text being made' % k2)
    out = out.replace(old, new); log.append((name, old, new))
out = out.rstrip('\n') + LAST + '\n'
# what must not be left
assert 'one look each' not in out.replace(LAST, '')      # the last item of part 8 quotes the phrase
left = [m.start() for m in re.finditer('read by nobody', out)]
open(D + 'result.md', 'w').write(out)
with open(D + 'revision2-log.txt', 'w') as f:
    f.write('revise2.py: %d replacements made in result.as-at-second-look.md (sha256 %s), each old stretch found exactly once; then the last item of part 8 appended.\n' % (len(log), hashlib.sha256(src.encode()).hexdigest()))
    for i, (name, old, new) in enumerate(log, 1):
        f.write('\n===== replacement %d: %s\n----- old (%d characters):\n%s\n----- new (%d characters):\n%s\n' % (i, name, len(old), old, len(new), new))
    f.write('\n===== appended at the end of part 8 (%d characters)\n%s\n' % (len(LAST), LAST))
a = src.splitlines(keepends=True); b = out.splitlines(keepends=True)
diff = list(difflib.unified_diff(a, b, 'result.as-at-second-look.md', 'result.md', n=0))
open(D + 'result.changes-after-second-looks.diff', 'w').write(''.join(diff))
h = hashlib.sha256(open(D + 'result.md', 'rb').read()).hexdigest()
open(D + 'result.final.sha256', 'w').write('%s  result.md\n' % h)
print('result.md written: %d characters (as at the second looks: %d); replacements %d; "read by nobody" still stands %d times; sha256 %s' % (len(out), len(src), len(log), len(left), h))
for p in left: print('   ...%s...' % out[max(0, p - 110):p + 60].replace('\n', ' // '))
