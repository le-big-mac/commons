import re, glob
tot = 0; per = {}
for f in sorted(glob.glob('rows-*.out')):
    n = 0
    for l in open(f):
        m = re.match(r"\s+\((\S+?)\s+rows\s+(\d+)", l)
        if m:
            n += int(m.group(2))
    per[f] = n; tot += n
for f, n in per.items():
    print(f, n)
print('all runs together (the sizes 30000, 30001 near the border stand in two runs):', tot)
