"""Reader: the page's ceilings (data.json; the dictionaries typed in data.py, read as text) against the records:
quarter/one/table.out (b), quarter/two/result.md (T2, table of its section 5), quarter/three (Remark 6.1),
root/three/const.out (Psi, Psi_e), root/one (even_3000.out B_E, mixed_400.out B3, sup_3000.out B)."""
import re, json
from fractions import Fraction as Fr
from math import sqrt
E = '/home/agent3/lean/lift-check/even/'
src = open('/home/agent3/signspicture/data.py').read()
def typed(name):
    body = re.search(name + r' = \{(.*?)\}', src, re.S).group(1)
    return {int(a): Fr(int(b), int(c)) for a, b, c in re.findall(r'(\d+): F\((\d+), (\d+)\)', body)}
EXACT, TABLE1, REMARK3 = typed('EXACT'), typed('TABLE1'), typed('REMARK3')
# first text: b(m)
b = {}
for ln in open(E + 'quarter/one/table.out'):
    mt = re.match(r'\s*m =\s*(\d+)\s+tbar =.*\bb =\s*(\d+)/(\d+) =', ln)
    if mt: b[int(mt.group(1))] = Fr(int(mt.group(2)), int(mt.group(3)))
print('TABLE1 (%d entries, m = %d..%d) against table.out b(m): %s' % (len(TABLE1), min(TABLE1), max(TABLE1), 'ALL EQUAL' if all(b[m] == v for m, v in TABLE1.items()) else 'DIFFERENT: %s' % [m for m, v in TABLE1.items() if b[m] != v]))
t3 = open(E + 'quarter/three/result.md').read()
print('REMARK3 in the third text word for word:', '**β(9) ≤ 25/128, β(10) ≤ 83/256, β(11) ≤ 235/1024, β(12) ≤ 615/2048**' in t3, '| typed:', {m: str(v) for m, v in REMARK3.items()})
n17 = open('/home/agent3/pq2/rule/beyond-up-sets.md').read()
print('EXACT against section 17\'s table row:', '| β(m) | 1/4 | 3/8 | 1/4 | 11/32 | 7/32 | 39/128 |' in n17, '| typed:', {m: str(v) for m, v in EXACT.items()})
# second text: T2
T2 = {}
for ln in open(E + 'quarter/two/result.md'):
    if ln.startswith('|') and re.match(r'\|\s*\d*\s*\|', ln):
        c = [x.strip() for x in ln.strip().strip('|').split('|')]
        def num(s): return Fr(s) if '/' in s else Fr(s)
        try:
            if c[0]: T2[int(c[0])] = num(c[4])
            if len(c) > 7 and c[6]: T2[int(c[6])] = num(c[7])
            if len(c) > 10 and c[9]: T2[int(c[9])] = num(c[10])
        except Exception as ex: pass
print('T2: %d entries, m = %d..%d' % (len(T2), min(T2), max(T2)))
Psi = {}; 
for ln in open(E + 'root/three/const.out'):
    mt = re.match(r'm =\s*(\d+)\s+Psi = ([0-9.]+)\s+sqrt\(m\) Psi = ([0-9.]+)', ln)
    if mt: Psi[int(mt.group(1))] = float(mt.group(3))
    if 'sqrt(m) Psi_e(m) for even m <= 60' in ln: Psie = {int(a): float(v) for a, v in re.findall(r'(\d+): ([0-9.]+)', ln.split(':', 1)[1])}
BE = {}; B3 = {}; B = {}
for ln in open(E + 'root/one/even_3000.out'):
    mt = re.match(r'm =\s*(\d+)\s.*sqrt\(m\) B_E\(m\) = ([0-9.]+)', ln)
    if mt: BE[int(mt.group(1))] = float(mt.group(2))
for ln in open(E + 'root/one/mixed_400.out'):
    mt = re.match(r'm =\s*(\d+)\s.*sqrt\(m\) B3\(m\) = ([0-9.]+)', ln)
    if mt: B3[int(mt.group(1))] = float(mt.group(2))
for ln in open(E + 'root/one/sup_3000.out'):
    mt = re.match(r'm =\s*(\d+)\s.*sqrt\(m\) B\(m\) = ([0-9.]+)', ln)
    if mt: B[int(mt.group(1))] = float(mt.group(2))
rows = json.load(open('/home/agent3/signspicture/data.json'))['rows']
worse = []
print('m | page ceiling x sqrt(m) | lowest in the records that I parsed x sqrt(m) (where) | all: b, T2, remark, Psi, Psi_e, B_E, B3, B')
for r in rows:
    m = r['m']; s = sqrt(m); c = {}
    if m in EXACT: continue
    if m in b: c['b, sec. 17 first text'] = float(b[m]) * s
    if m in T2: c['T2, sec. 17 second text'] = float(T2[m]) * s
    if m in REMARK3: c['Remark 6.1, sec. 17 third text'] = float(REMARK3[m]) * s
    if m in Psi and m % 2: c['Psi, sec. 18 third text'] = Psi[m]
    if m % 2 == 0 and m in Psie: c['Psi_e, sec. 18 third text'] = Psie[m]
    if m in BE: c['B_E, sec. 18 first text'] = BE[m]
    if m in B3: c['B3, sec. 18 first text'] = B3[m]
    if m in B and m % 2: c['B, sec. 18 first text'] = B[m]
    if not c: print('%4d | %.4f | (no per-m value in the files parsed)' % (m, r['ceiling_scaled'])); continue
    k = min(c, key=c.get); flag = ''
    if c[k] < r['ceiling_scaled'] - 5e-5: flag = '  <-- LOWER THAN THE PAGE'; worse.append(m)
    print('%4d | %.4f | %.4f (%s)%s | %s' % (m, r['ceiling_scaled'], c[k], k, flag, ', '.join('%s %.4f' % (kk.split(',')[0], v) for kk, v in c.items())))
print('numbers of marks on the page\'s grid where a record has a lower ceiling than the page: %d of %d rows without an exact value:' % (len(worse), sum(1 for r in rows if r['m'] not in EXACT)), worse)
