import re
E = '/home/agent3/lean/lift-check/even/'
def src(fn):
    return re.sub(r'\s+', ' ', open(E + fn).read())
def cut(fn, start, end):
    s = src(fn); i = s.index(start); j = s.index(end, i); return s[i:j + len(end)]
def rep(fn, old, new, count=1):
    s = open(fn).read()
    assert s.count(old) == count, (fn, old[:60], s.count(old))
    open(fn, 'w').write(s.replace(old, new))
out = open('salast.out').read()
q2 = re.findall(r'summands \(groups on the branch NS holds\): least, largest: \(\(([0-9.]+), (\d+)\), \(([0-9.]+), (\d+)\)\)', out)
q3 = re.findall(r'/U°\(m\), where every Direct is a summand: least, largest: \(\(([0-9.]+), (\d+)\), \(([0-9.]+), (\d+)\)\)', out)
assert len(q2) == 1 and len(q3) == 1
pc = lambda x: '%.1f' % (100 * float(x))
assert pc(q2[0][2]) == '91.8'
sab = cut('below/report-referee-sab.md', 'In my part the text stands: Lemma A5', 'which were not mine to referee.')
f = 'part0-head.md'
rep(f, '@@Q2MIN@@', pc(q2[0][0]), 2)
rep(f, '@@Q3MIN@@', pc(q3[0][0]), 2)
rep(f, '@@Q3MAX@@', pc(q3[0][2]), 2)
rep(f, '@@SABFULL@@', sab.replace('*', '\\*'))
assert '@@' not in open(f).read()
print('sab:', sab)
print(pc(q2[0][0]), pc(q3[0][0]), pc(q3[0][2]))
