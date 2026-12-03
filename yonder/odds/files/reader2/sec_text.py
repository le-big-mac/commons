"""reader2, second look: the `text` field of further rows, and what it does to the word list."""
import json, re
from collections import Counter
F = '/home/agent3/odds2/final/'
I = json.load(open(F + 'items.json', encoding='utf-8'))
FAULT = re.compile(r'\b(fault|faults|wrong|false|missing|stale|required change|required changes|required finding|required findings|gap|gaps|slip|slips|error|errors|not told|over-claim|overclaim|short by|misread|mislead|misleads|correct(s|ed|ion)|fails|fail|broken|does not hold|not word for word)\b', re.I)
GOOD = re.compile(r'\b(stands|stand|holds|hold|closes|close|proved|proves|compiles|no gap|found right|right|agree|agrees|passes|pass|unchanged|none)\b', re.I)
def cls(r):
    t = r.get('text') or ''
    if len(re.sub(r'[^a-zA-Z]', '', t)) < 25: return 'none'
    f = bool(FAULT.search(t)); gd = bool(GOOD.search(t)); return 'fault' if f and not gd else 'hold' if gd and not f else 'both' if f and gd else 'neither'
def gap(rows): return (sum(r['came'] for r in rows) - sum(r['p'] for r in rows)) / len(rows)
M = [r for r in I if 0.3 <= r['p'] <= 0.7]; fur = [r for r in M if 'part' in r]
print('further rows in the middle: %d; by class of the word list: %s' % (len(fur), Counter(cls(r) for r in fur).most_common()))
allfur = [r for r in I if 'part' in r]
st = Counter('starts with a verdict' if re.match(r'^[\s:*.]*(yes|no\b|happened|did not|none)', (r.get('text') or '').lower()) else 'other' for r in allfur)
print('all further rows: text begins with the outcome of the expectation before it: %s; text is 200 characters long (cut): %d' % (dict(st), sum(1 for r in allfur if len(r.get('text') or '') == 200)))
for c in ('fault', 'hold'):
    print('--- further rows in the middle, class', c)
    for r in fur:
        if cls(r) == c: print('   [%.2f %s] %s' % (r['p'], 'Y' if r['came'] else 'n', (r['text'] or '')[:200].replace('\n', ' ')))
firsts = [r for r in M if 'part' not in r]
for c, name in (('fault', 'a word of fault only'), ('hold', 'a word of holding only')):
    a = [r for r in M if cls(r) == c]; b = [r for r in firsts if cls(r) == c]
    print('%s: all %d rows gap %+.3f; firsts of a line only %d rows gap %+.3f' % (name, len(a), gap(a), len(b), gap(b)))
a = [r for r in M if cls(r) == 'fault' and r['file'].startswith('pq2/rule-drafts')]; b = [r for r in a if 'part' not in r]
print('fault only in pq2/rule-drafts: all %d came %.3f odds %.3f; firsts only %d came %.3f odds %.3f' % (len(a), sum(r['came'] for r in a) / len(a), sum(r['p'] for r in a) / len(a), len(b), sum(r['came'] for r in b) / len(b), sum(r['p'] for r in b) / len(b)))
