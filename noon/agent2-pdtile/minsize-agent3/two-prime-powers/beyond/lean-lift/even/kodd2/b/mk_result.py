"""puts the output lines of the programs, word for word, into body.md and writes result.md"""
def lines(fn, idx=None, width=None):
    L = open(fn).read().rstrip('\n').split('\n')
    if idx is not None: L = [L[i] for i in idx if i < len(L)]
    return L
def block(parts):
    return '```\n' + '\n'.join(parts) + '\n```'
s = open('body.md').read()
rep = {
 'SELFCHECK': block(['$ t_selfcheck.py'] + lines('t_selfcheck.out', [0]) + ['$ kb.py   (K_same, K_other) of {1,2} on Z_3; {3,5,6,9,10,12} and {1,2,3,7,9,11} on Z_15; the twelve on Z_105; the fours on Z_3'] + lines('t_selfcheck.out', [1, 2, 3])),
 'YPLUS': block(lines('t_yplus_35.out') + lines('t_yplus_55.out') + lines('t_yplus_77.out')),
 'TONE': block(lines('t_one.out')),
 'GRAPH': block(lines('t_graph.out')),
 'K2': block(lines('t_k2_175.out') + lines('t_k2_245.out')),
 'SUMS': block(lines('sums_b.out')),
}
pp = []
for fn in ('t_pairs_175.out', 't_pairs_245.out', 't_pairs_175_b.out', 't_pairs_245_b.out'):
    L = lines(fn); k = next(i for i, x in enumerate(L) if x.startswith('  what the divisors carry'))
    head = [x for x in L[:k] if not x.startswith('  kinds')] if not fn.endswith('_b.out') else L[:k]
    pp += ['$ ' + fn] + head
    if fn.endswith('_b.out'): pp += L[k:k + 6] + ['    ... (%d more rows in the file)' % max(0, len(L) - k - 6)]
rep['PAIRS'] = block(pp)
rep['T1225'] = block(lines('t_1225.out'))
rep['PAIRSJ'] = block(['$ t_selfcheck2.py'] + lines('t_selfcheck2.out') + ['$ t_pairs_175_J.out'] + [x for x in lines('t_pairs_175_J.out') if not x.startswith('    (')] + ['    ... (the table is in the file)'])
for k, v in rep.items():
    assert s.count('\n' + k + '\n') == 1, k
    s = s.replace('\n' + k + '\n', '\n' + v + '\n')
open('result.md', 'w').write(s)
print(len(s.split()), 'words')
