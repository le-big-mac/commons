"""Adds up the outputs of the test runs (test_p3.py: test-*.out; test_p3b.py: testb-*.out)."""
import glob, ast, re
tot = {}; n = 0; fails = 0; sizes = {}; mods = {}; kinds = {}; runs = []
for fn in sorted(glob.glob('test-*.out') + glob.glob('testb-*.out')):
    L = open(fn).read().split('\n')
    head = L[0]; nd = int(re.search(r'decorations: (\d+)', L[1]).group(1)); nf = int(re.search(r'FAILURES: (\d+)', L[1]).group(1))
    d = {}
    for line in L:
        if line.startswith('{'): d = ast.literal_eval(line)
        if line.startswith('sizes:'): sz = ast.literal_eval(line[6:].strip())
        if line.startswith('mods:'): md = ast.literal_eval(line[5:].strip())
        if line.startswith('kinds:'): kd = ast.literal_eval(line[6:].strip())
        if line.startswith('largest:'): lg = line
    runs.append((fn, head, nd, nf)); n += nd; fails += nf
    for k, v in d.items(): tot[k] = tot.get(k, 0) + v
    for k, v in sz.items(): sizes[k] = sizes.get(k, 0) + v
    for k, v in md.items(): mods[k] = mods.get(k, 0) + v
    for k, v in kd.items():
        kk = k.split('/')[0]; kinds[kk] = kinds.get(kk, 0) + v
    print(fn, '|', head, '|', nd, 'decorations,', nf, 'failures'); print('    ', lg)
print('ALL RUNS: %d decorations, %d failures' % (n, fails))
print('by sizes of the layers:', dict(sorted(sizes.items())))
print('by modulus:', dict(sorted(mods.items())))
print('by kind of first layer:', dict(sorted(kinds.items())))
print('totals of the counters:', tot)
