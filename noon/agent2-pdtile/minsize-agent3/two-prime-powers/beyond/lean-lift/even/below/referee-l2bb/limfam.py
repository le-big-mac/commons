# limfam.py -- referee: where the rising rows that are not heavy go, family by family (a reading of the rules as
# m grows with the two small classes held; arithmetic in fractions; NOT a proof of a limit: the II part is taken
# as 0.190110 * min(1, the other order of (R6) in the limit), which is what (R6) gives when (R6'') has grown past it)
from reflib import *
load_table()
nu = NU_BAR
print('even m, rows (m - 201 - z, 201, z), z odd: nu + 0.190110*min(1, c_201 + nu*c_(201+z)*2^(z-1)) + III')
for z in range(5, 22, 2):
    bz = Fr(b(z), 2 ** z); sz = Fr(os_(z), 2 ** z)
    c201 = Fr(M(201), 2 ** 201)
    iii = c201 * ((WBAR + UBAR * WBAR) * bz - (WBAR - VBAR) * (bz - sz) / 2)
    other = c201 + nu * Fr(M(201 + z), 2 ** (201 + z)) * 2 ** (z - 1)
    ii = UA * min(Fr(1), other)
    print('  z = %2d: II %s, III %s, sum with nu %s' % (z, dec_up(ii), dec_up(iii), dec_up(nu + ii + iii)))
print('odd m, rows (m - 202 - z, 202, z), z even (X the large odd class): 0.190110 + 0.190110*min(1, c_202*(1+nu) ... ) + III')
for z in range(4, 21, 2):
    bz = Fr(b(z), 2 ** z)
    c202 = Fr(M(202), 2 ** 202)
    iii = WBAR * (1 + UBAR) * c202 * bz
    # the other order of (R6): NU(x+z) * (M(y) + NP(y+z)/2) with y = 202: in units ubar * (c_202 + nu*c_(202+z)*2^(z-1))
    other = c202 + nu * Fr(M(202 + z), 2 ** (202 + z)) * 2 ** (z - 1)
    ii = UA * min(Fr(1), other)
    print('  z = %2d: II %s, III %s, sum with 0.190110 %s' % (z, dec_up(ii), dec_up(iii), dec_up(UA + ii + iii)))
print('RESULT limfam printed')
