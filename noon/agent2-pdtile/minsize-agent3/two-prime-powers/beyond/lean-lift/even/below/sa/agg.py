import re, glob
tot = {}
fam = {}
nm = 0
for f in ['satest-A.out', 'satest-B.out', 'satest-C.out', 'satest-D20.out', 'satest-E22.out']:
    for line in open(f):
        m = re.match(r'multisets:\s+(\d+)', line)
        if m:
            nm += int(m.group(1)); continue
        m = re.match(r'family (.*?)\s+multisets\s+(\d+)\s+with N-prime nonempty\s+(\d+)', line)
        if m:
            a = fam.setdefault(m.group(1), [0, 0]); a[0] += int(m.group(2)); a[1] += int(m.group(3)); continue
        m = re.match(r'(.*?)\s+cases\s+(\d+)\s+largest ([0-9.]+)\s+at (.*)', line)
        if m:
            key = m.group(1).strip()
            if key.startswith('m='):
                key = re.sub(r' = \d+', '', key)
            a = tot.setdefault(key, [0, 0.0, None, None])
            a[0] += int(m.group(2))
            if float(m.group(3)) > a[1]:
                a[1] = float(m.group(3)); a[2] = m.group(4).strip()[:150]; a[3] = f
print('multisets in the five runs:', nm, '; with N-prime nonempty:', sum(v[1] for v in fam.values()))
for k in fam:
    print('family | %s | %d | %d' % (k, fam[k][0], fam[k][1]))
for k in sorted(tot):
    print('%s || cases %d || largest %.4f || %s || %s' % (k, tot[k][0], tot[k][1], tot[k][3], tot[k][2]))
