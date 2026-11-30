# Remark S1 on the two multisets named in the text that are one full group (12,2,2,2,2) with both unions large.
import sys
sys.argv = ['t20.py', '0', '0', 'none']
src = open('t20.py').read().split("MODL = [")[0]
ns = {}
exec(compile(src, 't20-defs', 'exec'), ns)
analyse = ns['analyse']
for name, n, B in (('Z_14175, 218824', 14175, [1435, 1435, 1940, 1940, 5004, 5004, 5125, 5125, 7070, 7070, 8150, 8150, 8151, 8151, 9678, 9678, 10705, 10705, 11877, 11877]),
                   ('Z_15, the text\'s built one', 15, [3, 3, 5, 5, 5, 5, 5, 5, 6, 6, 9, 9, 10, 10, 10, 10, 10, 10, 12, 12])):
    o = analyse(B, n)
    assert o['kind'].startswith('c') and sorted(o['s']) == [2, 2, 2, 2, 12] and o['TY'] == 0 and o['TZ'] == 0 and o['Sp'] == o['TX'] <= 452
    print(name, '| S\'', o['Sp'], 'T_X', o['TX'], 'T_Y', o['TY'], 'T_Z', o['TZ'], 'N\'', o['Np'], 'n_YZ', o['nYZ'], 'all', o['total'])
