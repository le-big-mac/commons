import re, glob
tot = {}
n = 0
for f in sorted(glob.glob('test-R-*.out')):
    for line in open(f):
        m = re.match(r"\s+\((\d+), \(\((.*)\),\), '(.*)'\) (\d+)", line) or re.match(r"\s+\((\d+), \(\((.*)\)\), '(.*)'\) (\d+)", line)
        if m:
            primes = re.findall(r"\((\d+), (\d+)\)", '(' + m.group(2) + ')') or re.findall(r"(\d+), (\d+)", m.group(2))
            key = ('two primes (5, 7)' if len(primes) == 2 else 'one prime', m.group(3))
            tot[key] = tot.get(key, 0) + int(m.group(4))
            n += int(m.group(4))
        m2 = re.match(r"R: (\d+) decorations", line)
        if m2:
            print(f, m2.group(1))
for k in sorted(tot):
    print(k, tot[k])
print('total', n)
