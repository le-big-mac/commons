import glob, ast
tot = {}; twop = {}
for fn in sorted(glob.glob('test-*.out') + glob.glob('testb-*.out')):
    for line in open(fn):
        if line.startswith('kinds:'):
            for k, v in ast.literal_eval(line[6:].strip()).items():
                a, b = k.split('/'); tot[b] = tot.get(b, 0) + v
                if b == 'plantcross': twop['plantcross'] = twop.get('plantcross', 0) + v
print('by kind of inner decoration (all runs):', dict(sorted(tot.items())))
print('planted crossed (15 elements):', twop)
runs = sorted(glob.glob('test-*.out') + glob.glob('testb-*.out')); print('runs:', len(runs))
