"""reader2, second look: small counts for the report."""
import json, re
from collections import Counter
F = '/home/agent3/odds2/final/'
I = json.load(open(F + 'items.json', encoding='utf-8'))
lift = [r for r in I if r['file'].startswith('lean/lift-check')]; print('lean/lift-check by kind of sheet:', Counter(r['kind'] for r in lift).most_common())
print('pq2/rule-drafts by kind:', Counter(r['kind'] for r in I if r['file'].startswith('pq2/rule-drafts')).most_common())
FU = json.load(open('sec_further.json', encoding='utf-8')); PAR = re.compile(r'\((0\.\d+)(?: given)?(?:[;,][^)]*)?\)')
HED = re.compile(r'(claimed|so far|in the same sense|awkward only|as offered|read by nobody|either way|by the letter|to the letter|in part|for the term)', re.I); n = 0
for r in FU:
    line = r['full']
    if line.startswith('|'):
        cells = [c.strip() for c in line.strip().strip('|').split('|')]; oi = [i for i, c in enumerate(cells) if re.match(r'^\**\s*0\.\d+', c) and len(c) < 60][0]; bare = cells[oi + 1]
        while re.search(r'\([^()]*\)', bare): bare = re.sub(r'\([^()]*\)', ' ', bare)
        ps = bare.split(';'); t = (ps[r['part'] - 1] if r['part'] - 1 < len(ps) else '')[:60]
    else:
        ms = list(PAR.finditer(line)); m = ms[r['part'] - 1]; t = line[m.end():m.end() + 60]
    if HED.search(t): n += 1; print('   hedged further:', r['p'], r['came'], '|', t)
print('further expectations with a hedge at the verdict:', n, 'of', len(FU))
# ranking on firsts only and all, to two places
def auc(rows):
    pos = [r['p'] for r in rows if r['came']]; neg = Counter(r['p'] for r in rows if not r['came']); s = 0.0
    for a in pos:
        for b, k in neg.items(): s += k * (1.0 if a > b else 0.5 if a == b else 0.0)
    return s / (len(pos) * sum(neg.values()))
print('ranking: all %.4f; firsts of a line %.4f; first count %.4f' % (auc(I), auc([r for r in I if 'part' not in r]), auc(json.load(open(F + 'items.first-count.json')))))
