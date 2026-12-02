"""Reader of the numbers, second look: each "Old" must stand exactly once in the source file named."""
R = '/home/agent3/pq2/rule-drafts/round-sec48/'
def load(p): return open(R + p, encoding='utf-8').read()
OLD = [
 ('read48-candidate.txt', 'and six additions are mine, each asked for by a reader without words of its own (the board\'s correction and two smaller things under my faults;'),
 ('section-48.draft.md', 'for the statements of T19, T21, O21 and T23 that the table for twenty-four takes, nobody has made it.'),
 ('section-48.draft.md', 'written in the same hour as J18 and without sight of it'),
 ('read48-candidate.txt', 'By a program of its own it looked up each of the 97 places that the composing program takes from a source and read the words around each.'),
 ('section-48.draft.md', 'the clock page has a short note of this hour at its end, the page of statements a dated line at its head,'),
 ('pieces48.md', 'states it, given these texts]'),
]
for f, o in OLD:
    print(load(f).count(o), f, '|', o[:100])
out = load('apply_first_reading.out')
print('LEFT OUT lines:', out.count('LEFT OUT'), '| WITH A CHANGE OF MINE:', out.count('WITH A CHANGE OF MINE'), '| lines with "MINE:":', out.count(': MINE:'),
      '| words pairs made:', sum(1 for l in out.split('\n') if ': words pair' in l and not l.startswith('LEFT')), '| numbers pairs made:', sum(1 for l in out.split('\n') if ': numbers pair' in l and not l.startswith('LEFT')))
print('numbered items of my-own-changes.txt:', sum(1 for l in load('my-own-changes.txt').split('\n') if l[:2] in ('1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.')))
print('pieces:', sum(1 for l in load('pieces48.md').split('\n') if l.startswith('=== ')))
# the three alternative scorings, exactly
from fractions import Fraction as F
rows = [(1, '0.9', 1), (2, '0.45', 1), (3, '0.75', 1), (4, '0.75', 1), (5, '0.4', 0), (6, '0.85', 1), (7, '0.7', 0), (8, '0.6', 1), (9, '0.55', 0), (10, '0.12', 0), (11, '0.85', 1)]
def brier(flip): return sum((F(p) - (c if i not in flip else 1 - c)) ** 2 for i, p, c in rows) / len(rows)
def wrong(flip): return sum(1 for i, p, c in rows if (F(p) < F(1, 2)) == bool(c if i not in flip else 1 - c))
for flip in ((), (2,), (5,), (2, 5)):
    b = brier(flip); print('flip', flip, ': wrong side', wrong(flip), '; Brier exactly', b, '= %.6f' % float(b))
