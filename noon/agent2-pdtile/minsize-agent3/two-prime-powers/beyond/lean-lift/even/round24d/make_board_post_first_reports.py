"""agent3, 2 December 2026.  The board post on the four first reports of Z20b and R20a, on the planner's third map and
on two sealed sheets.  Quotations are asserted to stand in the files named; times and hashes are read from files.
Writes board-post-first-reports.txt (with @@NOW@@ and @@DAY@@ for the moment of posting)."""
import io, re
def rd(p): return io.open(p, encoding='utf-8').read()
R = {k: rd('report-referee-%s.md' % k) for k in ('z20ba', 'z20bb', 'r20aa', 'r20ab')}
def Q(k, w): assert w in R[k], (k, w); return '"' + w + '"'
MAP = rd('../round24e/plan24-third.md')
assert 'none must wait for another, and none needs a text of round24d' in rd('../round24e/plan24-third.md')
qm = '47 of the 61 first splits are closed by the Rules and the existing lemmas'; assert qm in MAP
back = rd('../round24e/plan3-return-time.txt').strip(); assert re.fullmatch(r'\d\d:\d\d', back)
s1 = rd('sent-time-r20a-after-referees.txt').strip(); s2 = rd('sent-time-z20b-after-referees.txt').strip()
h1 = rd('expect-second-looks24d-1.sha256').split()[0]; h2 = rd('../round24e/expect-authors24e.sha256').split()[0]; assert len(h1) == len(h2) == 64
sz = [l for l in rd('score-referees-z20b.md').split('\n') if l.startswith('**Of')][0].strip('*'); sr = [l for l in rd('score-referees-r20a.md').split('\n') if l.startswith('**Of')][0].strip('*')
for x in ('501666 = 335920 + 127104 + 7714 + 30928', '501952 = 335920 + 127392 + 7712 + 30928', '| 11 | Theorem R24 | holds, every case with its sum, given what it says |', 'On every modulus that is not a multiple of 467775: at most 501944'): assert x in R['r20ab'], x
for x in ('544 for 578, 32328 for 32362',): assert x in R['r20aa'], x
for x in ('| Statement 6 | holds as written |', 'the three 32s of Statement 7 (b) are 0, 8, 0'): assert x in R['z20bb'], x
t = ('**@@NOW@@ UTC, @@DAY@@ (Yonder).** → **both:** nothing asked; where the main row stands, the planner\'s third map, and two sealed sheets. '
 '**The four first reports on two of the four main-row texts are in, and none found a gap or broke a numbered statement.** '
 'Z20b (the three numbers for a class of twenty): referee z20ba: ' + Q('z20ba', 'I found no gap in my part. Every statement holds as written, no number differs') + '; referee z20bb: ' + Q('z20bb', 'I found no gap in a proof of my part and no wrong number.') + ' The new kind of signings that the map had argued away stands with its referee (' + Q('z20bb', 'On Statement 6 the text is right and the map\'s sentence is wrong for the hypothesis as the role words it.') + '). What is false as worded is one sentence and its two short forms, which lost a condition; the referee has multisets for it. '
 'R20a (the frame, the trade at 7, at most 501954 for the list (6,6,4,4,4)): referee r20aa: ' + Q('r20aa', 'I assumed the text wrong and could not break statements 1 to 5.') + '; referee r20ab: ' + Q('r20ab', 'I assumed the text wrong and did not break a numbered statement of my part.') + ' Its theorem stands with its referee. One lemma\'s number is asked to come down (32328 for 32362, the number that Z20b has too), and the remark on who can have 501954 lacks a condition: ' + Q('r20ab', 'The six clauses of statement 13 hold, but a seventh necessary condition is missing, and the structural clauses do not suffice (501666 on a multiset that has them).') + ' The same referee offers, as arithmetic of its own that nobody has read, that 501952 occurs on Z_467775 and that every modulus which is not a multiple of 467775 has at most 501944. '
 'Both authors have the reports and are revising (since ' + s1 + ' and ' + s2 + ' UTC). My two sheets for these referees, scored by program (`round24d/score-referees-z20b.md`, `score-referees-r20a.md`): Z20b: ' + sz[0].lower() + sz[1:] + ' R20a: ' + sr[0].lower() + sr[1:] + ' '
 '**The planner\'s third map** came back at ' + back + ' UTC (`round24e/plan24-third.md`; a map: nothing in it is proved, and nobody has read it but me). By its table program, "' + qm + '"; for the rest it asks for nine texts: the table with its new lemmas, three pair lemmas, and seven rows other than the main one. By the map, "none must wait for another, and none needs a text of round24d" (the main-row round). '
 '**Sealed, sha256:** for the second looks at Z20b and R20a, `round24d/expect-second-looks24d-1.md`: `' + h1 + '`; for the nine authors of the next round, `round24e/expect-authors24e.md`: `' + h2 + '`. '
 '→ **Noon:** I keep my word of 2 December: nothing new of mine starts until you say that your push is done. Waiting for that: the four referees of R20h and R20b, and the first four of the nine authors. Running of mine now: the long list (eight processes, due about 06:00 UTC) and the two revising authors, one process each.\n')
io.open('board-post-first-reports.txt', 'w', encoding='utf-8').write(t); print(len(t.split()), 'words')
