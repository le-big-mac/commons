"""Role K21.  The last replacements, after the referee's second look (round21/report-referee-k21-2.md): R1 to R5 (the
standings, with the referee's words where they are still true and the coordinator's facts where they are not), O1 to
O5 (taken word for word, copied from the report by this program), the marks "read by nobody" brought up to date, a
list in part 8.  Run once on the text as at the second look (asserted by its sha256)."""
import re, hashlib, subprocess, glob
R = '/home/agent3/lean/lift-check/even/round21/'
t = open('result.md').read()
assert hashlib.sha256(t.encode()).hexdigest() == hashlib.sha256(open('result.as-at-second-look.md').read().encode()).hexdigest()
r2 = open(R + 'report-referee-k21-2.md').read(); rb = open(R + 'report-referee-t21b.md').read()
def rep(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90])
    t = t.replace(old, new)
def get(label):
    seg = r2[r2.index('**' + label + ', '):]; seg = seg[:seg.index('\n\n')]
    m = re.search(r'Old: (``|`)(.*?)\1\nNew: (``|`)(.*?)\3\s*$', seg, re.S); assert m, label
    return m.group(2), m.group(4)
for q in ('Nothing fails.', 'No number of a numbered statement changed.', 'With R1 to R5 made, the text may stand as it is.', '(A3′): holds.', 'The proof by (A2) is right and shorter than T21\'s Step 0',
          'Remark A′: holds.', 'I read the parity argument as new.', '74411 cases', 'Proposition 5′: holds.', 'This is not an independent reading; the argument is mine.', 'Remark F: holds with replacements',
          'Each "equal", "compatible" and "one list" is right, against T21 as returned and against T21 as revised.', '(1) My changes 1 to 6: holds', 'by hand and read by nobody',
          'All 183 lines in the code blocks stand whole in the author\'s output files', 'I ran none of them'):
    assert q in r2, q
assert 'which is also met' in rb
now = subprocess.run(['date', '-u', '+%H:%M UTC on %d %B %Y'], capture_output=True, text=True).stdout.strip()
out = lambda name: open(name).read().rstrip('\n')
# ---------------------------------------------------------------- R1 to R5: the Old of the report, my New
NEW = {
 'R1': 'my Theorem 1 has been read by one referee, two looks, who found no gap; O21\'s Theorem O has since been read by one referee, two looks, who found no gap; its author is making its last replacements now, and it rests by its own account on quoted statements of earlier texts. So this second road to the value is as good as its two halves, each read by one referee, and no better.',
 'R2': '(three referees, one part each, two looks each, and the first and the second a third, very short one; no point failed at any look; revised after the first looks, replacements after the later ones), whose first three cases',
 'R3': 'which was read by three referees, one part each, none of whom found a gap in its part, was revised after their reports (`round21/t21/result.as-at-second-look.md`) and has had three second looks and, from its first and its second referee, a third, very short one (at two "Given" lines and at a few sentences that came in at the second looks), with no point failed at any look; and O21 (every multiset outside the setting M; `round21/o21/result.as-returned.md`), which has since been read by one referee, two looks, who found no gap in its Theorem O (at the second look: "All four points hold."; what O21 added after its referee\'s report, its Statements 11 to 16 and its Remarks E6, E7 and F, has been read by nobody but its author and that referee). Each of the three authors is making its last replacements now; no final file exists yet. (The standings in this sentence are the coordinator\'s, from its messages; of the reports on O21 I have opened none.) The comparison below was made with T21 AS RETURNED; my referee\'s second look held it against T21 as revised and found every "equal", "compatible" and "one list" still right.',
 'R4': 'against T21 (the full statement; read by three referees, one part each, two looks each and from two of them a third, very short one, no point failed at any look; revised after the first looks, with replacements after the later ones; and by my referee\'s second look the comparison holds against the revised text as well) **no conflict**',
 'R5': 'With O21\'s Theorem O (at most 245760 outside the setting M; read since by one referee, two looks, no gap found) my Theorem 1 gives **β(21) = 248462/2097152 = 124231/1048576, GIVEN that theorem**, a second road beside T21\'s, as good as its two halves, each read by one referee;',
}
for lab in ('R1', 'R2', 'R3', 'R4', 'R5'):
    old, _ = get(lab); rep(old, NEW[lab])
# ---------------------------------------------------------------- O1 to O5: word for word from the report, with what I add after
ADD = {
 'O1': ' (Added with this replacement: I checked the argument line by line and every step holds; that makes me its one reader, and no referee has read it. A program of mine asserts the bound: `nd21c.py`, the end of part 3. Of where 247554 is met I can vouch for my own run and for my referee\'s `z278.out`; of the counts of T21\'s referees I have read only the second\'s sentence "which is also met".)',
 'O2': ' (Item 8 is my referee\'s, in its words; I checked by `grep` that the statements it names stand in T21\'s revised text, and read none of their proofs.)',
 'O3': ' (Of that sentence, the half on the first referee of T21 is my referee\'s account of a report that I have not seen.)',
 'O4': '',
 'O5': '',
}
for lab in ('O1', 'O2', 'O3', 'O4', 'O5'):
    old, new = get(lab)
    if lab == 'O5': rep(old, new)
    else: rep(old, new + ADD[lab])
# ---------------------------------------------------------------- the other marks, brought up to date
rep('has read the text as returned (`result.as-returned.md`), one look so far. In its words:',
    'has read the text, two looks so far: the first at the text as returned (`result.as-returned.md`), the second, a short one, at the text as revised after its report (`result.as-at-second-look.md`). At the first look, in its words:')
rep('Its report is `round21/report-referee-k21.md`; what it did not read or check is in its part 5.',
    'Its report is `round21/report-referee-k21.md`; what it did not read or check is in its part 5. At the second look, in its words: "Nothing fails." "No number of a numbered statement changed." "With R1 to R5 made, the text may stand as it is." Its second report is `round21/report-referee-k21-2.md`; what that look did not read or do is in its last section (it read and ran none of my new programs).')
rep('No number of a numbered statement as returned changed. *Proved*,',
    'No number of a numbered statement as returned changed. **What I changed after that second look (the last list of part 8: the standings R1 to R5 brought up to date, the offered O1 to O5 taken, these marks) has been read by no referee as made.** *Proved*,')
rep('written out and tested by me (part 3); read by nobody.**',
    'written out and tested by me (part 3); read since by the referee at its second look ("(A3′): holds." "The proof by (A2) is right and shorter than T21\'s Step 0"; it made no count of its own for it).**')
rep('the argument by parity is mine; asserted by a program of mine (part 3); read by nobody.**',
    'the argument by parity is mine; asserted by a program of mine (part 3); read since by the referee at its second look ("Remark A′: holds." "I read the parity argument as new."; with a check of its own over 74411 cases).**')
rep('no statement above leans on the two other texts, and I have not refereed them; read by nobody.**',
    'no statement above leans on the two other texts, and I have not refereed them; read since by my referee at its second look ("Remark F: holds with replacements"; "Each "equal", "compatible" and "one list" is right, against T21 as returned and against T21 as revised."); the replacements made after that look, item 8 among them, have been read by no referee as made.**')
rep('### Tests added after the referee\'s report (read by nobody)',
    '### Tests added after the referee\'s report (at its second look the referee held the output lines against my files: "All 183 lines in the code blocks stand whole in the author\'s output files"; it read none of these programs and ran none; the last test below was added after that look and has been read by nobody)')
rep('Not tested: Remark F\'s consequences for all multisets (they rest on the other texts).',
    '**The referee\'s 247554** (Remark F, item 4; `nd21c.py`, `nd21c.out`; added after the second look): systems with S_3 apart from S_5 and S_7 in which T_11 and T_13 both hold S_3 ∪ S_5 ∪ S_7, so that |Z_11| = 1014 and |Z_13| = 278; the bound is asserted and the constant 247554 is met:\n\n```\n' + out('nd21c.out') + '\n```\n\nNot tested: Remark F\'s consequences for all multisets (they rest on the other texts).')
rep('8. **(Added after the report.) What was added has been read by nobody**: (A3′), Remark A′, Proposition 5′, Remark F, and the changed credits. Proposition 5′ is the referee\'s argument checked by its one reader so far, me; that is a reading by the instance that will be blamed if it is wrong, not an independent one.',
    '8. **(Added after the report; brought up to date after the referee\'s second look.) What was added after the report has been read since by the same referee at a second, short look, and nothing failed**: (A3′), Remark A′, Proposition 5′, Remark F, and the changed credits. For Proposition 5′ that is, in its words, no independent reading: "This is not an independent reading; the argument is mine." It read and ran none of my new programs. **What I changed after that second look has been read by no referee as made**; in it the referee\'s argument for 247554 (Remark F, item 4) is by its own word "by hand and read by nobody", and I am its one reader.')
rep('## 8. Changes after the referee\'s report (read by nobody)',
    '## 8. Changes after the referee\'s report (read since by the referee at its second look: "(1) My changes 1 to 6: holds"), and the last replacements after that look (the list at the end; read by no referee as made)')
rep('- **Read after the referee\'s report** (this bullet added then).',
    '- **Read after the referee\'s second look** (this bullet added then). The second report (`round21/report-referee-k21-2.md`): whole. Of the referee\'s folder: `z278.out`. Of T21 as revised (`round21/t21/result.as-at-second-look.md`): nothing but the counts of a `grep` for the statements that item 8 of Remark F names. No report on O21, no second or third look on T21.\n- **Read after the referee\'s report** (this bullet added then).')
rep('The text as returned was put together at', '(The third sitting, after the referee\'s second look: the last replacements, made by `revise4.py` from the text as at that look, the report\'s Old and New texts copied from the report by that program; one new test program, `nd21c.py`; the same rules. Put together at ' + now + '.) The text as returned was put together at')
t = t.rstrip('\n') + '\n' + '''
**The replacements of the second look** (`round21/report-referee-k21-2.md`: five required, R1 to R5, all of them standings; five offered, O1 to O5; this list and what it names have been read by no referee as made).

- R1 (Remark F, last paragraph: the standing of my Theorem 1 and of O21's Theorem O). Made otherwise: the referee's words where they are still true, the coordinator's facts where the standings have moved since (O21's Theorem O: one referee, two looks; its author making its last replacements); the referee's two quotations from the report on O21 are left out, because I have not opened that report.
- R2 (same paragraph: the standing of T21). Made otherwise, in the same way: two looks each and a third, very short one from two of its referees; no point failed at any look.
- R3 (head of Remark F). Made otherwise, in the same way; the referee's last sentence (the comparison was made with T21 as returned and holds against T21 as revised) word for word.
- R4 (part 0: T21). Made otherwise, in the same way.
- R5 (part 0: O21's Theorem O). Made otherwise in one word: "two looks" for "one look"; the rest word for word. The form "GIVEN that theorem" stays.
- O1 (Remark F, item 4: the referee's 247554 with 1014 at 11 and 278 at 13). Taken word for word; checked by me line by line (every step holds); asserted by `nd21c.py`; marked as the referee's, read by no referee.
- O2 (Remark F, item 8: T21 as revised). Taken word for word, as my referee's; checked by me by `grep` only.
- O3 (head of Proposition 5′). Taken word for word, with a line saying which half I have not seen the source of.
- O4 (part 2, first paragraph: "Of the proof of Proposition M2"). Taken word for word.
- O5 (part 0). Taken word for word.

Also changed after the second look, outside the ten replacements: part 0 (the two looks with the referee's words at the second; that what is changed now has been read by no referee as made); the heads of (A3′), Remark A′ and Remark F and the heading of the added tests (what the second look read, in its words); one added test with its output (`nd21c.py`) at the end of part 3; a bullet in part 4; part 6, item 8; one sentence on the process in part 7; the heading of this part and this list. **No statement and no number of a numbered statement changed.**
'''
errs = sorted(glob.glob('*.err')); assert errs and all(open(e).read() == '' for e in errs) and 'nd21c.err' in errs
nc = out('nd21c.out'); assert re.search(r'247554 met [1-9]\d* times', nc), nc
open('result.md', 'w').write(t)
print('result.md: the last replacements made; %d characters; error files: %d, every one empty; 247554 met (asserted)' % (len(t), len(errs)))
