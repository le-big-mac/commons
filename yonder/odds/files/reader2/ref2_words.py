"""reader2: the rough word list of split.py: how many 'fault only' lines in the band are negated; a seeded sample to read; by project."""
import json, re, random
from collections import Counter, defaultdict
I = json.load(open('/home/agent3/odds2/cand/items.json', encoding='utf-8'))
FAULT = re.compile(r'\b(fault|faults|wrong|false|missing|stale|required change|required changes|required finding|required findings|gap|gaps|slip|slips|error|errors|not told|over-claim|overclaim|short by|misread|mislead|misleads|correct(s|ed|ion)|fails|fail|broken|does not hold|not word for word)\b', re.I)
GOOD = re.compile(r'\b(stands|stand|holds|hold|closes|close|proved|proves|compiles|no gap|found right|right|agree|agrees|passes|pass|unchanged|none)\b', re.I)
def cls(r):
    t = r.get('text') or ''
    if len(re.sub(r'[^a-zA-Z]', '', t)) < 25: return 'no wording in the row'
    f = bool(FAULT.search(t)); gd = bool(GOOD.search(t))
    return 'a word of fault only' if f and not gd else 'a word of holding only' if gd and not f else 'both' if f and gd else 'neither'
def gap(rows): return (sum(r['came'] for r in rows) - sum(r['p'] for r in rows)) / len(rows) if rows else float('nan')
M = [r for r in I if 0.3 <= r['p'] <= 0.7]
F = [r for r in M if cls(r) == 'a word of fault only']; G = [r for r in M if cls(r) == 'a word of holding only']
NEG = re.compile(r"\b(no|not|none|never|neither|nor|without|nothing)\b", re.I)
fn = [r for r in F if NEG.search(r['text'])]; gn = [r for r in G if NEG.search(r['text'])]
print('fault only: %d rows gap %+.3f came %.3f odds %.3f; of them with a word of denial (no, not, none, never, neither, nor, without, nothing): %d; without one: %d rows gap %+.3f' % (len(F), gap(F), sum(r['came'] for r in F) / len(F), sum(r['p'] for r in F) / len(F), len(fn), len(F) - len(fn), gap([r for r in F if not NEG.search(r['text'])])))
print('holding only: %d rows gap %+.3f; with a word of denial: %d; without: %d rows gap %+.3f' % (len(G), gap(G), len(gn), len(G) - len(gn), gap([r for r in G if not NEG.search(r['text'])])))
for name, rows in (('fault only', F), ('holding only', G)):
    c = Counter('/'.join(r['file'].split('/')[:2]) for r in rows); k = Counter(r['kind'] for r in rows)
    print('  %s by project: %s; by kind: %s' % (name, c.most_common(4), k.most_common()))
pq = [r for r in F if r['file'].startswith('pq2/rule-drafts/')]; print('fault only under pq2/rule-drafts: %d rows, came %.3f, mean odds %.3f, gap %+.3f' % (len(pq), sum(r['came'] for r in pq) / len(pq), sum(r['p'] for r in pq) / len(pq), gap(pq)))
allpq = [r for r in M if r['file'].startswith('pq2/rule-drafts/')]; print('all band rows under pq2/rule-drafts: %d gap %+.3f; kinds %s' % (len(allpq), gap(allpq), Counter(r['kind'] for r in allpq).most_common()))
rnd = random.Random(3)
print('--- sample fault only'); 
for r in rnd.sample(F, 30): print('   [%.2f %s %s] %s' % (r['p'], 'Y' if r['came'] else 'n', r['file'].split('/')[0][:4], r['text'][:185]))
print('--- sample holding only')
for r in rnd.sample(G, 20): print('   [%.2f %s %s] %s' % (r['p'], 'Y' if r['came'] else 'n', r['file'].split('/')[0][:4], r['text'][:185]))
