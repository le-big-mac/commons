# second look: one multiset laid for the value 4 of (E11): heavy at 7, ((7,1^10); 0) at 11, u_1, u_2 in T_11,
# the seven elements A'' with ((1^5); 2) at level 2 of 5.  Counted with rcount through main17.analyse (all its assertions).
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t17b')
import main17 as M
r3 = [1, 2] + [0] * 15                                   # u_1 = position 0, u_2 = position 1
r25 = [1, 1, 0, 5, 10, 15, 20] + [1] * 10                # positions 2..6: a full group (1^5) at level 2; the rest one class modulo 25
r7 = [0] * 11 + [1, 2, 3, 4, 5, 6]                       # heavy at 7: T_7 = positions 0..10
r11 = [0] * 7 + list(range(1, 11))                       # T_11 = positions 0..6, S_11 = positions 7..16
B, n = M.crt([r3, r25, r7, r11], [3, 25, 7, 11])
info, fails = M.analyse(B, n)
print('B =', B, 'on Z_%d' % n)
print('count', info['count'], ' 3-split', info['split'], ' structures (5, 7, 11, 13, 13b, 17):', info['struct'])
print('N_q:', info['nq'], ' Y_q:', info['yq'], ' assertions failed:', fails)
