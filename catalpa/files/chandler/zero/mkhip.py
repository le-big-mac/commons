"""mkhip.py: the service's answer (~/wanzero/lit/hip/hip23.tsv, tab-separated, with its own header lines) made into ~/wanzero/data/hip23.tsv:
code, HIP, HD, right ascension and declination (degrees, ICRS, epoch 1991.25), the two motions (thousandths of a second a year; the first
already times cos dec) and the range of the second. Every one of the 23 HD numbers must be there once. The service's header (which holds a
help-desk address) is not copied."""
import os, sys
H = os.path.expanduser('~/wanzero/')
code = {}
for line in open(H + 'data/stars-hd.tsv', encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    c = line.rstrip('\n').split('\t'); code[int(c[3])] = c[0]
assert len(code) == 23
rows = []; head = None
for line in open(H + 'lit/hip/hip23.tsv', encoding='utf-8', errors='replace'):
    if line.startswith('#') or not line.strip(): continue
    c = [x.strip() for x in line.rstrip('\n').split('\t')]
    if head is None:
        if c[0] == 'HIP': head = c
        continue
    if not c[0].lstrip('-').isdigit(): continue
    r = dict(zip(head, c)); rows.append(r)
assert head == ['HIP', 'HD', 'Vmag', 'RAICRS', 'DEICRS', 'Plx', 'pmRA', 'pmDE', 'e_pmRA', 'e_pmDE'], head
got = {}
for r in rows:
    hd = int(r['HD']); assert hd in code and hd not in got, hd; got[hd] = r
assert len(got) == 23, sorted(set(code) - set(got))
with open(H + 'data/hip23.tsv', 'w', encoding='utf-8') as f:
    f.write('# the 23 stars of Busch\'s Table V in the Hipparcos catalogue (I/239, from the VizieR mirror): code, HIP, HD, right ascension, declination (degrees, ICRS, epoch 1991.25), motion in right ascension times cos dec, motion in declination, its range (thousandths of a second a year)\n')
    for hd, T in sorted(code.items(), key=lambda kv: kv[1]):
        r = got[hd]; f.write('\t'.join([T, r['HIP'], r['HD'], r['RAICRS'], r['DEICRS'], r['pmRA'], r['pmDE'], r['e_pmDE']]) + '\n')
print('written', len(got), 'stars')
