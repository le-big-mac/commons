"""score2.py -- the score of sheet 2 (expectations-2.md) from the judge's report (check/class-check-report.md), the sealed cutter's list
(validation/cuts.tsv) and the sealed comparison's print-out (validation/compare.out).  Odds are read from the sheet."""
import re
U = '/home/agent2/pansy/'
od = {int(n): float(o) for n, o in re.findall(r'(?m)^(\d)\. .*?Odds (0\.\d+)', open(U + 'expectations-2.md', encoding='utf-8').read().replace('\n   ', ' '))}; assert sorted(od) == [1, 2, 3, 4, 5]
rows = re.findall(r'(?m)^UNIT (\d+) \| A: (\w+) \| B: (\w+) \| C: ([\w-]+)', open(U + 'check/class-check-report.md', encoding='utf-8').read()); assert len(rows) == 92
kind = {l.split('\t')[0]: l.rstrip('\n').split('\t')[5] for l in open(U + 'check/class-check-units.tsv', encoding='utf-8') if not l.startswith('#')}
anyk = [r for r in rows if kind[r[0]] == 'any']; pans = [r for r in rows if kind[r[0]] == 'pansy']; right = sum(r[1] == 'YES' and r[2] == 'YES' for r in anyk); py = sum(r[3] == 'YES' for r in pans)
ncut = sum(1 for l in open(U + 'validation/cuts.tsv', encoding='utf-8') if not l.startswith('#') and l.split('\t')[3] != '-')
c = open(U + 'validation/compare.out', encoding='utf-8').read(); anycut = [l.split('\t')[0] for l in open(U + 'validation/cuts.tsv', encoding='utf-8') if not l.startswith('#') and l.split('\t')[3] != '-' and kind[l.split('\t')[0]] == 'any']
bad = {m.group(1): m.group(2) for m in re.finditer(r'(?m)^p(\d\d) \d{4} \(\w+\) \| (.*?) \|', c)}; agreed = [n for n in anycut if 'readers differ' not in bad.get(n, '') and 'not read by both' not in bad.get(n, '')]; same = [n for n in agreed if n not in bad]; other = sum(1 for n, w in bad.items() if w.startswith('another price'))
L = [(1, right >= 57, 'against the text, units of any kind right: %d of %d' % (right, len(anyk))), (2, py >= 24, 'units of the pansy parts judged pansy packets: %d of %d' % (py, len(pans))), (3, ncut >= 80, 'cut by the sealed cutter: %d of 92' % ncut),
     (4, (10 * len(same) >= 9 * len(agreed)) if agreed else None, 'against the print, units of any kind cut and agreed on by the two readers: %d; THE SAME: %d' % (len(agreed), len(same))), (5, other <= 2, 'units with another price by both readers (all kinds): %d' % other)]
for n, v, w in L: print('   line %d (odds %.2f): %s. Found: %s' % (n, od[n], {True: 'HELD', False: 'FAILED', None: 'VOID'}[v], w))
sc = [(od[n], v) for n, v, w in L if v is not None]; print('SHEET 2: %d lines scored, %d held, %d failed; Brier %.3f (the same odds of 0.50 on every line: %.3f)' % (len(sc), sum(v for o, v in sc), sum(not v for o, v in sc), sum((o - v) ** 2 for o, v in sc) / len(sc), 0.25))
