"""agent3, 30 November 2026.  Facts for section 36, gathered by program from the seven final texts on twenty elements
and the referees' reports: the table's rows, sizes and hashes, numbers of referees' numbered changes and required replacements.
usage: facts36.py   (prints; writes facts36.json)"""
import hashlib, json, os, re, sys
sys.path.insert(0, os.path.expanduser('~/lean/lift-check/even/round20/mine'))
from pairs2 import read_pairs
E = os.path.expanduser('~/lean/lift-check/even/'); R = E + 'round20/'
TEXTS = ['t20', 'r16a', 'r16b', 'r866', 'r884', 'r1244', 'r1064']
REFS = {'t20': ['t20a', 't20b', 't20c'], 'r16a': ['r16a1', 'r16a2', 'r16a3'], 'r16b': ['r16b'], 'r866': ['r866a', 'r866b'], 'r884': ['r884'], 'r1244': ['r1244a', 'r1244b'], 'r1064': ['r1064a', 'r1064b']}
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def words(p): return len(open(p, encoding='utf-8').read().split())
F = {}
for k in TEXTS:
    d = R + k + '/'
    F[k] = {'final': sha(d + 'result.final.md'), 'final_words': words(d + 'result.final.md'), 'returned': sha(d + 'result.as-returned.md'), 'returned_words': words(d + 'result.as-returned.md'),
            'second': sha(d + 'result.as-at-second-look.md'), 'second_words': words(d + 'result.as-at-second-look.md')}
    assert open(d + 'result.final.sha256').read().split()[0] == F[k]['final'], k
    print('%-6s final %s %6d words; as returned %s %6d; as at second look %s %6d' % (k, F[k]['final'][:16], F[k]['final_words'], F[k]['returned'][:16], F[k]['returned_words'], F[k]['second'][:16], F[k]['second_words']))
# the table of the table text (final): the least number of the last numeric column of each row
t20 = open(R + 't20/result.final.md', encoding='utf-8').read(); i0 = t20.index('**Theorem A20 (the table).**'); i1 = t20.index('So **every multiset of twenty elements on every odd modulus has at most', i0)
rows = {}
for line in t20[i0:i1].split('\n'):
    m = re.match(r'\| (\([0-9,]+\)) \|', line)
    if not m: continue
    cells = [c.strip() for c in line.strip().strip('|').split('|')]; nums = [int(x) for x in re.findall(r'\b\d{6}\b', cells[6])]; rows[m.group(1)] = (min(nums), cells[7])
assert len(rows) == 44, len(rows)
openrows = sorted(k for k, v in rows.items() if 'open' in v[1] and '§ closed' not in v[1]); print('rows marked open:', openrows)
five = ('(16,2,2)', '(8,6,6)', '(10,6,4)', '(12,4,4)', '(8,8,4)')
others = sorted(((v[0], k) for k, v in rows.items() if k not in five), reverse=True); print('the 39 others, largest first:', others[:4], len(others))
closed = sorted(((v[0], k) for k, v in rows.items() if v[0] <= 219190), reverse=True); print('rows at most 219190 in the table:', len(closed), closed[:3])
F['table'] = {'others_largest': others[:3], 'n_others': len(others), 'closed': len(closed), 'rows': {k: v[0] for k, v in rows.items()}}
# referees: numbered changes of the first reports, required replacements of the later looks
def nchanges(k):
    t = open(R + 'report-referee-%s.md' % k, encoding='utf-8').read(); i = t.find('## Report (the referee)'); t = t[i:]
    m = re.search(r'(?m)^## (?:\d+\. )?(?:\(\d+\) )?[^\n]*[Rr]equired changes[^\n]*\n(.*?)(?=^## )', t, re.S)
    if not m: return None
    return len(re.findall(r'(?m)^(?:\*\*\d+\. |\d+\. \*\*|\*\*\d+\.\*\* |\d+\. )', m.group(1)))
for k, rr in REFS.items():
    for r in rr:
        c = nchanges(r); looks = [x for x in ('-2', '-3') if os.path.exists(R + 'report-referee-%s%s.md' % (r, x))]
        req = {x: sum(1 for p in read_pairs(R + 'report-referee-%s%s.md' % (r, x)) if p[1] == 'REQUIRED') for x in looks}
        F.setdefault('refs', {})[r] = {'changes': c, 'required': req}; print('%-7s numbered changes at the first look: %s; required replacements at later looks: %s' % (r, c, req))
x = 'r884-by-r1244b'; print(x, 'required:', sum(1 for p in read_pairs(R + 'report-referee-%s.md' % x) if p[1] == 'REQUIRED'), 'offered:', sum(1 for p in read_pairs(R + 'report-referee-%s.md' % x) if p[1] == 'OFFERED'))
json.dump(F, open('facts36.json', 'w'), indent=1)
from fractions import Fraction as Fr
print(Fr(219190, 1048576), 1 - 2 * Fr(219190, 1048576), Fr(438380, 1048576), 219190 - 184756)
