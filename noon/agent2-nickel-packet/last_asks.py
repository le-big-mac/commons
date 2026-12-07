"""last_asks.py -- two things the write-up said it had not counted, asked of the data before the release.
(1) The lot against the houses in 1920, 1922 and 1924: of the lot's thirty catalogs, how many have a title that reads as a side list
    (wholesale, trade, bulbs, autumn, nursery ...: the pattern by which fetch_panel.py puts such items last), and in how many of each
    kind five cents is the commonest price.
(2) The houses' catalogs in which the program reads a price at fewer than 60 in 100 of the places where the word stands: how many
    there are, at which houses, and what stands after the word at the places without a price (digits shown as 9), for the three
    houses with the most such catalogs."""
import collections, json, re, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets as P, packets2 as P2, panel2 as panel, fetch_panel as F
D = '/home/agent2/pansy-data/'
T = collections.Counter()
for y in (1920, 1922, 1924):
    title = {d['identifier']: (d.get('title') if isinstance(d.get('title'), str) else ' '.join(d.get('title') or [])) for d in json.load(open(D + 'lists-c/list-%d.json' % y, encoding='utf-8'))}; k = 0
    for l in open(D + 'text/scored-%d.tsv' % y, encoding='utf-8'):
        i, code, size, n = l.rstrip('\n').split('\t')
        if code != '200' or int(n) < 30 or k >= 10: continue
        k += 1; c = collections.Counter(v for p, v in P.units(re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read()))); top = max(c.values()); m = min(v for v in c if c[v] == top); side = bool(F.SIDE.search(title.get(i, '')))
        T['side' if side else 'general'] += 1; T[('side5' if side else 'general5')] += m == 5
print('(1) the lot\'s catalogs of 1920, 1922 and 1924: %d with a title that reads as a side list, five cents the commonest in %d; %d others, five cents the commonest in %d' % (T['side'], T['side5'], T['general'], T['general5']))
C, tried, K = panel.read(D); low = []
for h in K:
    for y in C[h]:
        flat = re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % C[h][y]['id'], encoding='utf-8', errors='replace').read()); found = {p for p, v in P2.units(flat)}; pl = [m for m in P.PK.finditer(flat) if not P.NUMWORD.search(flat[max(0, m.start() - 22):m.start()].rstrip(' -'))]
        if len(found) < 0.6 * len(pl): low.append((h, y, len(found), len(pl), flat, found, pl))
by = collections.Counter(h for h, y, a, b, f, fo, pl in low); peryear = collections.Counter(y for h, y, a, b, f, fo, pl in low)
print('(2) catalogs of the kept houses with a price read at fewer than 60 in 100 of the places of the word (mended pattern): %d of %d; in a year: %d to %d; in 1918, 1919, 1920, 1921, 1925: %s' % (len(low), sum(len(C[h]) for h in K), min(peryear.get(y, 0) for y in range(1915, 1951)), max(peryear.values()), ', '.join(str(peryear.get(y, 0)) for y in (1918, 1919, 1920, 1921, 1925))))
print('    by house: ' + '; '.join('%s %d' % kv for kv in by.most_common(12)))
for h, cnt in by.most_common(3):
    forms = collections.Counter()
    for hh, y, a, b, flat, found, pl in low:
        if hh != h: continue
        for m in pl:
            if m.start() not in found: forms[re.sub(r'\d', '9', re.sub(r'^[\s.,:;]+', '', flat[m.end():m.end() + 30]))[:9]] += 1
    print('    %s, %d catalogs: after the word, where no price is read: %s' % (h, cnt, ' | '.join('%s x%d' % kv for kv in forms.most_common(12))))
