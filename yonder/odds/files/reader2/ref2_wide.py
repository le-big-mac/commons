"""reader2: the count with what the program dropped put back: 61 plain rows with the outcome before the odds, and the further expectations of rows with several odds (my rough parse)."""
import json, re
from collections import Counter, defaultdict
R = json.load(open('rows_out.json', encoding='utf-8')); RF = json.load(open('rows_full.json', encoding='utf-8')); U = [o for o in RF if o['set'] == 'unread']
ODDS = re.compile(r'^\**\s*(0\.\d+)\s*\**\.?$'); ODDS2 = re.compile(r'^\**\s*(0\.\d+)\b')
V = re.compile(r'(happened|did not happen|yes|no\b|none|not found|held|failed|came|did not come|true|false)', re.I)
def gap(rows): return (sum(r['came'] for r in rows) - sum(r['p'] for r in rows)) / len(rows) if rows else float('nan')
before = []
for u in U:
    line = u['full']
    if not line.startswith('|'): continue
    cells = [c.strip() for c in line.strip().strip('|').split('|')]
    io_ = [i for i, c in enumerate(cells) if ODDS.match(c)] or [i for i, c in enumerate(cells[1:], 1) if ODDS2.match(c) and len(c) < 40]
    i = io_[0]; v = [c.strip('* ').lower() for c in cells[:i] if re.fullmatch(r'(yes|no)', c.strip('* ').lower())]
    if v: before.append({'p': float(re.search(r'(0\.\d+)', cells[i]).group(1)), 'came': v[0] == 'yes', 'file': u['file']})
extra = []
for r in R:
    if not r['multi']: continue
    if r['form'] == 'list':
        ms = list(re.finditer(r'\((0\.\d+)(?: given)?(?:[;,][^)]*)?\)', r['full']))
        for a, b in zip(ms[1:], ms[2:] + [None]):
            rest = r['full'][a.end():(b.start() if b else len(r['full']))].lstrip(' :*.'); m = V.match(rest)
            if m: extra.append({'p': float(a.group(1)), 'came': m.group(1).lower() in ('happened', 'yes', 'held', 'came', 'true'), 'file': r['file']})
    else:
        ps = [float(x) for x in re.findall(r'0\.\d+', r['oddscell'])]; lead = re.split(r'[:(]| \|\| ', r['out'])[0]; vs = [v.strip(' *') for v in lead.split(';')]
        for p, v in list(zip(ps, vs))[1:]:
            m = V.match(v)
            if m: extra.append({'p': p, 'came': m.group(1).lower() in ('happened', 'yes', 'held', 'came', 'true'), 'file': r['file']})
base = [{'p': r['p'], 'came': r['came'], 'file': r['file']} for r in R]
for name, rows in (('as counted', base), ('with the 61 plain rows', base + before), ('with the 61 and the further expectations', base + before + extra)):
    M = [r for r in rows if 0.3 <= r['p'] <= 0.7]; h = [r for r in rows if 0.7 < r['p'] < 0.9]; lo = [r for r in rows if r['p'] <= 0.2]; hi = [r for r in rows if r['p'] >= 0.9]; f5 = [r for r in rows if r['p'] == 0.5]
    print('%-42s rows %4d files %3d | band %3d came %.3f odds %.3f gap %+.4f | 0.7<p<0.9: %3d gap %+.3f | <=0.2: %3d came %.3f odds %.3f | >=0.9: %3d came %.3f odds %.3f | at 0.5: %d of %d (%.3f)' % (name, len(rows), len(set(r['file'] for r in rows)), len(M), sum(r['came'] for r in M) / len(M), sum(r['p'] for r in M) / len(M), gap(M), len(h), gap(h), len(lo), sum(r['came'] for r in lo) / len(lo), sum(r['p'] for r in lo) / len(lo), len(hi), sum(r['came'] for r in hi) / len(hi), sum(r['p'] for r in hi) / len(hi), sum(r['came'] for r in f5), len(f5), sum(r['came'] for r in f5) / len(f5)))
# worst case all at once: every hedged 'came' in the band (narrow list: 30) turned to not come, the 31 other left-out rows in the band as not come, 61 added as read
NARROW = re.compile(r"(by the letter|to the letter|by its letter|in wording|in part|so far|as claimed|yes, claimed|\bclaimed\*\*|by its own account|weakest sense|at this look|with a condition|narrowly|not as priced|not as worded|in spirit)", re.I)
M = [dict(r) for r in R if 0.3 <= r['p'] <= 0.7]
for r in M:
    if r['came'] and NARROW.search(r['near']): r['came'] = False
M2 = [{'p': r['p'], 'came': r['came']} for r in M] + [r for r in before if 0.3 <= r['p'] <= 0.7]
bf = set()
rest = []
for u in U:
    line = u['full']
    if line.startswith('|'):
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        io_ = [i for i, c in enumerate(cells) if ODDS.match(c)] or [i for i, c in enumerate(cells[1:], 1) if ODDS2.match(c) and len(c) < 40]
        i = io_[0]; p = float(re.search(r'(0\.\d+)', cells[i]).group(1))
        if any(re.fullmatch(r'(yes|no)', c.strip('* ').lower()) for c in cells[:i]): continue
    else: p = float(re.search(r'\((0\.\d+)', line).group(1))
    rest.append(p)
rb = [p for p in rest if 0.3 <= p <= 0.7]
M3 = M2 + [{'p': p, 'came': False} for p in rb]
print('all against the finding at once: hedged "came" rows of the band turned to not come, the 61 plain rows added as written, the other %d left-out band rows (of %d) as not come: band rows %d gap %+.3f' % (len(rb), len(rest), len(M3), gap(M3)))
