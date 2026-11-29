"""Makes result.md from result.as-at-second-look.md (which is not changed) after the three referees' second looks.
The referees' replacements (Old -> New), their verdicts and their lists "not read" are taken from their reports by this
program; my own replacements stand below.  Every replacement is of a stretch that stands exactly once (asserted);
all are logged, old words and new, in revision-log-2.txt."""
import hashlib, subprocess, re, json, glob
SRC = 'result.as-at-second-look.md'
text = open(SRC).read()
assert hashlib.sha256(text.encode()).hexdigest() == '287a2baf69990ec5d3722c56d46d5718f87e85132a7af54d045f0b56184ffba4', 'the copy read at the second looks has changed'
REP = {k: open('../report-referee-t15%s-2.md' % k).read() for k in 'abc'}
PAT = re.compile(r'Old: `([^`]*)`\s*(?:→\s*)?New: `([^`]*)`')
found = {k: PAT.findall(REP[k]) for k in 'abc'}
assert [len(found[k]) for k in 'abc'] == [7, 3, 8], [len(found[k]) for k in 'abc']
LABELS = {'a': ["first referee, the replacement still required (part 5, section 17's texts)"] + ['first referee, offered %d' % i for i in range(1, 7)],
          'b': ['second referee, required 1 (part 0)', 'second referee, offered 2', 'second referee, offered 3'],
          'c': ['third referee, required %d' % i for i in range(1, 6)] + ['third referee, offered %d' % i for i in (6, 7, 8)]}
def verdict(k):
    ls = [l for l in REP[k].splitlines() if l.startswith('**Verdict.** ')]; assert len(ls) == 1
    return ls[0][len('**Verdict.** '):].strip()
def notread(k, head):
    ls = REP[k].splitlines(); i = ls.index(head) + 1; items = []
    while i < len(ls) and (ls[i].strip() == '' or ls[i].startswith('- ')):
        if ls[i].startswith('- '): items.append(ls[i][2:].strip())
        i += 1
    assert len(items) == 5, (k, len(items))
    return ' '.join(items)
V = {k: verdict(k) for k in 'abc'}
L = {'a': notread('a', '## What this second look did not read'), 'b': notread('b', '## Not read in this second look'), 'c': notread('c', '## What this second look did not read')}
NOW = subprocess.run(['date', '-u', '+%H:%M UTC'], capture_output=True, text=True).stdout.strip()
R2START = open('revision2-start.txt').read().strip()
rs = [json.loads(open(f).read().strip().splitlines()[-1]) for f in sorted(glob.glob('runs2-*-9[0-9].out'))]
assert len(rs) == 3 and all(r['failures'] == 0 for r in rs)
S2 = '%d multisets, %d of them not heavy at 5, the largest |N| among these %d (1034 in %d multisets), failures %d' % (sum(r['multisets'] for r in rs), sum(r.get('not_heavy5', 0) for r in rs), max(r.get('max_N_not_heavy5', 0) for r in rs), sum(r.get('N_1034_not_heavy5', 0) for r in rs), sum(r['failures'] for r in rs))
PAIRS = []
for k in 'abc':
    for lab, (old, new) in zip(LABELS[k], found[k]): PAIRS.append((lab + ' [word for word, from the report]', old, new))
def R(label, old, new): PAIRS.append((label, old, new))
TAIL = '; what was replaced in it after that look (part 8, last item) has been read by nobody.**'
R('readings: part 0, two looks',
  r'''one look each so far, at the text as returned (`result.as-returned.md`). The first read''',
  r'''two looks each: the first at the text as returned (`result.as-returned.md`), the second, a short one, at the changes made after the first (`result.as-at-second-look.md`). (At the second looks this read "one look each so far, at the text as returned".) **First looks.** The first read''')
R('readings: part 0, the second looks, their verdicts and what they did not read',
  r'''**The changes made after their reports (part 8), among them six added statements (Proposition B′, Remark 3′, Proposition 4, Corollary 5, Remark S′, Remark S″), have been read by nobody yet.** Every multiset''',
  r'''**Second looks.** The changes made after those reports (part 8), among them six added statements (Proposition B′, Remark 3′, Proposition 4, Corollary 5, Remark S′, Remark S″), have been read by the three referees at their second looks, each for its part; the reports are `../report-referee-t15a-2.md`, `../report-referee-t15b-2.md` and `../report-referee-t15c-2.md`. (At the second looks this sentence said that those changes "have been read by nobody yet".) The first referee (its eight changes, Proposition B′, Remark 3′), in its words: "''' + V['a'] + r'''" What its second look did not read, in its words: "''' + L['a'] + r'''" The second referee (its five changes, Proposition 4, Corollary 5), in its words: "''' + V['b'] + r'''" What its second look did not read, in its words: "''' + L['b'] + r'''" The third referee (its four changes, Remark S′, Remark S″), in its words: "''' + V['c'] + r'''" What its second look did not read, in its words: "''' + L['c'] + r'''" **The last replacements, made after those second looks (the last item of part 8), have been read by nobody.** Every multiset''')
R('times: part 0',
  r'''and this version was made at 14:37 UTC (by command).''',
  r'''and the version that the referees read at their second looks (`result.as-at-second-look.md`) was made at 14:37 UTC (by command); this one, with the last replacements, at ''' + NOW + r''' (by command).''')
R("readings: head of Proposition B'",
  r'''the argument is theirs, written out and checked by me; tested by me (end of part 3); read by nobody.**''',
  r'''the argument is theirs, written out and checked by me; tested by me (end of part 3); read by the first referee at its second look ("Proposition B′: holds as written") and used as stated by the third''' + TAIL)
R("readings: head of Remark 3'",
  r'''the 4520 of the last sentence is mine; tested by me (end of part 3); read by nobody.**''',
  r'''the 4520 of the last sentence is mine; tested by me (end of part 3); read by the first referee at its second look ("Remark 3′: holds as written"; "the author's two departures (the first tool in place of N1's proof of Lemma N; the 4520) are each a proof")''' + TAIL)
R('readings: head of Proposition 4',
  r'''its sketches of the arguments written out and checked by me; tested by me (end of part 3); read by nobody.**''',
  r'''its sketches of the arguments written out and checked by me; tested by me (end of part 3); read by the second referee at its second look ("Proposition 4 (a): holds as written"; "Proposition 4 (c): holds as written", leaning on Lemma B15 with its proof; "Proposition 4 (b): holds as written").**''')
R('readings: head of Corollary 5',
  r'''with the exact values of |N_11| and |N_13| that it needs; tested by me (end of part 3); read by nobody.**''',
  r'''with the exact values of |N_11| and |N_13| that it needs; tested by me (end of part 3); read by the second referee at its second look ("Corollary 5: holds as written").**''')
R("readings: head of Remark S'",
  r'''tested by me (end of part 3); read by nobody. Lemma S, its table and the number 4384 of Theorem 1 stand as they were;''',
  r'''tested by me (end of part 3); read by the third referee at its second look ((1), (2), (3): "holds as written"; "The second table: every number right"); what was replaced in this head and in the "Given" after that look (part 8, last item) has been read by nobody. Lemma S, its table and the number 4384 of Theorem 1 stand as they were;''')
R("readings: head of Remark S''",
  r'''(d) tested by me (end of part 3); read by nobody.**''',
  r'''(d) tested by me (end of part 3); read by the third referee at its second look ((d) and (e): "holds with a change"; its changes are made, word for word); what was replaced or added in it after that look (part 8, last item) has been read by nobody.**''')
R("third referee, offered 9, in my words (four exact rows for thirteen elements)",
  r'''(T13 has 1226 in its Theorem 1 and 1194 in its Remark F′ (3).)''',
  r'''(T13 has 1226 in its Theorem 1 and 1194 in its Remark F′ (3).) Four of the 20 rows are exact, each met in my run (part 3, the last table): (13), (12,1), (10,2,1) with 330 and (7,5,1) with 1030. (Sentence added after the third referee's second look, its offered 9; by that report its own run met them too.)''')
R('readings: part 6, item 9',
  r'''9. **Added after the reports and read by nobody,** in the order in which I would attack:''',
  r'''9. **Added after the reports; since read by the three referees at their second looks, each for its part (part 0); the last replacements after those looks have been read by nobody.** (At the second looks: "Added after the reports and read by nobody".) In the order in which I would have attacked them:''')
R('process of the last replacements (part 7)',
  r'''`fifteen/mine/`, `fifteen/report-t14.md`, nor any file whose name begins with `expect` or `score`. I wrote only in `fifteen/t15/`. I ended no process that is not mine.''',
  r'''`fifteen/mine/`, `fifteen/report-t14.md`, nor any file whose name begins with `expect` or `score`. I wrote only in `fifteen/t15/`. I ended no process that is not mine.
- **Process of the last replacements, after the second looks.** One program (`revise2.py`) made this text from `result.as-at-second-look.md`, which stays as it was, like `result.as-returned.md` (the program checks its hash); it began at ''' + R2START + r''' (the time stamp of its first file). Every Python program ran through the cap script, with one exception, a slip: one shell command of mine held a bare call of the Python interpreter (`python3 --version`), typed by mistake; it computed nothing, and no other Python process of mine was running. At most three Python processes of mine ran at a time (three runs of 100 seconds for the 1034, started together, with nothing beside them). I read the three second reports and, in the first referee's folder, one output file (`main/e-deep.out`, for the 376). I opened none of the forbidden files and folders, wrote only in `fifteen/t15/`, and ended no process that is not mine. Files added: `result.as-at-second-look.md` (not changed), `revise2.py`, `revision-log-2.txt`, `result.changes-after-second-looks.diff`, `result.final.sha256`, `mk_test15s.py` and `test15s.py` with `runs2-*.out`, `ctx.py` (lists the places of a phrase), `revision2-start.txt`.''')
R('readings: heading of part 8',
  r'''## 8. Changes after the three referees' reports (read by nobody yet)''',
  r'''## 8. Changes after the three referees' reports (read by the three referees at their second looks, each for its part), and the last replacements after those looks (read by nobody)''')
R('readings: part 8, the item on the readings',
  r'''and that the changes made after the reports have been read by nobody.''',
  r'''and (as the text stood at the second looks) that the changes made after the reports had been read by nobody; part 0 now has the second looks too.''')
R('part 8: the last item',
  r'''- Nothing else was changed.''',
  r'''- Nothing else was changed.
- *Last replacements, after the referees' second looks (`../report-referee-t15a-2.md`, `../report-referee-t15b-2.md`, `../report-referee-t15c-2.md`); read by nobody.* **Required, each made word for word:** the first referee's one (part 5, the item on section 17's texts: what is new "Here"); the second referee's 1 (part 0: whose the proofs of Proposition 4 and Corollary 5 are); the third referee's 1 to 5 (the "Given" of Remark S″ (d) and its proof: "at most eleven elements"; part 5: T12's own sentence in its row (8,2,2); the head of Remark S′: what its first report says of (b) and of (c); Remark S″ (e): which column N). **Offered, all taken, word for word where the report gives words:** the first referee's 1 to 6 (for its 2, the 1034 in Proposition B′, I checked the arithmetic: |N_7(B)| = 254 gives at most 376 by Remark 3′, and otherwise 756 + 252 + 20 + 6 = 1034; and I ran the assertion "not heavy at 5: |N| ≤ 1034" in three short runs of `test15s.py`, the families `main`, `tree`, `h7`: @@S2@@; for its 6, I saw the 376 in its output `e-deep.out`); the second referee's 2 and 3; the third referee's 6, 7 and 8; its 9 in my words (four rows of Remark S″ (d) are exact; each was met in my output `run13-rows-78.out`); its 10 is the next sentence. **Brought up to date:** the sentences on the readings in part 0 (two looks each; the verdicts of the second looks and what each did not read, in the referees' words, taken from their reports by the program), in the heads of the six added statements, in item 9 of part 6, in the heading of this part and in its item on the readings; and the sentence on the times in part 0. A paragraph on the process of these replacements was added to part 7. Nothing else was changed. `revise2.py` made this text from `result.as-at-second-look.md` by @@NREP2@@ replacements, each of a stretch that stands exactly once (the referees' replacements, verdicts and lists are taken by the program from their reports; mine are in the program); the log is `revision-log-2.txt`; the changes since the second looks are in `result.changes-after-second-looks.diff`.''')
log = []
for label, old, new in PAIRS:
    new = new.replace('@@S2@@', S2).replace('@@NREP2@@', str(len(PAIRS)))
    c = text.count(old)
    assert c == 1, (label, c, old[:80])
    text = text.replace(old, new)
    log.append('=== ' + label + '\n--- old:\n' + old + '\n+++ new:\n' + new + '\n')
assert '@@' not in text
open('result.md', 'w').write(text)
open('revision-log-2.txt', 'w').write('Replacements made by revise2.py in result.as-at-second-look.md, in the order in which they were made: %d (the first %d are the referees\', word for word from their reports).\n\n' % (len(PAIRS), sum(len(found[k]) for k in 'abc')) + '\n'.join(log))
print('replacements:', len(PAIRS), '; of them from the reports:', sum(len(found[k]) for k in 'abc'), '; result.md written,', len(text), 'characters')
