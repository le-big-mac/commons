import re
from fractions import Fraction as F
B = '/home/agent3/lean/lift-check/even/below/'
t = open('takers.out', encoding='utf-8').read()
fin = open(B + 'n1/result.final.md', encoding='utf-8').read().split('\n')
rows = {}
for ln in fin:
    m = re.match(r'^\| (\{[\d,]+\}) \|', ln)
    if m and m.group(1) not in rows:
        rows[m.group(1)] = ln
ok = 0; bad = []
vals = {}
for M0, name, u in re.findall(r'M0 = +(\d+) +(\{[\d,]+\}) +u = (0\.\d{9})', t):
    vals[(int(M0), name)] = u
    if u in rows.get(name, ''):
        ok += 1
    else:
        bad.append((M0, name, u))
print('terms formed by my program that stand in the row of their pattern in the text\'s term table: %d of %d; not: %s' % (ok, len(vals), bad))
s = sum(F(vals[(202, n)]) for n in ('{5,7}', '{5,11}', '{5,49}', '{5,13}'))
print('the four attached patterns of 5 at 202 together (nine-decimal terms):', float(s))
n = open('numchk.out', encoding='utf-8').read()
print('lists counted one by one in numchk.out:', len(re.findall(r'one by one: bad at d', n)), '; lists by the cell probabilities:', len(re.findall(r'by the cell probabilities', n)))
print('agrees at 202:', len(re.findall(r'agrees to nine decimals: True', t)))
l = open('lookup.out', encoding='utf-8').read()
print('quoted strings found at a source:', len(re.findall(r'QUOTE found', l)), '; not found as they stand:', len(re.findall(r'QUOTE NOT FOUND', l)))
import os
print('np-star copy exists:', os.path.exists(B + 'np-star.as-at-second-look.tsv'), '; n1mk3.py exists:', os.path.exists(B + 'n1/n1mk3.py'))
c = open('cutstat.out', encoding='utf-8').read().split('\n')
print(c[0]); print(c[3])
