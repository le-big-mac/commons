"""reader2, second look: the program's 152 further expectations against my rough parse of the first look (136)."""
import json, re
from collections import Counter
F = '/home/agent3/odds2/final/'
I2 = json.load(open(F + 'items.json', encoding='utf-8')); fur = [r for r in I2 if 'part' in r]
R = json.load(open('rows_out.json', encoding='utf-8'))
V = re.compile(r'(happened|did not happen|yes|no\b|none|not found|held|failed|came|did not come|true|false)', re.I)
mine = []
for r in R:
    if not r['multi']: continue
    if r['form'] == 'list':
        ms = list(re.finditer(r'\((0\.\d+)(?: given)?(?:[;,][^)]*)?\)', r['full']))
        for a, b in zip(ms[1:], ms[2:] + [None]):
            rest = r['full'][a.end():(b.start() if b else len(r['full']))].lstrip(' :*.'); m = V.match(rest)
            if m: mine.append((r['file'], r['line'], float(a.group(1)), m.group(1).lower() in ('happened', 'yes', 'held', 'came', 'true')))
    else:
        ps = [float(x) for x in re.findall(r'0\.\d+', r['oddscell'])]; lead = re.split(r'[:(]| \|\| ', r['out'])[0]; vs = [v.strip(' *') for v in lead.split(';')]
        for p, v in list(zip(ps, vs))[1:]:
            m = V.match(v)
            if m: mine.append((r['file'], r['line'], p, m.group(1).lower() in ('happened', 'yes', 'held', 'came', 'true')))
a = Counter(mine); b = Counter((r['file'], r['line'], r['p'], r['came']) for r in fur)
print('mine %d; the program\'s %d; in both %d; only mine %d; only the program\'s %d' % (sum(a.values()), sum(b.values()), sum((a & b).values()), sum((a - b).values()), sum((b - a).values())))
for k in (a - b): print('  ONLY MINE', k)
for k in sorted((b - a)): print('  only the program', k[0].split('/')[-1], k[1], k[2], k[3])
NS = json.load(open(F + 'not-split.json', encoding='utf-8'))
print('--- not-split.json')
for x in NS['multi_first_only']: print('  table:', x['file'].split('/')[-1], x['line'], '|', x['row'][:290])
for x in NS['further_not_read']: print('  list :', x['file'].split('/')[-1], x['line'], x['bracket'][:60], '|', x['after'])
