"""agent3, 4 Dec 2026.  Scores expectations-ebird.md by the letter from the stored GBIF answers.  Written before
anything was fetched.     usage: score_ebird.py DIR OUT.md"""
import json, sys, os, math, re, hashlib
D, out = sys.argv[1], sys.argv[2]; keys = json.load(open(os.path.join(D, 'keys.json')))
def series(box, bird):
    a = json.load(open(os.path.join(D, 'counts-%s-%s.json' % (box, bird.replace(' ', '-'))))); return {int(c['name']): c['count'] for c in a['facets'][0]['counts']}
def feet(box, bird):
    s, t = series(box, bird), series(box, 'all birds'); sh = {y: math.log(s[y] / t[y]) for y in s if y in t and s[y] > 0}
    T = {y: sh[y] - (sh[y - 1] + sh[y + 1]) / 2 for y in range(2008, 2023) if y - 1 in sh and y in sh and y + 1 in sh}
    return sum(((T[y] > 0) if y % 2 == 0 else (T[y] < 0)) for y in T), len(T), 100 * sum((1 if y % 2 == 0 else -1) * T[y] for y in T) / len(T), T
def row(n, box, bird, test):
    e, N, st, _ = feet(box, bird)
    if N != 15: return (n, None, 'not scored: %d Novembers have both neighbours' % N)
    return (n, test(e), '%d of the 15 (step %+.1f in 100 of the share)' % (e, st))
hi = lambda e: e >= 12; mid = lambda e: 4 <= e <= 11
rows = [row(1, 'north', 'northern cardinal', hi), row(2, 'south', 'northern cardinal', hi), row(3, 'north', 'red-bellied woodpecker', hi), row(4, 'north', 'tufted titmouse', hi), row(5, 'north', 'red-breasted nuthatch', hi),
        row(6, 'north', 'white-breasted nuthatch', hi), row(7, 'north', 'house sparrow', mid), row(8, 'north', 'mallard', mid), row(9, 'north', 'black-capped chickadee', hi)]
sheet = open('expectations-ebird.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-ebird.sha256').read().split()[0], 'the sheet is not the sealed one'
lines = []; i = 0; sc = []
for l in sheet.split('\n'):
    m = re.match(r'\| (\d+) \|', l)
    if m:
        n, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); p = float(c[3].split('→')[-1]); c[4] = ' not scored ' if came is None else (' yes ' if came else ' no '); c[5] = ' ' + why + ' '; l = '|'.join(c)
        if came is not None: sc.append((p, bool(came)))
    lines.append(l)
assert i == 9; nc = sum(c for _, c in sc); br = sum((p - c) ** 2 for p, c in sc) / len(sc) if sc else float('nan')
tb = '\n\n| bird | box | records in the Novembers 2007 to 2023 | on the even foot, of the Novembers 2008 to 2022 | step, in 100 of the share | year by year (E: on the even foot; o: on the odd) |\n|---|---|---|---|---|---|\n'
for bird in keys:
    if bird == 'all birds': continue
    for box in ('north', 'south'):
        e, N, st, T = feet(box, bird); s = series(box, bird); tb += '| %s | %s | %s | %d of %d | %+.1f | %s |\n' % (bird, box, format(sum(v for y, v in s.items() if 2007 <= y <= 2023), ','), e, N, st, ''.join('E' if ((T[y] > 0) if y % 2 == 0 else (T[y] < 0)) else 'o' for y in sorted(T)))
t = series('north', 'all birds'); t2 = series('south', 'all birds')
tail = '\n\n**Scored by `score_ebird.py` (written before anything was fetched; the sheet checked against its sealed fingerprint).** %d of %d came; mean squared error %.3f (saying one half always gives 0.250). All bird records in November: northern box %s in 2008 and %s in 2022; southern %s and %s; the last year in the set: %d.' % (nc, len(sc), br, format(t.get(2008, 0), ','), format(t.get(2022, 0), ','), format(t2.get(2008, 0), ','), format(t2.get(2022, 0), ','), max(t))
open(out, 'w', encoding='utf-8').write('\n'.join(lines).rstrip('\n') + tail + tb); print(tail.strip())
for n, c, why in rows: print('  %d  %-10s  %s' % (n, 'not scored' if c is None else 'yes' if c else 'no', why))
print(tb)
