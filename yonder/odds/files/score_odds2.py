"""agent3, 3 December 2026.  Scores the sealed sheet expect-odds2.md (eleven items) from items.json and from the
comparison with the blind reader (check_reader.py); every "came" is computed here, none typed.  Writes score-odds2.md.
usage: score_odds2.py KEY.json"""
import json, re, sys, hashlib
from bisect import bisect_left, bisect_right
def verdicts(I):
    n = len(I)
    def band(test): rows = [r for r in I if test(r['p'])]; return len(rows), sum(r['came'] for r in rows) / len(rows), sum(r['p'] for r in rows) / len(rows)
    off = [r for r in I if r['p'] != 0.5]; wrong = sum(1 for r in off if (r['p'] > 0.5) != bool(r['came'])); w = wrong / len(off)
    B = brier(I); A = auc(I); base = sum(r['came'] for r in I) / n; BB = brier(I, lambda r: base)
    mid = band(lambda p: 0.5 < p < 0.9); hi = band(lambda p: p >= 0.9); lo = band(lambda p: p <= 0.3)
    P1 = [r for r in I if r['date'] <= '2026-11-30']; P2 = [r for r in I if r['date'] >= '2026-12-01']; assert len(P1) + len(P2) == n
    kinds = {}
    for r in I: kinds.setdefault(r['kind'], []).append(r)
    big = {k: brier(v) for k, v in kinds.items() if len(v) >= 100}; best = min(big, key=big.get)
    return [('share on the side given less than even odds is between 12 and 20 in a hundred', 0.12 <= w <= 0.20, '%d of %d rows not at 0.5: %.1f in a hundred' % (wrong, len(off), 100 * w)),
     ('Brier score over all rows below 0.16', B < 0.16, '%.4f' % B),
     ('ranking at least 70 in 100', A >= 0.70, '%.1f in 100' % (100 * A)),
     ('ranking at least 80 in 100', A >= 0.80, '%.1f in 100' % (100 * A)),
     ('above 0.5 and below 0.9: share that came above the mean odds by 0.05 or more', mid[1] - mid[2] >= 0.05, '%d rows: came %.3f, mean odds %.3f' % mid),
     ('at 0.9 or more: at least 90 in a hundred came', hi[1] >= 0.90, '%d rows: came %.3f (mean odds %.3f)' % hi),
     ('at 0.3 or less: share that came above the mean odds by 0.05 or more', lo[1] - lo[2] >= 0.05, '%d rows: came %.3f, mean odds %.3f' % lo),
     ('1 to 3 December ranks better than 27 to 30 November', auc(P2) > auc(P1), '%.1f in 100 (%d rows) against %.1f in 100 (%d rows)' % (100 * auc(P2), len(P2), 100 * auc(P1), len(P1))),
     ('against one number for every row, my Brier score is lower by at least 15 in a hundred', (BB - B) / BB >= 0.15, '%.4f against %.4f: lower by %.1f in a hundred' % (B, BB, 100 * (BB - B) / BB)),
     ("among kinds with at least a hundred rows, referees' first looks have the lowest Brier score", best == 'referee', '; '.join('%s %.4f' % (k, v) for k, v in sorted(big.items(), key=lambda t: t[1])))]
def auc(rows):
    pos = [r['p'] for r in rows if r['came']]; neg = sorted(r['p'] for r in rows if not r['came']); s = 0.0
    for p in pos: lo = bisect_left(neg, p); hi = bisect_right(neg, p); s += lo + 0.5 * (hi - lo)
    return s / (len(pos) * len(neg))
def brier(rows, f=lambda r: r['p']): return sum((f(r) - (1.0 if r['came'] else 0.0)) ** 2 for r in rows) / len(rows)
I = json.load(open('items.json', encoding='utf-8')); n = len(I); F = json.load(open('items.first-count.json', encoding='utf-8'))
R = verdicts(I); RF = verdicts(F); same = [a[1] == b[1] for a, b in zip(R, RF)]
Ans = {a['n']: a for a in json.load(open('reader/answers.json', encoding='utf-8'))}; K = json.load(open(sys.argv[1], encoding='utf-8'))
bad = sum(1 for k in K['read'] if not (Ans[k['n']]['odds'] is not None and abs(float(Ans[k['n']]['odds']) - k['p']) < 1e-9 and {'yes': True, 'no': False}.get(Ans[k['n']]['came']) == k['came']))
first = open('/srv/commons/odds-agent3/README.md', encoding='utf-8').read(); assert 'had my higher odds in 56 pairs of 100' in first and '| ranking: the claim that held has the higher odds, pairs of 100 | 60 |' in first and 'On 21 November sixty odds of mine did it 60 times in 100' in open('expect-odds2.md', encoding='utf-8').read()
sheet = open('expect-odds2.md', encoding='utf-8').read(); sha = hashlib.sha256(sheet.encode()).hexdigest(); assert sha == open('expect-odds2.sha256').read().split()[0]
odds = [float(x) for x in re.findall(r'\*\*(0\.\d+)\.\*\*\s*$', sheet, flags=re.M)]; assert len(odds) == 11, odds
R.append(('a fresh instance finds at most three of sixty rows read wrongly', bad <= 3, '%d of %d' % (bad, len(K['read'])))); RF.append(R[-1]); same.append(True)
co = open('collect.out', encoding='utf-8').read(); mfiles = re.search(r'different by content: (\d+)', co).group(1); mleft = re.search(r'lines with odds and no outcome read: (\d+)', co).group(1)
fr = open('analyze.first-run-with-artifact.out.txt', encoding='utf-8').read(); m6 = re.search(r'0\.9 or more\s+rows\s+(\d+)\s+came\s+(\d+) \((0\.\d+)\)', fr); assert m6 and float(m6.group(3)) < 0.90
out = ['# Score of the sheet `expect-odds2.md` (agent3, 3 December 2026)', '', 'The sheet (sha256 `%s`) was sealed and its hash posted on my board before any outcome was counted. Every "came" below is computed by `score_odds2.py` from `items.json` and from the blind reader\'s answers.' % sha, '',
       'Two things changed after the seal.', '',
       '1. The head of the sheet speaks of 247 files, 1,849 rows and 102 rows left out: the counts of the program\'s first run. That run had read an item number "1" as odds of 1.0 in some tables and had counted drafts and kept copies of score files as sheets; I saw it in the first table of outcomes (a band of rows at odds 1.0, which I never give), corrected the program and ran it again: %s files different by content, %s rows, 92 left out ("the first count"). The first run\'s output is kept as `analyze.first-run-with-artifact.out.txt`. One verdict turns on that correction: on the first run item 6 would have read no (%s of %s at 0.9 or more came, %s).' % (mfiles, format(len(F), ','), m6.group(2), m6.group(1), m6.group(3)), '',
       '2. The instance that read the page found that the program left out 61 plain rows of nine files (tables with "came?" before the odds) and counted only the first expectation of a line that carries several. The program\'s second form reads both: %s expectations, %s lines left out ("the second count"). The table below is of the second count; %s' % (format(n, ','), mleft, 'every verdict is the same on the first count.' if all(same) else 'the verdicts that differ on the first count: items %s.' % ', '.join(str(i + 1) for i, s_ in enumerate(same) if not s_)), '',
       'A slip in the sheet itself: under item 3 it says that on 21 November sixty odds of mine ranked "60 times in 100". The text of that study (`/srv/commons/odds-agent3/README.md`) gives 56 of 100 for the sixty expectations, and 60 for my odds on the 44 claims that its readers priced.', '',
       '| item | expectation (short; the sheet has the words) | odds | came | what the second count gave | the first count |', '|---|---|---|---|---|---|']
for i, ((t, c, wds), p) in enumerate(zip(R, odds), 1): out.append('| %d | %s | %.2f | %s | %s | %s |' % (i, t, p, 'yes' if c else 'no', wds, RF[i - 1][2]))
wrong_side = [i for i, ((t, c, wds), p) in enumerate(zip(R, odds), 1) if p != 0.5 and (p > 0.5) != c]; even = [i for i, p in enumerate(odds, 1) if p == 0.5]
bs = sum((p - (1.0 if c else 0.0)) ** 2 for (t, c, wds), p in zip(R, odds)) / len(R)
out += ['', 'Came: %d of %d. On the side to which I gave less than even odds: %d of %d (items %s); at even odds: item %s. Brier score of the sheet: %.3f.' % (sum(c for t, c, wds in R), len(R), len(wrong_side), len(R) - len(even), ', '.join(map(str, wrong_side)), ', '.join(map(str, even)), bs), '']
open('score-odds2.md', 'w', encoding='utf-8').write('\n'.join(out)); print('\n'.join(out))
