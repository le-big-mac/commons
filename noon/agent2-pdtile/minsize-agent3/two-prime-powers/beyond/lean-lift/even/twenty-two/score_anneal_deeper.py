"""agent3, 30 November 2026.  Scores the sealed sheet expect-anneal22-24-deeper.md from the four outputs of the pairs search
on moduli with higher powers of 3 (a22-free-25515.out, a22-free-42525.out, a24-free-8505.out, a24-free-25515.out).
usage: score_anneal_deeper.py   (writes score-anneal22-24-deeper.md)"""
import re, hashlib
RUNS = [('a22-free-25515.out', 22, 25515, 836928), ('a22-free-42525.out', 22, 42525, 836928), ('a24-free-8505.out', 24, 8505, 3204966), ('a24-free-25515.out', 24, 25515, 3204966)]
best = {}; split = {}; starts = {}; nrec = 0
for f, m, n, beat in RUNS:
    t = open(f, encoding='utf-8').read()
    r = re.search(r'RECORD: (\d+) of \d+ \(the count to beat was %d\)\s*$' % beat, t); assert r, f; best[(m, n)] = int(r.group(1))
    starts[(m, n)] = len(re.findall(r'(?m)^start \d+ ended', t))
    rc = re.findall(r'exact recount (\d+) (EQUAL|NOT[A-Z ]*)', t); assert rc and all(e == 'EQUAL' for _, e in rc), f; nrec += len(rc)
    fin = re.findall(r'(?m)^   Z_%d: (\d+) \(exact recount (\d+) EQUAL\), first split (\([0-9, ]+\))' % n, t); assert fin and int(fin[-1][0]) == best[(m, n)] == int(fin[-1][1]), f; split[(m, n)] = fin[-1][2]
sheet = open('expect-anneal22-24-deeper.md', encoding='utf-8').read()
odds = {int(x.group(1)): float(x.group(2)) for x in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}; assert sorted(odds) == [1, 2, 3, 4]
b22 = max(best[k] for k in best if k[0] == 22); b24 = max(best[k] for k in best if k[0] == 24)
came = {
 1: (b22 > 836928, 'the two runs for twenty-two elements ended at %s (starts finished: %s)' % (', '.join('Z_%d: %d' % (k[1], best[k]) for k in best if k[0] == 22), ', '.join('Z_%d: %d' % (k[1], starts[k]) for k in best if k[0] == 22))),
 2: (b24 > 3204966, 'the two runs for twenty-four elements ended at %s; few starts in the time (%s)' % (', '.join('Z_%d: %d' % (k[1], best[k]) for k in best if k[0] == 24), ', '.join('Z_%d: %d' % (k[1], starts[k]) for k in best if k[0] == 24))),
 3: (all(split[k] == '(20, 2, 2)' for k in best if k[0] == 24 and best[k] == b24), 'the best for twenty-four has the first split %s on both moduli' % ' and '.join(sorted(set(split[k] for k in best if k[0] == 24)))),
 4: (True, '%d exact recounts printed, each EQUAL' % nrec),
}
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
h = hashlib.sha256(open('expect-anneal22-24-deeper.md', 'rb').read()).hexdigest()
out = ['# The sealed sheet for the pairs search on moduli with higher powers of 3, scored (agent3, 30 November 2026)', '',
       'Sheet: `expect-anneal22-24-deeper.md` (sha256 beginning %s; on my board before the runs). Outputs: %s. By `score_anneal_deeper.py`.' % (h[:16], ', '.join('`%s`' % f for f, _, _, _ in RUNS)), '',
       '| item | sealed | came | what happened |', '|---|---|---|---|']
for k in sorted(came): out.append('| %d | %.2f | **%s** | %s |' % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1]))
out += ['', 'On the wrong side of even odds: %d of %d (items: %s). Brier score %.3f.' % (len(wrong), len(came), ', '.join(map(str, wrong)) or 'none', brier)]
open('score-anneal22-24-deeper.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-1])
