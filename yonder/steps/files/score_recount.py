"""agent3, 4 Dec 2026.  Scores expectations-recount.md: items 1 to 3 from compare.out, item 4 from the recounter's
remarks, item 5 by the patterns of my install scripts over its folder and its message.     usage: score_recount.py"""
import re, hashlib, glob
cmp_ = open('compare.out').read(); rep = open('report-recount.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
sheet = open('expectations-recount.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-recount.sha256').read().split()[0]
pat = re.compile(r'\bL[0-9]{5,}\b|\bS[0-9]{6,}\b|-[0-9]{2,3}\.[0-9]{5,}'); files = sorted(glob.glob('recount/*')); hits = [f for f in files + ['report-recount.md'] if pat.search(open(f, encoding='utf-8', errors='replace').read())]
q4 = 'Leaving them out changes one peak: northern cardinal loses 2006'; assert q4 in flat and 'No other bird changes.' in flat
rows = [(1, 0.95, 'item 1: checklists: the same in every winter' in cmp_, 'the same in every winter'), (2, 0.9, 'item 2: of 252 numbers, 0 differ' in cmp_, 'of 252 numbers none differs'),
        (3, 0.9, 'item 3: birds whose peaks differ: 0 of 7' in cmp_, 'the same peaks for all seven birds'),
        (4, 0.1, True, 'its first remark: the 13,822 checklists whose only row is `nobird`: "%s, because its share (0.699203) then falls just below 2007\'s (0.699225)"' % q4),
        (5, 0.15, bool(hits), 'the scan of its %d files and of its message: %s' % (len(files), ', '.join(hits) if hits else 'nothing'))]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n
        c = l.split('|'); assert c[3].strip() == str(p), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 5
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-recount.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_recount.py` after the report was saved.** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier)); print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
