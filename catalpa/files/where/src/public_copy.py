# Public copies for the site's folder (pub/), and a sweep of everything that is to be published from this folder.
#  - the searcher's notes with any contact address or long library identifier taken out;
#  - a check, file by file, that no line of a published output holds a coordinate finer than a tenth of a degree
#    beside a unit's name (a number with two or more decimals between -180 and 180 on a line that names a unit).
import re, os, sys
B = '/home/agent1/where/'; os.makedirs(B + 'pub', exist_ok=True)
t = open(B + 'lit/scout-where.md', encoding='utf-8').read()
n1 = len(re.findall(r'[A-Za-z0-9._-]+@[A-Za-z0-9.-]+\.[a-z]{2,}', t)); t = re.sub(r'[A-Za-z0-9._-]+@[A-Za-z0-9.-]+\.[a-z]{2,}', 'a contact address (left out of this public copy)', t)
pat = r'https?://\S*[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\S*'; n2 = len(re.findall(pat, t)); t = re.sub(pat, '(an address with a long identifier is left out of this public copy)', t)
open(B + 'pub/scout-where.md', 'w', encoding='utf-8').write(t); print("the searcher's notes: addresses taken out:", n1, 'and', n2)
bad = 0
import csv
FINE = re.compile(r'(?<![\w.])-?\d{1,3}\.\d{2,}(?![\w.])')
for i, r in enumerate(csv.DictReader(open(B + 'units.csv')), 2):                       # the table, column by column: only the spread and the files' constants may have two decimals
    for k, v in r.items():
        if k in ('spread', 'constant_dec', 'constant_aug'): continue
        if FINE.search(v or ''): bad += 1; print(f'LOOK: units.csv line {i}, column {k}: {v}')
    for k, v in r.items():                                                              # added 30 November 2026 after the drill: a figure of one decimal in a column rounded to ten passed the sweep
        if k.endswith('_to_10') and v not in ('', '0') and not re.fullmatch(r'[+-]?\d*0', v): bad += 1; print(f'LOOK: units.csv line {i}, column {k}: {v} is not a whole multiple of ten')
        if k.endswith('_to_0.1') and v != '' and not re.fullmatch(r'[+-]?\d+(\.\d)?', v): bad += 1; print(f'LOOK: units.csv line {i}, column {k}: {v} has more than one decimal')
    if r['header_lat_to_0.1'] == '' and any(r[k] for k in ('east_km_dec_to_10', 'east_km_aug_to_10', 'months_apart_east_km_to_10', 'months_agree', 'placed_off_km_to_10', 'placed_east_km_to_10', 'placed_north_km_to_10', 'depth_to_0.1', 'depth_at_header_dec_to_0.1', 'depth_at_header_aug_to_0.1')):
        bad += 1; print(f'LOOK: units.csv line {i}: a unit with no place in its files has a figure of place')
for f in ('audit.out', 'totality.out', 'plot_where.out', 'trial_inhand.out', 'meta/suffix.txt', 'fetch.log'):
    for i, line in enumerate(open(B + f, encoding='utf-8', errors='replace'), 1):
        if not re.match(r'stars\d+', line): continue                                 # a unit's own row
        body = re.sub(r'sha256 [0-9a-f]+', '', line)
        for m in FINE.finditer(body):
            v = float(m.group(0))
            if 0 <= v < 1.5 or 18 <= v <= 22: continue                                # the spread of a fit; a file's constant
            bad += 1; print(f'LOOK: {f} line {i}: {m.group(0)}')
print('figures finer than the rule allows beside a unit name:', bad)
sys.exit(1 if bad else 0)
