# formats.py: how the token after the time group is written in the reports of ~/seven/data/raw (a count of forms; no wind is set beside any weather here).
# Run: ~/ipd/.venv/bin/python -I -B formats.py > ../out/formats.out
import os, sys, csv, glob, re, collections
TIMEG = re.compile(r'^\d{6}Z$'); WINDG = re.compile(r'^(\d{3}|VRB)(\d{2,3})(?:G\d{2,3})?KT$')
cls = collections.Counter(); other = collections.Counter(); notime = 0; before = collections.Counter(); spd3 = 0; over360 = collections.Counter(); notten = 0; nrows = 0
for f in sorted(glob.glob(os.path.expanduser('~/seven/data/raw/') + '*.csv')):
    with open(f, newline='', encoding='utf-8', errors='replace') as fh:
        r = csv.reader(fh); next(r)
        for row in r:
            if len(row) < 4: continue
            nrows += 1; metar = row[3]
            if metar in ('', 'M'): cls['text missing'] += 1; continue
            if 'IEM_DS3505' in metar: cls['rebuilt (IEM_DS3505)'] += 1; continue
            tok = metar.split()
            if '//' in tok: cls['a token of two slashes'] += 1; continue
            i = next((k for k, x in enumerate(tok) if TIMEG.match(x)), None)
            if i is None: cls['no time group'] += 1; continue
            before[' '.join(re.sub(r'[A-Z]{4}', 'XXXX', x) if re.fullmatch(r'EG[A-Z]{2}', x) else x for x in tok[:i])] += 1
            j = i + 1; skipped = []
            while j < len(tok) and tok[j] in ('AUTO', 'COR'): skipped.append(tok[j]); j += 1
            nxt = tok[j] if j < len(tok) else '(end)'
            m = WINDG.match(nxt)
            if m:
                if m.group(1) == 'VRB': cls['VRB wind'] += 1
                else:
                    d = int(m.group(1)); cls['calm or direction 000' if d == 0 else ('direction above 360' if d > 360 else 'wind with a direction')] += 1
                    if d > 360: over360[nxt] += 1
                    if d % 10: notten += 1
                if len(m.group(2)) == 3: spd3 += 1
            elif nxt.rstrip('=') == 'NIL': cls['NIL'] += 1
            elif re.fullmatch(r'\d{6}', nxt): cls['six digits (a forecast row)'] += 1
            else:
                cls['other'] += 1; other[re.sub(r'\d', '9', nxt)] += 1
print(f'rows {nrows}')
for k, v in cls.most_common(): print(f'  {v:9d}  {k}')
print(f'  directions not a whole ten: {notten}; speeds of three digits: {spd3}; above 360: {dict(over360)}')
print('what stands before the time group (station letters written XXXX):')
for k, v in before.most_common(12): print(f'  {v:9d}  {k!r}')
print('the "other" tokens after the time group, digits written 9 (the commonest 40):')
for k, v in other.most_common(40): print(f'  {v:7d}  {k}')
