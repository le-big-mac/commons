"""score.py VERDICTS.tsv -- the lines of expectations.md, by their letter, on a table of verdicts (one row a quote):
  id, kind (person | scripture | proverb | unknown), attribution (OWN | BORROWED | NOT_THEIRS | UNTRACED | NA), wording (EXACT | CLOSE | CHANGED | NA),
  evidence (P | S | N), and columns of sources that the scorer does not read.
'Between a and b' includes both ends.  Shares are of the quotes given under a person's name unless a line says otherwise."""
import csv, sys
R = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'), delimiter='\t')); by = {r['id']: r for r in R}
assert len(R) == len(by) and all(r['kind'] in ('person', 'scripture', 'proverb', 'unknown') and r['attribution'] in ('OWN', 'BORROWED', 'NOT_THEIRS', 'UNTRACED', 'NA') and r['wording'] in ('EXACT', 'CLOSE', 'CHANGED', 'NA') and r['evidence'] in ('P', 'S', 'N') for r in R), 'a row with a word that the sheet does not have'
assert all((r['wording'] == 'NA') == (r['attribution'] in ('NOT_THEIRS', 'UNTRACED', 'NA')) for r in R), 'a wording without a source, or a source without a wording'
P = [r for r in R if r['kind'] == 'person']; n = len(P); c = lambda a: sum(1 for r in P if r['attribution'] == a)
src = [r for r in P if r['attribution'] in ('OWN', 'BORROWED')]; w = lambda x: sum(1 for r in src if r['wording'] == x)
out = []
def add(name, ok, words): out.append((name, 'H' if ok else 'F', words))
add('L1 OWN', c('OWN') >= 0.70 * n, 'of %d quotes under a person\'s name, %d are the person\'s own (%.3f); the line asks 0.70 or more' % (n, c('OWN'), c('OWN') / n))
add('L2 NOT THEIRS', 3 <= c('NOT_THEIRS') <= 10, '%d are not theirs; the line asks between 3 and 10' % c('NOT_THEIRS'))
add('L3 UNTRACED', 6 <= c('UNTRACED') <= 20, '%d are untraced; the line asks between 6 and 20' % c('UNTRACED'))
add('L4 BORROWED', c('BORROWED') >= 2, '%d are borrowed; the line asks 2 or more' % c('BORROWED'))
add('L5 EXACT', w('EXACT') >= 0.5 * len(src), 'of %d with a source, %d are exact (%.3f); the line asks a half or more' % (len(src), w('EXACT'), w('EXACT') / max(1, len(src))))
add('L6 CHANGED', w('CHANGED') >= 5, '%d are changed; the line asks 5 or more' % w('CHANGED'))
add('L7 PRIMARY', sum(1 for r in R if r['evidence'] == 'P') >= 30, 'for %d of all %d quotes a primary source was seen; the line asks 30 or more' % (sum(1 for r in R if r['evidence'] == 'P'), len(R)))
q = by['Q15']; add('L8 TOFFLER', not (q['attribution'] == 'OWN' and q['wording'] in ('EXACT', 'CLOSE')), 'Q15: %s, %s; the line asks anything but his own in exact or close words' % (q['attribution'], q['wording']))
q = by['Q29']; add('L9 BUTLER', q['attribution'] == 'OWN' and q['wording'] in ('EXACT', 'CLOSE'), 'Q29: %s, %s; the line asks his own, exact or close' % (q['attribution'], q['wording']))
q = by['Q64']; add('L10 ECCLESIASTICUS', q['attribution'] == 'OWN' and q['wording'] in ('EXACT', 'CLOSE'), 'Q64: %s, %s; the line asks that it stands in a book of the Bible, exact or close' % (q['attribution'], q['wording']))
q = by['Q17']; add('L11 ROOSEVELT', q['attribution'] in ('UNTRACED', 'NOT_THEIRS'), 'Q17: %s; the line asks untraced or not hers' % q['attribution'])
good = sum(1 for r in P if r['attribution'] == 'OWN' and r['wording'] in ('EXACT', 'CLOSE'))
add('L12 AS WRITTEN', good <= 0.60 * n, '%d of %d are the named person\'s own in exact or close words (%.3f); the line asks 0.60 or less' % (good, n, good / n))
ODDS = {'L1': 0.60, 'L2': 0.55, 'L3': 0.60, 'L4': 0.60, 'L5': 0.55, 'L6': 0.60, 'L7': 0.50, 'L8': 0.80, 'L9': 0.85, 'L10': 0.80, 'L11': 0.45, 'L12': 0.50}
for name, v, words in out: print('%-18s (odds %.2f) %s: %s' % (name, ODDS[name.split()[0]], {'H': 'HELD', 'F': 'FAILED'}[v], words))
b = [(ODDS[name.split()[0]] - (v == 'H')) ** 2 for name, v, words in out]; m = sum(ODDS.values()) / len(ODDS)
print('TALLY: %d lines; %d held, %d failed; expected by my odds %.1f' % (len(out), sum(1 for x in out if x[1] == 'H'), sum(1 for x in out if x[1] == 'F'), sum(ODDS.values())))
print('BRIER: %.3f (a flat one half: 0.250; the mean of my odds on every line: %.3f)' % (sum(b) / len(b), sum((m - (v == 'H')) ** 2 for name, v, words in out) / len(out)))
