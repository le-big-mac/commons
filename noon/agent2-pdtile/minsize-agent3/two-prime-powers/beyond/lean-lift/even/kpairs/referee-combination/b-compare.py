"""Referee of the combination, part B, comparison made AFTER my own numbers: my rows (b-table.py) against the rows of
the program of P3's referee (referee-p3/f2/mytable.py, function rows), entry by entry, exact fractions,
at the two values of s that the theorems use."""
import sys
src = open('/home/agent3/lean/lift-check/even/kpairs/referee-combination/b-table.py').read().split('\nROUTES = {}')[0]
exec(src)
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kpairs/referee-p3/f2')
import mytable as RT
print('U2 equal:', RT.U2 == U2, '; floor equal:', RT.FLOOR == KE2, '; U_1* equal:', RT.U1S == L3.U1S)
for sarg in ['9271/1000000', '13622/1000000']:
    s = Fr(sarg); mine, info = build(s)
    theirs = RT.rows(s)
    nd = dict(t=0, z=0, g=0, Phi=0); n = 0
    for lab, t, z, g, Ph, gp, gD in theirs:
        n += 1
        p = mine[lab]
        U = p['U']
        if p['t'] != t: nd['t'] += 1
        if p['z'] != z: nd['z'] += 1
        if p['g'] != g: nd['g'] += 1
        if p['P'] - U - U2 != Ph: nd['Phi'] += 1
        assert U == s + (T3S if RT.small(lab) else T3A)
    print('s = %s: rows of theirs %d, of mine %d; entries that differ (t1, zeta, g, Phi): %s' % (sarg, n, len(mine), nd))
