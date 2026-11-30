# Sums of the counts of my runs, for the report (read from the output files).
import ast, glob, re
tot = {}
mx = {}
mn = {}
files = sorted(glob.glob('t20-*.out') + glob.glob('push-*.out'))
for f in files:
    for line in open(f):
        m = re.match(r"^(all|b: [a-z ]+|c: [a-z0-9+ ,()FF]+|d: [^{]+|\(4,4,4,4,4\), all) (\{.*\})\s*$", line)
        if not m:
            continue
        kind = m.group(1).strip()
        d = ast.literal_eval(m.group(2))
        tot[kind] = tot.get(kind, 0) + d['n']
        for k, v in d.items():
            if k == 'n':
                continue
            if k.startswith('min_'):
                mn[(kind, k)] = min(mn.get((kind, k), 10 ** 9), v)
            else:
                mx[(kind, k)] = max(mx.get((kind, k), -1), v)
print('files:', files)
for kind in sorted(tot):
    print(kind, '| multisets:', tot[kind], '| largest:', {k[1]: v for k, v in sorted(mx.items()) if k[0] == kind}, '| least:', {k[1]: v for k, v in sorted(mn.items()) if k[0] == kind})
n14 = 0
for f in sorted(glob.glob('t14-*.out')):
    for line in open(f):
        if line.startswith('n '):
            n14 += int(line.split()[1])
print('fourteen elements, multisets in', sorted(glob.glob('t14-*.out')), ':', n14)
