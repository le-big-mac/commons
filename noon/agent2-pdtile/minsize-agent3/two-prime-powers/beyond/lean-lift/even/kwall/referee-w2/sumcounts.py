import ast
L = open('odd-51.out').read().splitlines()
p1 = ast.literal_eval(L[0].split('part 1:')[1].strip()); p2 = ast.literal_eval(L[2].split('part 2:')[1].strip())
s = lambda d, key: sum(v for k, v in d.items() if key in k)
print('n_1 odd: decorations', s(p1, 'n_1 odd: decorations'), 'E0>0', s(p1, "n_1 odd: E0>0"), 'E1>0', s(p1, "n_1 odd: E1>0'"), 'E1>0 with n_1+n_2<=8', s(p1, 'E1>0 with'))
print('u_A: decorations', s(p2, 'u_A: decorations'), 'u_A>0', s(p2, 'u_A > 0'), 'n_1+n_2<=8', p2['n_1+n_2<=8'], 'layer of six or more', p2['layer of six or more'])
for f in ('climb-41.out', 'climb-42.out'):
    t = open(f).read().splitlines()
    d = ast.literal_eval(t[1][t[1].index('{'):])
    print(f, t[0], '| more than 16 elements', d['r>16'], '| case N', d['case N'], 'E>0', d['case N, E>0'], '| case C', d['case C'], 'E1>0', d['case C, E1>0'], '| E0>0', d['E0>0'])
