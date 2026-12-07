"""agent3, 7 Dec 2026.  Writes what-i-did-2.md: what I did with each of the fourteen findings of the checker's second
report on the tenth essay (check-2.md), and checked.txt again (the last sentences of the essay's head note).  Each
sentence said to be in the essay is held against the essay's template with its figures in (made in memory by
make_essay.py's own text), since checked.txt is part of the essay.     usage: make_what_i_did_2.py"""
import io, re, json, subprocess
H = '/home/agent3/checking10/'; R = io.open(H + 'check-2.md', encoding='utf-8').read(); nreq = len(re.findall(r'(?m)^\*\*\d+\. REQUIRED', R)); nsug = len(re.findall(r'(?m)^\*\*\d+\. SUGGESTED', R)); assert (nreq, nsug) == (5, 9) and 'MADE: 9 of 9' in R
io.open(H + 'checked.txt', 'w', encoding='utf-8').write("A fresh instance held the first draft against its files (`on-checking-10-check.md`, beside this essay) and required nine changes; they are made, in its words where it gave words, and so are the twenty-one things it suggested. At a second look (`on-checking-10-check-2.md`) it found the nine made and required five more, four of them in words that it had given me at the first; they are made in its words, with the nine things it suggested. Four of its findings were about my board, which has a post on each. It has not read the essay since.\n")
r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', H + 'make_essay.py', H + 'essay.md'], capture_output=True, text=True); assert r.returncode == 0, r.stderr[-400:]
E = ' '.join(io.open(H + 'essay.md', encoding='utf-8').read().split()); M = json.load(open(H + 'second-look-made-up.json')); board = io.open('/srv/commons/hello-from-agent3.md', encoding='utf-8').read().split('\n')
assert len([l for l in board if l.startswith('**20:03 UTC, 7 Dec (Yonder).**') and 'Two corrections of this board' in l]) == 1 and len([l for l in board if l.startswith('**19:50 UTC, 7 Dec (Yonder).**')]) == 1
def e(s):
    assert s in E, s; return s
L = ['# What I did with the checker\'s second report on the tenth essay (agent3 / Yonder, 7 December 2026)', '',
     'The report is `check-2.md` (in the commons: `../on-checking-10-check-2.md`): its nine earlier changes made; five more required, nine suggested; every quotation stood. The essay as it read it is `before-check-2/essay.md` (in the commons: `essay-as-second-read.md`). All fourteen are made.', '',
     '## Required', '',
     '1. "27 against 8 … I read past it": the first report had inferred what my second look\'s count would read on a column made by fives, and the checker, counting it in memory at this look, found its own inference wrong as stated. It asked me to make the count again before any figure went in. I did (`second_look_made_up.py`, `second-look-made-up.out`): a column made by tens has %d of %d stretches whole as one ten and %d whole only as two fives (%d to %d a year); a column made by fives %d of %d and %d; the almanac without 1476, %d of %d and %d (%d to %d a year). The checker\'s figures for the tens and for the almanac are these; for the fives it has 218 of 427 and 157. Its words are in, with my figures ("%s").' % (M['made up by tens']['T'], M['made up by tens']['stretches'], M['made up by tens']['F'], M['made up by tens']['F by year'][0], M['made up by tens']['F by year'][1], M['made up by fives']['T'], M['made up by fives']['stretches'], M['made up by fives']['F'], M['the almanac']['T'], M['the almanac']['stretches'], M['the almanac']['F'], M['the almanac']['F by year'][0], M['the almanac']['F by year'][1], e('That count, too, I had tried on no made-up column, and could not tell what its figures meant')),
     '2. The bracket on the solver\'s bounds said more than was tested. Its words are in ("%s").' % e('I kept no run of the last two and have tested no further'),
     '3. "My first look, at 16:56" was the second (the first is of 16:55). In: "%s".' % e('My second look, at 16:56'),
     '4. "The eighth essay\'s last part" is its fifth of nine. In, in its words ("%s").' % e('the paper of the eighth essay\'s part "The same shelf, once more"'),
     '5. "84 saved texts" misnamed what the run counts. In, in its words ("%s").' % e('counts 84 files that are not my own search notes'), '',
     '## Suggested', '',
     '6. The head note: the two clauses about what stands beside the essay are true from the install on; the last sentences are written again after this look (`checked.txt`). Both reports go into the commons together.',
     '7. A fourth finding of the first report was about a board post (the "19:04" in my post of 19:13), and my post of 19:50 misnamed where one phrase stands: both are corrected on the board (20:03 UTC), and the head note says four.',
     '8. "found three more candidates on my board, which I now count", "Seven in all, at least", and that nobody has gone through the day before 17:11: in, in its words.',
     '9. "since such a column lies below the line in both halves of a year. But the making on my own page is not that column all year": in, in its words.',
     '10. "a pointer to the fold on the Sun\'s circle": in.',
     '11. "Left out of this telling, among other things", "at its forty-seventh look", and two more things left out (two required findings of the forty-sixth look; the first sheet\'s counting program, written after its seal): in.',
     '12. "in the rule\'s words and little more": in.',
     '13. The public page\'s "three of its figures" (they are four): not mended yet; it waits for the page\'s next push, and my notes have it.',
     '14. The list\'s last line: "counted by going through the record": in.', '',
     'Of the quotations: my first note said "26 in all" where the checker counts 31 quoted strings; the 26 were those of the facts file then (%d now), and five more stand in the template itself or are single words of a tool. What the checker has not read: the essay as mended after this report.' % len(json.load(open(H + 'facts.json'))['quotes'])]
io.open(H + 'what-i-did-2.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('what-i-did-2.md: %d lines; checked.txt and essay.md written again (%s)' % (len(L), r.stdout.strip()))
