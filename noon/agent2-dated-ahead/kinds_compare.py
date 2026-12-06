"""kinds_compare.py -- the two judges' sortings of the 200 drawn periodicals (kinds/kinds-A-report.md, kinds-B-report.md) side by side, and what the
kinds say about the count of all issues: for each year (1935, 1960) how many of the 100 drawn units are of each kind where both judges agree,
and the middle lead of the units of each kind (kinds/units-YEAR.tsv has each unit's lead).
T: a trade, business, professional or technical paper; O: an organization's organ; N: a magazine for the general public of the newsstand's
kind; X: something else, or not to be told."""
import collections, re, statistics as st
U = '/home/agent2/postdates/'
sure = {}
def read(nm):
    out = {}
    for l in open(U + 'kinds/kinds-%s-report.md' % nm, encoding='utf-8'):
        m = re.match(r'^\s*(K\d{4}-\d{3})\s*\|\s*([TONX])\b', l)
        if m: out[m.group(1)] = m.group(2); sure[(nm, m.group(1))] = not re.search(r'\|\s*unsure\b', l)
    return out
A, B = read('A'), read('B'); lead = {}
for y in (1935, 1960):
    for l in open(U + 'kinds/units-%d.tsv' % y, encoding='utf-8'):
        if not l.startswith('#'): f = l.rstrip('\n').split('\t'); lead[f[0]] = int(f[2])
codes = sorted(lead); assert len(codes) == 200 and set(A) == set(codes) == set(B), (len(A), len(B))
same = [c for c in codes if A[c] == B[c]]; print('the two judges: %d of %d periodicals sorted alike; apart %d (%s)' % (len(same), len(codes), len(codes) - len(same), ', '.join('%s/%s %d' % (a, b, n) for (a, b), n in sorted(collections.Counter((A[c], B[c]) for c in codes if A[c] != B[c]).items()))))
NAME = {'T': 'trade, professional, technical', 'O': 'an organization\'s organ', 'N': 'for the general public (newsstand)', 'X': 'other, or not to be told'}
for y in (1935, 1960):
    cs = [c for c in codes if c.startswith('K%d' % y)]; print('%d: %d units drawn; judged alike %d' % (y, len(cs), sum(1 for c in cs if A[c] == B[c])))
    for k in 'TONX':
        both = [c for c in cs if A[c] == B[c] == k]; either = [c for c in cs if k in (A[c], B[c])]
        print('   %-36s both judges %3d (either %3d)%s' % (NAME[k], len(both), len(either), ('; middle lead of those %g days; on or after the first %d of %d' % (st.median(lead[c] for c in both), sum(1 for c in both if lead[c] <= 0), len(both))) if both else ''))
    nn = [c for c in cs if A[c] == B[c] == 'N']; print('   of the %d for the general public, marked unsure by both judges: %d; by one: %d' % (len(nn), sum(1 for c in nn if not sure[('A', c)] and not sure[('B', c)]), sum(1 for c in nn if sure[('A', c)] != sure[('B', c)])))
