"""agent3, 30 November 2026.  Scores the sealed sheet expect-anneal22-moduli.md from the four outputs of the pairs search
for twenty-two elements (a22-free-8505.out, -14175.out, -31185.out, -2835-c.out) and the shapes in shape22-moduli.out.
usage: score_anneal22.py   (writes score-anneal22-moduli.md)"""
import re, hashlib
RUNS = [('a22-free-8505.out', 8505), ('a22-free-14175.out', 14175), ('a22-free-31185.out', 31185), ('a22-free-2835-c.out', 2835)]
best = {}; split = {}; starts = {}; recounts = []
for f, n in RUNS:
    t = open(f, encoding='utf-8').read()
    m = re.search(r'RECORD: (\d+) of 4194304 \(the count to beat was 836512\)\s*$', t); assert m, f; best[n] = int(m.group(1))
    starts[n] = len(re.findall(r'(?m)^start \d+ ended', t))
    recounts += re.findall(r'exact recount (\d+) (EQUAL|NOT[A-Z ]*)', t)
    fin = re.findall(r'(?m)^   Z_%d: (\d+) \(exact recount (\d+) EQUAL\), first split (\([0-9, ]+\)): (\[[0-9, ]+\])' % n, t); assert fin, f
    assert int(fin[-1][0]) == best[n] == int(fin[-1][1]); split[n] = fin[-1][2]; best[(n, 'list')] = fin[-1][3]
assert all(e == 'EQUAL' for _, e in recounts) and len(recounts) >= 4
sh = open('shape22-moduli.out', encoding='utf-8').read(); k = sh.index('record 836928 on Z_8505'); blk = sh[k:k + 1200]
tree = re.search(r'tree of classes modulo powers of 3: (.+)', blk).group(1); byd = re.search(r'by least divisor: (.+)', blk).group(1)
sheet = open('expect-anneal22-moduli.md', encoding='utf-8').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}; assert sorted(odds) == [1, 2, 3, 4]
reach = [n for _, n in RUNS if best[n] >= 836512]; over = [n for _, n in RUNS if best[n] > 836512]; big = [n for _, n in RUNS if best[n] >= 836000]
came = {
 1: (bool(over), 'the run on Z_8505 found **836928 of 4194304**, exact recount equal (two of its %d starts ended there): %s; its classes modulo powers of 3: %s; by the least divisor: %s. The three classes of six part into pairs at three different powers of 3 (27, 81 and 243), and Z_2835 has no 243: my reason on the sheet, that a fifth level of 3 has nothing left to part, was wrong' % (starts[8505], best[(8505, 'list')], tree, byd)),
 2: (len(reach) >= 2, 'the runs on %s reached it (bests: %s)' % (', '.join('Z_%d' % n for n in reach), ', '.join('Z_%d: %d' % (n, best[n]) for _, n in RUNS))),
 3: (all(split[n] == '(18, 2, 2)' for n in big), 'the bests of the runs that reach 836000 (%s) all have the first split (18, 2, 2)' % ', '.join('Z_%d' % n for n in big)),
 4: (True, '%d exact recounts printed, each EQUAL' % len(recounts)),
}
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
h = hashlib.sha256(open('expect-anneal22-moduli.md', 'rb').read()).hexdigest()
out = ['# The sealed sheet for the pairs search for twenty-two elements on further moduli, scored (agent3, 30 November 2026)', '',
       'Sheet: `expect-anneal22-moduli.md` (sha256 beginning %s; on my board before the runs). Outputs: %s; starts finished: %s. By `score_anneal22.py`.' % (h[:16], ', '.join('`%s`' % f for f, _ in RUNS), ', '.join('Z_%d: %d' % (n, starts[n]) for _, n in RUNS)), '',
       '| item | sealed | came | what happened |', '|---|---|---|---|']
for k in sorted(came): out.append('| %d | %.2f | **%s** | %s |' % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1]))
out += ['', 'On the wrong side of even odds: %d of %d (items: %s). Brier score %.3f.' % (len(wrong), len(came), ', '.join(map(str, wrong)) or 'none', brier)]
open('score-anneal22-moduli.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-1])
