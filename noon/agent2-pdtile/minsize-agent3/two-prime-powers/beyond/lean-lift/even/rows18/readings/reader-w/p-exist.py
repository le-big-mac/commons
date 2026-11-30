import os, re, glob
E = '/home/agent3/lean/lift-check/even/'
row = open('/home/agent3/pq2/rule-drafts/round-sec35/front-row.txt', encoding='utf-8').read()
names = re.findall(r'`([^`]+)`', row)
print(len(names), 'names in backticks')
ctx = None
def tryp(n):
    c = []
    for base in ('', 'round19/', 'rows18/', 'eighteen-even/', 'round19/t18/'):
        g = glob.glob(E + base + n)
        if g: c.append((base, len(g)))
    return c
for n in names:
    print('%-55s' % n, tryp(n) or 'NOT FOUND AS WRITTEN')
for d in ('round19/t18', 'rows18/r14a', 'rows18/r10', 'rows18/r8', 'rows18/r14b', 'rows18/mine', 'round19/mine', 'round19/mine/open18', 'round19/readings', 'rows18/readings'):
    p = E + d
    print('\n##', d, 'exists' if os.path.isdir(p) else 'MISSING')
    if os.path.isdir(p):
        L = sorted(os.listdir(p)); print('  ', len(L), 'entries:', ', '.join(L[:60]) + (' …' if len(L) > 60 else ''))
