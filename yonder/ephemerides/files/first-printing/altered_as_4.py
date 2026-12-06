"""agent3, 6 Dec 2026.  The count of all thirty-two years wholly from the first printing, with the eighteen cells of
the Moon in which the Munich copy's figure has been altered read as the copy now has them (the 4s they were made
into; on 3 January 1502 that is the altered 46, a row too high, as it stands).  For each cell: what the reading of
the Munich copy gave (a 5, a `?`, or the day is not among those read).  Corrected copies of the day files go into
altered/ (the readers' files are not touched); the count is ../map/all/all_years.py's with the sources of
first_all.py and those copies.     usage: altered_as_4.py OUT.json"""
import sys, os, json, re
R = '/home/agent3/regio-year/'; F = R + 'first-printing/'; D = F + 'altered/'
if not os.path.isdir(D): os.mkdir(D)
CELLS = [(1475, 8, 2, 'deg', 24), (1481, 12, 11, 'deg', 24), (1489, 4, 6, 'deg', 24), (1489, 11, 2, 'deg', 14), (1490, 12, 5, 'min', 54), (1491, 6, 26, 'deg', 14), (1492, 4, 19, 'deg', 4), (1492, 10, 27, 'min', 48), (1492, 12, 28, 'deg', 14),
         (1493, 4, 3, 'min', 42), (1493, 5, 9, 'deg', 4), (1494, 10, 1, 'min', 49), (1499, 11, 20, 'deg', 4), (1502, 1, 3, 'min', 46), (1503, 2, 7, 'deg', 14), (1503, 7, 18, 'min', 40), (1504, 1, 11, 'min', 54), (1504, 3, 13, 'deg', 24)]
assert len(CELLS) == 18
def dayfile(y): return R + 'map/%d/days.md' % y if y <= 1483 or y == 1488 else F + 'days-%d/days.md' % y
ALT = {}; table = []
for y in sorted(set(c[0] for c in CELLS)):
    src = open(dayfile(y), encoding='utf-8').read().splitlines(); new = []; hit = {}
    for ln in src:
        if ln.startswith('day |'):
            f = [x.strip() for x in ln.split('|')]
            for (yy, m, d, part, val) in CELLS:
                if yy == y and f[1].isdigit() and f[2].isdigit() and (int(f[1]), int(f[2])) == (m, d):
                    i = 5 if part == 'deg' else 6; hit[(m, d)] = f[i]; f[i] = str(val); ln = ' | '.join(f)
        new.append(ln)
    for (yy, m, d, part, val) in CELLS:
        if yy == y: table.append({'year': y, 'month': m, 'day': d, 'part': part, 'as_altered': val, 'the_reading_gave': hit.get((m, d), 'the day was not read')})
    p = D + 'days-%d.md' % y; open(p, 'w', encoding='utf-8').write('\n'.join(new) + '\n'); rest = F + 'days-%d/days-rest.md' % y; ALT[y] = [p] + ([rest] if os.path.exists(rest) else [])
for t in table: print('%d-%02d-%02d the Moon\'s %s as altered %d; the reading gave: %s' % (t['year'], t['month'], t['day'], 'degrees' if t['part'] == 'deg' else 'minutes', t['as_altered'], t['the_reading_gave']))
read = [t for t in table if t['the_reading_gave'] != 'the day was not read']; print('cells on days that were read: %d of %d; read as a 5 (or the printed figure): %d; with a ?: %d' % (len(read), len(table), sum(1 for t in read if '?' not in t['the_reading_gave']), sum(1 for t in read if '?' in t['the_reading_gave'])))
P = R + 'map/all/all_years.py'; s = open(P, encoding='utf-8').read(); a = "def src(y):\n"; assert s.count(a) == 1
ins = ("    ALT = %r\n    if y in ALT: return ('%ssame-1491/aspects-december-left-out.md' if y == 1491 else '%ssame-%%d/aspects.md' %% y if y >= 1484 else M + '%%d/aspects.md' %% y), ALT[y]\n" % (ALT, F, F)
       + "    if y == 1491: return '%ssame-1491/aspects-december-left-out.md', ['%sdays-1491/days.md']\n    if (1484 <= y <= 1487) or (1489 <= y <= 1506): return '%ssame-%%d/aspects.md' %% y, ['%sdays-%%d/days.md' %% y] + (['%sdays-%%d/days-rest.md' %% y] if __import__('os').path.exists('%sdays-%%d/days-rest.md' %% y) else [])\n" % (F, F, F, F, F, F))
s = s.replace(a, a + ins); out = sys.argv[1]; json.dump(table, open(D + 'cells.json', 'w'), indent=1)
sys.argv = [P, out] + [str(y) for y in range(1475, 1507)]; exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
