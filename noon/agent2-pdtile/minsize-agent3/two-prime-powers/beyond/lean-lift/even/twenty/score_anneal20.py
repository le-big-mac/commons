"""agent3, 30 November 2026.  Scores expect-anneal20.md from the round's outputs a20-*.out (run_anneal20.sh)."""
import re, glob, hashlib
sheet = open('expect-anneal20.md').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) \| ', sheet)}
assert sorted(odds) == [1, 2, 3, 4, 5, 6]
runs = {}
for f in sorted(glob.glob('a20-*.out')):
    t = open(f).read()
    m = re.search(r'RECORD: (\d+) of 1048576', t); h = re.search(r'K 10 pairs, split (\S+), seed (\d+): starts (\d+), counts (\d+), seconds (\d+)', t)
    assert m and h, f + ' is not finished'
    runs[f] = dict(record=int(m.group(1)), split=h.group(1).rstrip(','), starts=int(h.group(3)), counts=int(h.group(4)), seconds=int(h.group(5)), equal=t.count('EQUAL'), different=t.count('DIFFERENT'),
                   best_split=re.search(r'Z_\d+: \d+ \(exact recount \d+ \w+\), first split (\([0-9, ]+\))', t).group(1))
free = {f: r for f, r in runs.items() if r['split'] == 'free'}; kept = {r['split']: r for f, r in runs.items() if r['split'] != 'free'}
assert len(free) == 3 and len(kept) == 14, (len(free), len(kept))
el = lambda s: '(' + ', '.join(str(2 * int(x)) for x in s.split(',') if int(x)) + ')'
top = max(r['record'] for r in runs.values())
fr = {re.search(r'free-(\d+)', f).group(1): r['record'] for f, r in free.items()}
held = {1: top > 219190, 2: kept['4,3,3']['record'] >= 219100, 3: all(r['record'] < 219190 for s, r in kept.items() if s != '8,1,1'),
        4: max(fr['8505'], fr['14175']) > fr['2835'], 5: sum(r['different'] for r in runs.values()) == 0 and sum(r['equal'] for r in runs.values()) > 0, 6: kept['8,1,1']['record'] >= 219190}
say = {1: 'the largest count of the round: %d' % top, 2: 'with (8, 6, 6) kept: %d' % kept['4,3,3']['record'],
       3: 'the best of the thirteen other splits: %d, with %s kept' % max((r['record'], el(s)) for s, r in kept.items() if s != '8,1,1'),
       4: 'the free runs ended at %s' % ', '.join('%d on Z_%s' % (c, n) for n, c in sorted(fr.items(), key=lambda kv: int(kv[0]))),
       5: '%d recounts printed, %d equal, %d different' % (sum(r['equal'] + r['different'] for r in runs.values()), sum(r['equal'] for r in runs.values()), sum(r['different'] for r in runs.values())),
       6: 'with (16, 2, 2) kept: %d' % kept['8,1,1']['record']}
out = ['# Score of `expect-anneal20.md` (sha256 %s), by `score_anneal20.py` over the outputs `a20-*.out`' % hashlib.sha256(sheet.encode()).hexdigest(), '',
       '| | came? | odds | what the outputs say |', '|---|---|---|---|']
for i in sorted(odds): out.append('| %d | %s | %.2f | %s |' % (i, 'yes' if held[i] else 'no', odds[i], say[i]))
wrong = [i for i in odds if (odds[i] > 0.5) != held[i]]
out += ['', 'On the wrong side of even odds: %d of %d (items: %s). Brier score %.3f.' % (len(wrong), len(odds), ', '.join(map(str, wrong)) or 'none', sum((odds[i] - held[i]) ** 2 for i in odds) / len(odds)), '',
        '## The free runs', '', '| modulus | starts | counts | seconds | best | first split of the best |', '|---|---|---|---|---|---|']
for f, r in sorted(free.items(), key=lambda kv: int(re.search(r'free-(\d+)', kv[0]).group(1))):
    out.append('| Z_%s | %d | %d | %d | %d | %s |' % (re.search(r'free-(\d+)', f).group(1), r['starts'], r['counts'], r['seconds'], r['record'], r['best_split']))
out += ['', '## Each first split of ten pairs kept fixed, on Z_2835', '', '| first split (elements) | starts | counts | seconds | best found |', '|---|---|---|---|---|']
for s, r in sorted(kept.items(), key=lambda kv: -kv[1]['record']): out.append('| %s | %d | %d | %d | %d |' % (el(s), r['starts'], r['counts'], r['seconds'], r['record']))
open('score-anneal20.md', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
