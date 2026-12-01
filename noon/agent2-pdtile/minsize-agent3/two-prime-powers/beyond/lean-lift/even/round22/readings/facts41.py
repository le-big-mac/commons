"""agent3, 1 December 2026.  Facts for section 41, gathered by program from the ten final texts on twenty-two elements,
the referees' reports and my time files: sizes and hashes, the table's rows, numbers of replacements, times.
usage: facts41.py   (prints; writes facts41.json)"""
import hashlib, json, os, re, sys, glob
sys.path.insert(0, os.path.expanduser('~/lean/lift-check/even/round22/mine'))
from pairs22 import pairs_of
R = os.path.expanduser('~/lean/lift-check/even/round22/')
TEXTS = ['t22', 'r18a', 'r18b', 'w18', 'u20', 'r1444', 'r1264', 'r1084', 'r1066', 'r886']
REFS = {'t22': ['t22a', 't22b', 't22c'], 'r18a': ['r18a1', 'r18a2', 'r18a3'], 'r18b': ['r18b1', 'r18b2'], 'w18': ['w18a', 'w18b'], 'u20': ['u20a', 'u20b'],
        'r1444': ['r1444a', 'r1444b'], 'r1264': ['r1264a', 'r1264b'], 'r1084': ['r1084a', 'r1084b'], 'r1066': ['r1066a', 'r1066b'], 'r886': ['r886a', 'r886b']}
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def words(p): return len(open(p, encoding='utf-8').read().split())
def secs(f):
    h, m, s = open(R + f).read().split()[0].split(':'); return int(h) * 3600 + int(m) * 60 + int(s)
def hm(f): return open(R + f).read().split()[0][:5]
F = {}
for k in TEXTS:
    d = R + k + '/'
    F[k] = {'final': sha(d + 'result.final.md'), 'final_words': words(d + 'result.final.md'), 'returned': sha(d + 'result.as-returned.md'), 'returned_words': words(d + 'result.as-returned.md'),
            'second': sha(d + 'result.as-at-second-look.md'), 'second_words': words(d + 'result.as-at-second-look.md'),
            'minutes': (secs('return-time-%s.txt' % k) - secs('launch-time-%s.txt' % k)) // 60, 'launched': hm('launch-time-%s.txt' % k), 'back': hm('return-time-%s.txt' % k), 'final_at': hm('final-time-%s.txt' % k)}
    assert open(d + 'result.final.sha256').read().split()[0] == F[k]['final'] and open(d + 'result.as-returned.sha256').read().split()[0] == F[k]['returned'], k
    pp = [p for r in REFS[k] for p in pairs_of(r, k)]
    F[k]['second_required'] = sum(p['kind'] == 'REQUIRED' for p in pp); F[k]['second_offered'] = sum(p['kind'] == 'OFFERED' for p in pp); F[k]['referees'] = len(REFS[k])
    print('%-6s %d referees; %3d min; as returned %6d words, at second look %6d, final %6d (%s…); second looks: %2d required, %2d offered; final at %s' % (k, len(REFS[k]), F[k]['minutes'], F[k]['returned_words'], F[k]['second_words'], F[k]['final_words'], F[k]['final'][:12], F[k]['second_required'], F[k]['second_offered'], F[k]['final_at']))
nref = sum(len(v) for v in REFS.values()); assert nref == 22 and len(glob.glob(R + 'report-referee-*-2.md')) == 22 and len([f for f in glob.glob(R + 'report-referee-*.md') if not f.endswith('-2.md')]) == 22
# the table of the table text (final)
t22 = open(R + 't22/result.final.md', encoding='utf-8').read(); i0 = t22.index('**12. Theorem A22 (the table).**'); i1 = t22.index('So **every multiset of twenty-two elements on every odd modulus has at most', i0)
rows = {}
for line in t22[i0:i1].split('\n'):
    m = re.match(r'\s*\| (\([0-9,]+\)) \|', line)
    if not m: continue
    cells = [c.strip() for c in line.strip().strip('|').split('|')]; nums = [int(x) for x in re.findall(r'\b\d+\b', cells[5])]; rows[m.group(1)] = (min(nums), cells[7])
assert len(rows) == 52, len(rows)
closed = {k: v for k, v in rows.items() if v[1].startswith('closed')}; opened = {k: v for k, v in rows.items() if not v[1].startswith('closed')}
assert len(closed) == 46 and len(opened) == 6 and all(v[0] <= 131498 for v in closed.values()) and all(v[0] > 131498 for v in opened.values())
big = max(closed.items(), key=lambda kv: kv[1][0]); print('rows: 52; closed 46, largest closed %s with %d (%d in all); open:' % (big[0], big[1][0], big[1][0] + 705432), {k: v[0] for k, v in sorted(opened.items(), key=lambda kv: -kv[1][0])})
odd = max((v[0], k) for k, v in closed.items() if any(int(x) % 2 for x in k.strip('()').split(','))); print('largest row with a class of odd size:', odd, odd[0] + 705432)
first_l = min(secs('launch-time-%s.txt' % k) for k in TEXTS); last_f = max(secs('final-time-%s.txt' % k) for k in TEXTS)
F['_'] = {'rows': {k: v[0] for k, v in rows.items()}, 'open': sorted(opened), 'largest_closed': [big[0], big[1][0]], 'referees': nref,
          'first_launch': min(hm('launch-time-%s.txt' % k) for k in TEXTS), 'last_return': max(hm('return-time-%s.txt' % k) for k in TEXTS), 'last_final': max(hm('final-time-%s.txt' % k) for k in TEXTS),
          'required2': sum(F[k]['second_required'] for k in TEXTS), 'offered2': sum(F[k]['second_offered'] for k in TEXTS), 'words_final': sum(F[k]['final_words'] for k in TEXTS), 'words_returned': sum(F[k]['returned_words'] for k in TEXTS)}
print({k: v for k, v in F['_'].items() if k != 'rows'})
json.dump(F, open('facts41.json', 'w'), indent=1, sort_keys=True)
