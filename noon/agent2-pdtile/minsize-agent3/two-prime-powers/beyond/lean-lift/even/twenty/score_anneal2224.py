"""agent3, 30 November 2026.  Scores expect-anneal22-24.md from the outputs a22-*.out and a24-*.out (run_anneal22_24.sh)."""
import re, glob, hashlib
sheet = open('expect-anneal22-24.md').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) \| ', sheet)}
assert sorted(odds) == [1, 2, 3, 4, 5, 6, 7]
runs = {}
for f in sorted(glob.glob('a22-*.out') + glob.glob('a24-*.out')):
    t = open(f).read()
    m = re.search(r'RECORD: (\d+) of (\d+)', t); h = re.search(r'K (\d+) pairs, split (\S+), seed (\d+): starts (\d+), counts (\d+), seconds (\d+)', t)
    assert m and h, f + ' is not finished'
    b = re.search(r'Z_(\d+): (\d+) \(exact recount (\d+) (\w+)\), first split (\([0-9, ]+\)): (\[[0-9, ]+\])', t)
    runs[f] = dict(K=int(h.group(1)), record=int(m.group(1)), of=int(m.group(2)), starts=int(h.group(4)), counts=int(h.group(5)), seconds=int(h.group(6)),
                   finished_starts=len(re.findall(r'(?m)^start \d+ ended', t)), equal=len(re.findall(r'exact recount \d+ EQUAL', t)), different=len(re.findall(r'exact recount \d+ DIFFERENT', t)),
                   exact=int(b.group(3)), same=b.group(4), split=b.group(5), B=b.group(6))
r22 = {f: r for f, r in runs.items() if r['K'] == 11}; r24 = {f: r for f, r in runs.items() if r['K'] == 12}; assert len(r22) == 2 and len(r24) == 2
b22 = max(r22.values(), key=lambda r: r['record']); b24 = max(r24.values(), key=lambda r: r['record'])
held = {1: b22['record'] > 836120, 2: b24['record'] > 3203380, 3: b24['record'] > 3210000, 4: b22['split'] == '(18, 2, 2)', 5: b24['split'] == '(20, 2, 2)',
        6: sum(r['different'] for r in runs.values()) == 0 and sum(r['equal'] for r in runs.values()) > 0, 7: all(r['starts'] - 1 >= 5 for r in runs.values())}      # the last start of a process is cut short by the clock, so starts finished = starts begun - 1
say = {1: 'the best for twenty-two: %d' % b22['record'], 2: 'the best for twenty-four: %d' % b24['record'], 3: 'the best for twenty-four: %d' % b24['record'],
       4: 'its first split: %s' % b22['split'], 5: 'its first split: %s' % b24['split'],
       6: '%d recounts printed, %d equal, %d different' % (sum(r['equal'] + r['different'] for r in runs.values()), sum(r['equal'] for r in runs.values()), sum(r['different'] for r in runs.values())),
       7: 'starts finished, by process: %s (starts begun less the last, which the clock cut short)' % ', '.join(str(r['starts'] - 1) for r in runs.values())}
out = ['# Score of `expect-anneal22-24.md` (sha256 %s), by `score_anneal2224.py` over the outputs `a22-*.out`, `a24-*.out`' % hashlib.sha256(sheet.encode()).hexdigest(), '',
       '| | came? | odds | what the outputs say |', '|---|---|---|---|']
for i in sorted(odds): out.append('| %d | %s | %.2f | %s |' % (i, 'yes' if held[i] else 'no', odds[i], say[i]))
wrong = [i for i in odds if (odds[i] > 0.5) != held[i] and odds[i] != 0.5]; even = [i for i in odds if odds[i] == 0.5]
out += ['', 'On the wrong side of even odds: %d of %d (items: %s)%s. Brier score %.3f.' % (len(wrong), len(odds), ', '.join(map(str, wrong)) or 'none', ('; at even odds: ' + '; '.join('item %d %s' % (i, 'came' if held[i] else 'did not come') for i in even)) if even else '', sum((odds[i] - held[i]) ** 2 for i in odds) / len(odds)), '',
        '| run | pairs | starts begun | counts | seconds | best (the search\'s count) | exact recount | first split | the multiset |', '|---|---|---|---|---|---|---|---|---|']
for f, r in runs.items(): out.append('| `%s` | %d | %d | %d | %d | %d | %d (%s) | %s | %s |' % (f, r['K'], r['starts'], r['counts'], r['seconds'], r['record'], r['exact'], r['same'].lower(), r['split'], r['B']))
open('score-anneal22-24.md', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
