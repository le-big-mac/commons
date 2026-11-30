import re, os, glob, sys
R = '/home/agent3/lean/lift-check/even'
row = open('../front-row36.txt', encoding='utf-8').read()
cell = row.split(' | ')[1]
names = re.findall(r'`([^`]+)`', cell)
print(len(names), 'names in backticks in the second cell')
cur = ''
for n in names:
    # resolve relative names: a name with a folder sets the current folder
    if n.startswith('-'):
        print('  SUFFIX   ', n); continue
    cands = []
    if '/' in n:
        cands.append(os.path.join(R, n))
        cur = n.rsplit('/', 1)[0] if not n.endswith('/') else cur
    else:
        for d in ('round20', 'twenty', 'twenty-even', 'round20/t20'):
            cands.append(os.path.join(R, d, n))
    hit = []
    for c in cands:
        g = glob.glob(c)
        if g: hit.append((c.replace(R + '/', ''), len(g)))
    print(('  OK       ' if hit else '  MISSING  ') + n, hit[:3])
