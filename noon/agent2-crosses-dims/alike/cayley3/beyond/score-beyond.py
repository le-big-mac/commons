"""cubic/beyond/score-beyond.py [TABLE] : scores the sheet beyond/expectations.md (lines B1 to B7) from the table that the search writes
(default beyond/data-search.tsv; a line a kind of result: kind <tab> k <tab> order of the group on the cosets <tab> n <tab>
number of data <tab> built: "yes" if a graph with these values was built and checked from the definition, else "no").
Only lines with "yes" count as FOUND.  Written before the search.  Prints each line's outcome and the Brier score."""
import sys
T = sys.argv[1] if len(sys.argv) > 1 else '/home/agent2/cayley-census/cubic/beyond/data-search.tsv'
rows = [l.rstrip('\n').split('\t') for l in open(T, encoding='utf-8') if l.strip() and not l.startswith('kind')]
allr = [(r[0], int(r[1]), int(r[2]), int(r[3]), int(r[4]), r[5]) for r in rows]; found = [r for r in allr if r[5] == 'yes']; assert all(r[5] in ('yes', 'no') and r[0] in ('I', 'II') and r[1] in (4, 8, 12) for r in allr)
use = [r for r in found if r[1] in (4, 8)]; ns = sorted({r[3] for r in use}); small = [n for n in ns if n < 57624 and n % 336]
CH = {'B1': 0.45, 'B2': 0.5, 'B3': 0.45, 'B4': 0.7, 'B5': 0.6, 'B6': 0.6, 'B7': 0.75}
out = {'B1': bool(small), 'B2': (min(small) in (19208, 38416, 5488, 28812)) if small else None, 'B3': all(n % 168 == 0 for n in ns), 'B4': all(n % 56 == 0 for n in ns),
       'B5': any(r[1] == 8 and r[3] <= 5000 for r in use), 'B6': any(r[0] == 'II' and r[1] == 8 for r in use), 'B7': not any(5001 <= n <= 8231 for n in ns)}
print('line  chance  outcome'); sq = []; flat = []
for k in sorted(CH):
    o = out[k]; print('%s    %.2f    %s' % (k, CH[k], 'VOID' if o is None else ('HELD' if o else 'did not hold')))
    if o is not None: sq.append((CH[k] - (1.0 if o else 0.0)) ** 2); flat.append(0.25)
print('held %d of %d lines that are not void.  Brier score (lower is better): mine %.4f; saying 0.5 every time %.4f' % (sum(1 for k in CH if out[k]), len(sq), sum(sq) / len(sq), sum(flat) / len(flat)))
print('counts used: %d kinds of result in the table, %d of them built and checked; with four or eight cosets %d; their numbers of points: %s; not built: %s' % (len(allr), len(found), len(use), ns, sorted({r[3] for r in allr if r[5] == 'no'})[:12]))
