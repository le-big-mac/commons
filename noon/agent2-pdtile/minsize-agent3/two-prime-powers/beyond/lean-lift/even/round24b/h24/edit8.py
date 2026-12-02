s = open('testh24.py').read()
a = "    if o['NP'] > mx[c]: mx[c] = o['NP']; mxB[c] = B\n"
b = "    if o['NP'] > mx[c]: mx[c] = o['NP']; mxB[c] = B\n    if o['struct'] is not None: smx[o['struct']] = max(smx[o['struct']], o['NP'])\n"
assert s.count(a) == 1; s = s.replace(a, b)
a = "tppseen = defaultdict(int); tpponly = defaultdict(int)\n"
b = "tppseen = defaultdict(int); tpponly = defaultdict(int); smx = defaultdict(int)\n"
assert s.count(a) == 1; s = s.replace(a, b)
s += '''if FAM == 'top':
    for S in sorted(smx, key=lambda t: -tab.INFO[t]['bound'])[:12]:
        print('   structure %s: bound %d ; the largest |N\\'| met %d%s' % (tab.name(*S), tab.INFO[S]['bound'], smx[S], ' (the bound is met)' if smx[S] == tab.INFO[S]['bound'] else ''))
'''
open('testh24.py', 'w').write(s)
