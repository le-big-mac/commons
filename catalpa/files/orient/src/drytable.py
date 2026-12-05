# Writes the table of the dry runs into the sheet, from the tallies at the ends of out/dry-KIND.out.   usage: python3 -I drytable.py
import re, os
D = os.path.expanduser('~/orient/'); kinds = ['east', 'regions', 'calendar', 'both', 'easter', 'saints', 'skew']; T = {}; N = {}; order = []
for k in kinds:
    t = open(D + f'out/dry-{k}.out', encoding='utf-8').read(); t = t[t.index('how often each line HELD'):]; N[k] = int(re.search(r'of (\d+) made-up worlds', t).group(1))
    for ln, v in re.findall(r'^([A-D]\d+)\s+(\d+)\s*$', t, re.M):
        T[k, ln] = int(v)
        if ln not in order: order.append(ln)
order.sort(key=lambda x: (x[0], int(x[1:])))
WHAT = {'east': 'every church aimed 3 degrees north of east', 'regions': 'aimed 4 degrees north, each country off by 2.5 degrees at random and tilted from west to east by 4', 'calendar': 'sunrise on 21 March 1200 (Julian)',
        'both': 'sunrise on 21 March 1200, and the countries off and tilted as in "regions"', 'easter': 'sunrise on an Easter Sunday of 1000 to 1499, 5 degrees of scatter', 'saints': 'as "east", and one church in ten that has a feast set on its saint\'s sunrise',
        'skew': 'the checker\'s: every church aims 3 degrees north of east, and south of 48 north the scatter has a long tail to the north with the same mean'}
out = ['How often each line HELD in made-up worlds of six kinds (`src/dry.py`; outputs `out/dry-*.out`; 199 dealings and 100 drawings a world, to save time):', '']
out += [f'- **{k}** ({N[k]} worlds): {WHAT[k]}.' for k in kinds]; out += ['', '| line | ' + ' | '.join(kinds) + ' |', '|---|' + '---|' * len(kinds)]
out += [f'| {ln} | ' + ' | '.join(f'{T[k, ln]} of {N[k]}' for k in kinds) + ' |' for ln in order]
p = D + 'expectations-orient.md'; s = open(p, encoding='utf-8').read(); assert s.count('<!--DRYTABLE-->') == 1; open(p, 'w', encoding='utf-8').write(s.replace('<!--DRYTABLE-->', '\n'.join(out))); print('\n'.join(out))
