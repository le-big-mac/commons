#!/usr/bin/env python3
"""looks.py: AFTER-LOOK 1 (made after the run was read): counts for the reading. Nothing sealed is changed. usage: looks.py > out/looks.out"""
import os, sys, collections
sys.dont_write_bytecode = True
H = os.path.expanduser; HH = H('~/argcol/')
src = open(HH + 'src/arg.py').read(); ns = {'__name__': 'arg'}; exec(compile(src, 'arg.py', 'exec'), ns)
RW = ns['rows'](); rep = {}
for page in sorted(set(r['page'] for r in RW)): rep[page] = open(HH + 'desks/a%d/reply.txt' % page, encoding='utf-8', errors='replace').read()
ns['classify'](RW, rep)
print('AFTER-LOOK 1 (made after the run was read): counts for the reading')
for T in ('G', 'B'):
    mor = [r for r in RW if r['T'] == T and 2.5 <= r['hour'] < 12.0]
    print('%s: morning rows (2.5 h to noon) %d: a degree behind %d, exact %d, other %d' % (ns['NAME'][T], len(mor), sum(r['kind'] == 'a degree behind' for r in mor), sum(r['kind'] == 'exact' for r in mor), sum(r['kind'] not in ('exact', 'a degree behind') for r in mor)))
    ex = [r for r in mor if r['kind'] == 'exact']
    print('   its exact morning rows: ' + '; '.join('%d-%02d-%02d %.1f h %s (aberration asks %s)' % (r['y'], r['m'], r['d'], r['hour'], r['g'], r['ab'][0]) for r in ex))
    oth = [r for r in RW if r['T'] == T and not (2.5 <= r['hour'] < 12.0)]
    print('   its other rows %d: a degree behind %d, exact %d, a minute off %d, other or unread %d' % (len(oth), sum(r['kind'] == 'a degree behind' for r in oth), sum(r['kind'] == 'exact' for r in oth), sum((r['kind'] or '').startswith('a minute') for r in oth), sum(r['kind'] in ('other', None) for r in oth)))
b = sorted([r for r in RW if r['T'] == 'B' and 2.5 <= r['hour'] < 12.0 and r['kind'] in ('exact', 'a degree behind')], key=lambda r: (r['y'], r['m'], r['d']))
print('beta Draconis, morning rows in order of date (D a degree behind, e exact; n marks a row that continues a night):')
print('   ' + ' '.join('%d-%02d-%02d:%s%s' % (r['y'], r['m'], r['d'], 'D' if r['kind'] == 'a degree behind' else 'e', 'n' if r['g'] == 'continues a night' else '') for r in b))
last = [r for r in b if r['kind'] == 'a degree behind'][-1]; first = [r for r in b if r['kind'] == 'exact' and r['g'] == 'begins a date' and (r['y'], r['m'], r['d']) > (last['y'], last['m'], last['d'])][0]
print('   the last row a degree behind: %d-%02d-%02d; the first exact row that begins a date after it: %d-%02d-%02d' % (last['y'], last['m'], last['d'], first['y'], first['m'], first['d']))
g = sorted([r for r in RW if r['T'] == 'G' and 2.5 <= r['hour'] < 12.0 and r['kind'] == 'a degree behind'], key=lambda r: (r['y'], r['m'], r['d']))
print('gamma Draconis: rows a degree behind by year: ' + ', '.join('%d: %d' % kv for kv in sorted(collections.Counter(r['y'] for r in g).items())))
nine = [r for r in RW if r['T'] not in 'GB']
print('the nine other stars: rows %d; a degree behind %d (%s); exact %d; a minute off %d; other %d' % (len(nine), sum(r['kind'] == 'a degree behind' for r in nine), '; '.join('%s %d-%02d-%02d %.1f h %s' % (r['T'], r['y'], r['m'], r['d'], r['hour'], r['g']) for r in nine if r['kind'] == 'a degree behind'), sum(r['kind'] == 'exact' for r in nine), sum((r['kind'] or '').startswith('a minute') for r in nine), sum(r['kind'] in ('other', None) for r in nine)))
aft = [r for r in RW if r['g'] in ('afternoon and evening', 'after midnight, before 2.5 h')]
print('all eleven stars, rows of the afternoon, evening and small hours: %d; a degree behind %d: so a stray degree comes in about 1 row in %d' % (len(aft), sum(r['kind'] == 'a degree behind' for r in aft), len(aft) // max(1, sum(r['kind'] == 'a degree behind' for r in aft))))
# the register's sorting against the print, gamma Draconis and beta Draconis up to the turn
for T, lim in (('G', (9999, 1, 1)), ('B', (last['y'], last['m'], last['d']))):
    s = [r for r in RW if r['T'] == T and (r['y'], r['m'], r['d']) <= lim and r['kind'] in ('exact', 'a degree behind')]
    a = [r for r in s if r['g'] == 'begins a date']; n = [r for r in s if r['g'] == 'continues a night']
    print('%s%s: rows the register sorts as beginning a date: a degree behind %d of %d; as continuing a night: exact %d of %d' % (ns['NAME'][T], '' if T == 'G' else ' to %d-%02d-%02d' % lim, sum(r['kind'] == 'a degree behind' for r in a), len(a), sum(r['kind'] == 'exact' for r in n), len(n)))
