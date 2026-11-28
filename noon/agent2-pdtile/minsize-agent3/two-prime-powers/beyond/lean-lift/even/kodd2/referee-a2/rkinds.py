# totals of the attack runs by kind of decoration
import ast, glob, re
k = {}
for fn in sorted(glob.glob('out_attack_*.txt') + glob.glob('out_compclimb_*.txt') + glob.glob('out_family_*.txt')):
    for l in open(fn).read().splitlines():
        m = re.match(r"^([a-z\-]+) (\{.*\})$", l)
        if m:
            d = ast.literal_eval(m.group(2)); t = k.setdefault(m.group(1), dict(n=0, full=0, Rn=0, hyp=0, eqSQ=0, maxel=0))
            for x in ('n', 'full', 'Rn', 'hyp', 'eqSQ'): t[x] += d[x]
            t['maxel'] = max(t['maxel'], d['maxel'])
for name, t in k.items(): print(name, t)
print('sum n', sum(t['n'] for t in k.values()), 'sum full', sum(t['full'] for t in k.values()), 'sum R', sum(t['Rn'] for t in k.values()), 'sum hyp', sum(t['hyp'] for t in k.values()))
