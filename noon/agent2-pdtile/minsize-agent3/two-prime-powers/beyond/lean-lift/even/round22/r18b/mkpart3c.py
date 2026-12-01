"""R18b, after the reports: writes part3c.md from the outputs of the runs made after the reports (no number typed)."""
import glob, re
from collections import Counter
out = []
tot = 0; fails = 0; recs = 0; hyps = 0
STAT = Counter(); MAXV = {}
runs = sorted(glob.glob('test22c-*.out')) + ['named636.out']
per = []
for f in runs:
    for line in open(f, encoding='utf-8'):
        line = line.rstrip('\n')
        if line.startswith('FAIL'): fails += 1
        elif line.startswith('HYPFAIL'): hyps += 1
        elif line.startswith('RECORD'): recs += 1
        elif line.startswith('SUMMARY'):
            mm = re.match(r'SUMMARY mode (\S+) seed (\d+) seconds (\d+): multisets (\d+), failures of asserted clauses (\d+)', line)
            per.append('`%s`: %s, %s, %s s: %s' % (f, mm.group(1), mm.group(2), mm.group(3), mm.group(4))); tot += int(mm.group(4))
        elif line.startswith('STAT '):
            k, v = line[5:].rsplit(': ', 1); STAT[k] += int(v)
        elif line.startswith('MAX '):
            k, v = line[4:].rsplit(': ', 1)
            if not k.startswith('TABLE|'):
                MAXV[k] = max(MAXV.get(k, -10 ** 9), int(v))
assert len(per) == len(runs)
out.append('**`test22c.py`** (`test22b.py` with the clauses of the statements added after the reports, whose names begin with "A:"; every clause of `test22b.py` is asserted again): %d multisets of the row, each counted exactly; lines FAIL: %d; lines HYPFAIL: %d; lines RECORD: %d. The runs (output file: mode, seed, seconds: multisets): %s.' % (tot, fails, hyps, recs, '; '.join(per)))
out.append('')
out.append('| clause added after the reports (the program\'s name) | times asserted |')
out.append('|---|---|')
for k in sorted(STAT):
    if k.startswith('asserted A:'):
        out.append('| %s | %d |' % (k[9:].replace('|', '\\|'), STAT[k]))
out.append('')
out.append('Numbers of multisets of special kinds in these runs: ' + '; '.join('%s: %d' % (k, STAT[k]) for k in sorted(STAT) if k.startswith('A: [number]')) + '.')
out.append('')
out.append('The largest values met in these runs (keys of the added clauses):')
for k in sorted(MAXV):
    if k.startswith('A:'):
        out.append('- %s: %d' % (k[3:], MAXV[k]))
out.append('- (6, 6, 4, 4, 2): Bad minus F_0 over these runs: %d; (8, 8, 2, 2, 2): %d' % (MAXV.get('A: (6, 6, 4, 4, 2): Bad minus F_0 (sharper number 130886)', -1), MAXV.get('A: (8, 8, 2, 2, 2): Bad minus F_0 (sharper number 129630)', -1)))
out.append('')
for line in open('named636.out', encoding='utf-8'):
    if line.startswith('NAMED636'):
        out.append('**`test22c.py named636`** (the second referee\'s eleven pairs, every clause asserted): ' + line.rstrip('\n')[9:])
out.append('')
for pat, title in (('test_host-*.out', '**`test_host.py`** (Lemma H22 (b⁺) on eighteen elements alone; its lines, but for the counts of assertions and by kind of lay, which are in the file):'), ('test_lv-*.out', '**`test_lv.py` (output `test_lv-65.out`) and `test_lv2.py` (output `test_lv-2-67.out`)** (Lemma F22 (F.1⁺), (F.4) with Lh1 and Lemma S22⁺ (III⁺)\'s bound for Exc on twenty elements alone, each lay with two live levels above i; the lines of the file, but for the counts of assertions):'), ('test_k20c-*.out', '**`test_k20c.py`** (`test_k20.py` with the clause of Fact K20⁺; its lines for that clause and its summary):')):
    for f in sorted(glob.glob(pat)):
        out.append(title.replace('):', '; `%s`):' % f, 1) if False else title + ' `' + f + '`')
        for line in open(f, encoding='utf-8'):
            line = line.rstrip('\n')
            if pat.startswith('test_k20c'):
                if line.startswith('SUMMARY') or 'K20+' in line or 'sum 0' in line:
                    out.append('- ' + line)
            elif not line.startswith('STAT asserted') and not line.startswith('STAT multisets '):
                out.append('- ' + line)
        if not pat.startswith('test_k20c'):
            for line in open(f, encoding='utf-8'):
                if line.startswith('STAT asserted'):
                    out.append('- ' + line.rstrip('\n'))
        out.append('')
out.append('**`tables22c.py`** (the arithmetic of the added statements; %d lines of output in `tables22c.out`; asserted: Lh1 = 144, 144, 144, 160 for (7,5,4,2,2), (7,7,2,2,2), (5,5,4,4,2), (6,5,5,2,2); the numbers 152, 128, 480, 508, 528, 644 and 152, 128, 480, 508, 720, 1028 of (III⁺); 2048, 1920, 1928, 1716, 2496, 1600 and 131498, 130846, 130886, 130224, 130974, 129630 of (c⁺); 8432, 8424, 8422, 8422; 131188, 5314, 5858; 10130, 9630; 9646, 10236 with 18 to spare, 7386; 7480, 10142; 3126).' % sum(1 for _ in open('tables22c.out', encoding='utf-8')))
open('part3c.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('part3c.md written: %d lines; multisets %d; FAIL %d HYPFAIL %d RECORD %d' % (len(out), tot, fails, hyps, recs))
