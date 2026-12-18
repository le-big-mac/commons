#!/usr/bin/env python3
"""marks.py: the printed reduction's own marks beside a date ("mane." or "m.", and "n.") against (a) the class the register's order of entry
gave the row and (b) what his aberration column asks for (abcol2.out, rows where a day changes it by 0.10 or more).  AN AFTER-LOOK.
usage: marks.py > out/marks.out"""
import os, sys
sys.dont_write_bytecode = True
H = os.path.expanduser('~/')
M = {}
for f, star_col in ((H + 'wansted/data/reduction.tsv', 0), (H + 'wansted/two/data/reduction2.tsv', 0)):
    for line in open(f):
        if line.startswith('#'): continue
        c = line.rstrip('\n').split('\t'); M[(c[0], int(c[4]), int(c[5]), int(c[6]))] = c[7]
rows = [l.rstrip('\n').split('\t') for l in open(H + 'register/after/out/abcol2.out') if l.startswith('ROW\t')]
def kind(mark):
    t = mark.replace('manè.', 'm.').split()
    if 'm.' in t: return 'm. or mane.'
    if 'n.' in t: return 'n.'
    return 'no such mark'
print('morning rows (2.5 h to noon) of the eleven stars with a fit: %d' % len(rows))
print('the print\'s mark | rows | the register\'s order: begins a date, continues a night, not sorted, no row of Busch | where a day is 0.10 or more: his aberration asks the civil morning, the morning after, neither')
for k in ('m. or mane.', 'n.', 'no such mark'):
    sel = [r for r in rows if kind(M[(r[1], int(r[2]), int(r[3]), int(r[4]))]) == k]
    g = [r[7] for r in sel]; tell = [r[11] for r in sel if r[11] != '-']
    print('   %-13s %4d | %3d, %3d, %3d, %3d | %3d, %3d, %3d' % (k, len(sel), g.count('begins a date'), g.count('continues a night'), g.count('not sorted'), g.count('no row of Busch'), tell.count('civil'), tell.count('after'), tell.count('neither')))
print('rows marked "n." one by one:')
for r in rows:
    if kind(M[(r[1], int(r[2]), int(r[3]), int(r[4]))]) == 'n.': print('   %-3s %s %2s %2s old style, %4s h: mark %-6s class %-9s his aberration less today\'s: civil morning %s, morning after %s: %s' % (r[1], r[2], r[3], r[4], r[5], M[(r[1], int(r[2]), int(r[3]), int(r[4]))], r[6], r[8], r[9], r[11]))
print('rows marked "m." or "mane." that the register\'s order did not put at the beginning of a date, or whose aberration asks the morning after:')
for r in rows:
    if kind(M[(r[1], int(r[2]), int(r[3]), int(r[4]))]) == 'm. or mane.' and (r[7] != 'begins a date' or r[11] in ('after', 'neither')): print('   %-3s %s %2s %2s old style, %4s h: mark %-10s class %-9s civil morning %s, morning after %s: %s' % (r[1], r[2], r[3], r[4], r[5], M[(r[1], int(r[2]), int(r[3]), int(r[4]))], r[6], r[8], r[9], r[11]))
# marks on rows that are not morning rows at all
allm = {}
for k, v in M.items():
    kd = kind(v)
    if kd != 'no such mark': allm.setdefault(kd, []).append(k)
mor = set((r[1], int(r[2]), int(r[3]), int(r[4])) for r in rows)
for kd in sorted(allm): print('all rows marked %s: %d; of them morning rows with a fit: %d' % (kd, len(allm[kd]), sum(1 for k in allm[kd] if k in mor)))
