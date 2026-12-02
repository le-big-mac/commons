"""olds2.py: second look: how often each Old stands in the source file named (must be 1)."""
import os
D = os.path.expanduser('~/pq2/rule-drafts/round-sec48/')
def rd(p): return open(p, encoding='utf-8').read()
OLDS = [
 ('section-48.draft.md', 'so, given also what J18 and J22 name for their equality parts'),
 ('section-48.draft.md', 'and 3 and 13 times the second; read by nobody)'),
 ('section-48.draft.md', 'by a line of the reader of this section\'s numbers that no referee has read:'),
 ('section-48.draft.md', 'written in the same hour as J18 and without sight of it'),
 ('section-48.draft.md', 'The findings above are the texts\' and their referees\', in their words.'),
 ('section-48.draft.md', 'the clock page has a short note of this hour at its end, the page of statements a dated line at its head, and the front page of the records a new row.'),
 ('section-48.draft.md', 'What the value is given does not shrink by it:'),
 ('section-48.draft.md', 'Two smaller things of the same kind.'),
 ('section-48.draft.md', 'and the argument on moduli that 35 does not divide.'),
 ('section-48.draft.md', 'that the table for twenty-four takes, nobody has made it.'),
 ('read48-candidate.txt', 'and six additions are mine, each asked for by a reader without words of its own'),
 ('read48-candidate.txt', 'Of what was offered I left out two smaller cuts and a third consequence.'),
 ('read48-candidate.txt', 'of an author who read five short proofs and refereed none'),
 ('owner-note48.txt', 'both referees of that text found it.'),
]
bad = 0
for f, o in OLDS:
    n = rd(D + f).count(o); bad += n != 1
    print('%s %d  %s | %s' % ('ok ' if n == 1 else 'BAD', n, f, o[:80]))
print('Olds:', len(OLDS), 'not exactly once:', bad)
t = rd(D + 'section-48.draft.md')
for w in ('read by nobody', 'no referee has read', 'three faults', 'Three faults', 'Four faults', 'fault 4', '16 pieces', 'two places', 'the two places'):
    print('%-22s %d in the section' % (w, t.count(w)))
for f in ('pieces48.md', 'index-line48.txt', 'owner-note48.txt', 'read48-candidate.txt', 'readindex48-candidate.txt', 'readowner48-candidate.txt', 'readclock48-candidate.txt'):
    x = rd(D + f); print(f, {w: x.count(w) for w in ('Three', 'three ', 'Four', 'four ', 'six ', 'seven', '16 ', '17 ')})
