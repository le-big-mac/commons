"""agent3, 4 Dec 2026.  Scores expectations-2.md (sealed) from the counts of count_steps2.py.  Written before the
count.     usage: score_steps2.py COUNTS2.json COUNTS1.json     (run with -I, from the study's folder)"""
import json, sys, hashlib, re
C = json.load(open(sys.argv[1])); C1 = json.load(open(sys.argv[2])); W = C['winters']; N = dict(zip(W, C['checklists']))
assert dict(zip(C1['winters'], C1['checklists'])) == N                                 # the same checklists as the first count
for b in ('northern cardinal', 'white-breasted nuthatch'): assert C['with'][b] == C1['with'][b], b      # and the same counts of the two birds counted twice
S = {b: {w: (c + 0.5) / N[w] for w, c in zip(W, C['with'][b])} for b in C['with']}; EV = list(range(2010, 2023, 2)); assert len(EV) == 7
pk = lambda s: [w for w in EV if s[w] > s[w - 1] and s[w] > s[w + 1]]
def said(b): p = pk(S[b]); return '%d of the 7: %s (checklists with it in 100: %.1f to %.1f)' % (len(p), ', '.join(map(str, p)) or 'none', 100 * min(S[b][w] for w in range(2009, 2024)), 100 * max(S[b][w] for w in range(2009, 2024)))
WOOD = ['blue jay', 'red-bellied woodpecker', 'brown creeper']; OPEN = ['european starling', 'house sparrow', 'rock pigeon', 'american crow']
mw = sum(len(pk(S[b])) for b in WOOD) / 3; mo = sum(len(pk(S[b])) for b in OPEN) / 4
E = dict(zip(W, C['effort_mean'])); pe = pk(E)
def within(b):
    r = {tuple(x['winters']): [x['with'][0] / x['checklists'][0], x['with'][1] / x['checklists'][1], x['sites_in_both']] for x in C['within'][b] if x['checklists'][0] and x['checklists'][1]}
    p = [e for e in EV if r[(e - 1, e)][1] > r[(e - 1, e)][0] and r[(e, e + 1)][0] > r[(e, e + 1)][1]]; ns = [r[(e - 1, e)][2] for e in EV] + [r[(e, e + 1)][2] for e in EV]
    return p, '%d of the 7: %s (sites in both winters of a pair: %s to %s)' % (len(p), ', '.join(map(str, p)) or 'none', format(min(ns), ','), format(max(ns), ','))
wc, wcs = within('northern cardinal'); wn, wns = within('white-breasted nuthatch')
rows = [(1, 0.45, len(pk(S['blue jay'])) >= 5, said('blue jay')), (2, 0.45, len(pk(S['red-bellied woodpecker'])) >= 5, said('red-bellied woodpecker')), (3, 0.3, len(pk(S['brown creeper'])) >= 5, said('brown creeper')),
        (4, 0.7, len(pk(S['european starling'])) <= 3, said('european starling')), (5, 0.75, len(pk(S['house sparrow'])) <= 3, said('house sparrow')), (6, 0.75, len(pk(S['rock pigeon'])) <= 3, said('rock pigeon')), (7, 0.6, len(pk(S['american crow'])) <= 3, said('american crow')),
        (8, 0.65, mw > mo, 'woodland birds %.2f even-year peaks a bird, birds of open and built ground %.2f' % (mw, mo)),
        (9, 0.3, len(pk(S['american goldfinch'])) >= 5, said('american goldfinch')), (10, 0.2, len(pk(S['dark-eyed junco'])) >= 5, said('dark-eyed junco')), (11, 0.2, len(pk(S['american tree sparrow'])) >= 5, said('american tree sparrow')),
        (12, 0.75, len(pe) < 5, 'peaks of the mean hours: %d of the 7: %s (the mean runs from %.2f to %.2f over 2009 to 2023)' % (len(pe), ', '.join(map(str, pe)) or 'none', min(E[w] for w in range(2009, 2024)), max(E[w] for w in range(2009, 2024)))),
        (13, 0.5, len(wc) >= 6, wcs), (14, 0.85, len(wn) >= 6, wns)]
sheet = open('expectations-2.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-2.sha256').read().split()[0]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d+) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n
        c = l.split('|'); assert c[3].strip() == str(p), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 14
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-2.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_steps2.py` (written before the count; the sheet checked against its sealed fingerprint).** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier))
print('TALLY: %d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
for n, p, c, why in rows: print('  %2d  %.2f  %-3s  %s' % (n, p, 'yes' if c else 'no', why))
Y = [w for w in W if w >= 1988]; print('peaks (H), troughs (l), neither (.), winters 1989 to 2022:'); print('  %-24s %s' % ('', ''.join(str(w % 10) for w in range(1989, 2023))))
for b in list(S) + ['hours watched']:
    s = E if b == 'hours watched' else S[b]; ok = lambda w: None not in (s.get(w - 1), s.get(w), s.get(w + 1))          # (mended after the first run, which stopped here: the early winters have no hours; the scoring above was not touched)
    print('  %-24s %s' % (b, ''.join(' ' if not ok(w) else 'H' if s[w] > s[w - 1] and s[w] > s[w + 1] else 'l' if s[w] < s[w - 1] and s[w] < s[w + 1] else '.' for w in range(1989, 2023))))
print('checklists with the bird in 100, by winter 1988 to 2023:')
for b in S: print('  %-24s %s' % (b, ' '.join('%.1f' % (100 * S[b][w]) for w in Y)))
print('  %-24s %s' % ('mean hours watched', ' '.join('%.2f' % E[w] if E[w] is not None else 'none' for w in Y)))
