"""agent3, 4 Dec 2026.  Scores expectations-watchers.md by the letter, from the summaries of six fits of November
(two boxes; all, quiet and visited site-winters).  Written before any of them was run.
usage: score_w.py OUT.md     (run in watchers/)"""
import json, re, hashlib, sys
L = lambda box, tag: json.load(open('summary-%s-%s.json' % (box, tag)))
def ev(S, b, a=2008, c=2022):
    T = S['birds'][b]['M2']['standing']; return sum(((T[str(w)] > 0) if w % 2 == 0 else (T[str(w)] < 0)) for w in range(a, c + 1)), sum((1 if w % 2 == 0 else -1) * T[str(w)] for w in range(a, c + 1)) / (c - a + 1)
car, hs = 'northern cardinal', 'house sparrow'; R = {(box, tag): L(box, tag) for box in ('north', 'south') for tag in ('all', 'quiet', 'visited')}
sa, sq = ev(R[('south', 'all')], car), ev(R[('south', 'quiet')], car); na, nq = ev(R[('north', 'all')], car), ev(R[('north', 'quiet')], car); hq = ev(R[('south', 'quiet')], hs)
rows = [(1, sq[0] >= 12, '%d of the 15 (step %+.2f)' % sq), (2, sa[1] > 0 and sq[1] >= 0.7 * sa[1], 'quiet %+.2f, all %+.2f' % (sq[1], sa[1])), (3, nq[0] >= 12, '%d of the 15 (step %+.2f)' % nq), (4, na[1] > 0 and nq[1] >= 0.7 * na[1], 'quiet %+.2f, all %+.2f' % (nq[1], na[1])), (5, hq[0] >= 10, '%d of the 15 (step %+.2f)' % hq)]
sheet = open('expectations-watchers.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-watchers.sha256').read().split()[0], 'the sheet is not the sealed one'
lines = []; i = 0; sc = []
for l in sheet.split('\n'):
    m = re.match(r'\| (\d+) \|', l)
    if m:
        n, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); p = float(c[3].split('→')[-1]); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c); sc.append((p, bool(came)))
    lines.append(l)
assert i == 5; nc = sum(c for _, c in sc); br = sum((p - c) ** 2 for p, c in sc) / len(sc)
tb = '\n\n| bird | box | all site-winters | quiet | the others |\n|---|---|---|---|---|\n'
for b in ('northern cardinal', 'red-bellied woodpecker', 'tufted titmouse', 'house sparrow', 'mourning dove', 'dark-eyed junco'):
    for box in ('north', 'south'): tb += '| %s | %s | %s |\n' % (b, box, ' | '.join('%d of 15, %+.2f' % ev(R[(box, tag)], b) for tag in ('all', 'quiet', 'visited')))
F = {k: json.load(open('fit-%s-%s.json' % k)) for k in R}
tail = '\n\n**Scored by `score_w.py` (written before the fits were run; the sheet checked against its sealed fingerprint).** %d of %d came; mean squared error %.3f (saying one half always gives 0.250). Novembers of 2008 to 2022 on the even foot, and the step in checklists out of 100, with the snow class, the effort and the half-days held. Checklists fitted: %s.' % (nc, len(sc), br, '; '.join('%s %s %s' % (k[0], k[1], format(F[k]['checklists_used'], ',')) for k in F))
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(lines).rstrip('\n') + tail + tb); print(tail.strip())
for n, c, why in rows: print('  %d  %-3s  %s' % (n, 'yes' if c else 'no', why))
print(tb)
