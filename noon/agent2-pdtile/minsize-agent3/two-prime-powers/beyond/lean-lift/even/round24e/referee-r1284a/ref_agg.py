# Referee: puts the tables of the family runs together (counts by case; largest |Pi| met; the stated number).
import sys, re, glob
tot = {}
npairs = 0
nfail = 0
nfloat = 0
bymod = {}
files = sorted(glob.glob('fam-*.out'))
for f in files:
    for line in open(f):
        m = re.match(r'family (\S+), seed (\d+): (\d+) pairs of classes; (\d+) classes', line)
        if m:
            npairs += int(m.group(3))
            nfloat += int(m.group(4))
            for mm in re.finditer(r'Z_(\d+): (\d+)', line):
                bymod[int(mm.group(1))] = bymod.get(int(mm.group(1)), 0) + int(mm.group(2))
        m = re.match(r'FAILURES: (\d+)', line)
        if m:
            nfail += int(m.group(1))
        m = re.match(r"   (.{52}) (N' empty    |N' not empty) +(\d+) pairs, largest \|Pi\| +(\d+), stated number +(\d+)  (\S+)  at (.*)$", line)
        if m:
            key = (m.group(1).strip(), m.group(2).strip())
            c, mx, bd = int(m.group(3)), int(m.group(4)), int(m.group(5))
            t = tot.setdefault(key, [0, -1, 0, '', set()])
            t[0] += c
            t[4].add(f.split('-')[1])
            if mx > t[1]:
                t[1], t[2], t[3] = mx, bd, m.group(7)
print('%d files, %d pairs of classes, %d failures, %d classes also held against the floating criterion' % (len(files), npairs, nfail, nfloat))
print('by modulus: ' + ', '.join('Z_%d: %d' % (k, v) for k, v in sorted(bymod.items())))
s = 0
for key in sorted(tot):
    c, mx, bd, where, fams = tot[key]
    s += c
    print('| %s | %s | %d | %d | %d | %s |' % (key[0], key[1], c, mx, bd, 'MET' if mx == bd else ('ABOVE' if mx > bd else 'below')))
print('sum of the rows: %d' % s)
# by case only
byc = {}
for key in tot:
    lab = key[0]
    c, mx, bd, where, fams = tot[key]
    t = byc.setdefault(lab, [0, -1, 0, ''])
    t[0] += c
    if mx > t[1]:
        t[1], t[2], t[3] = mx, bd, where
print()
for lab in sorted(byc):
    c, mx, bd, where = byc[lab]
    print('%-50s %7d pairs, largest %6d (stated number for that pair %6d) at %s' % (lab, c, mx, bd, where))
