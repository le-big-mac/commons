# edit5.py -- a finer estimate for the case (f')2b in p3consts.py: II by (R6'') (NU(x+z)*M(y) + NP(y+z)*2^x)
# in the place of (R6) (NU(x+y)*2^z); the first form (room 0.005865) is kept in the output as a line of information
p = 'p3consts.py'
s = open(p).read()
old = '''show("(f')2b", nu + ub(1919) * r2019 + K3 * Fr(1, 2) * sqrt_up(2 / (102 * PI)) * sqrt_up(Fr(2021 * 10, 9 * 2020)), U, 'Ubar')
'''
new = '''show("(f')2b", nu + ub(201) * sqrt_up(Fr(2 * 2021) / (PI * 201 * 1819)) + nu * r2019
     + K3 * Fr(1, 2) * sqrt_up(2 / (102 * PI)) * sqrt_up(Fr(2021 * 10, 9 * 2020)), U, 'Ubar')
old2b = nu + ub(1919) * r2019 + K3 * Fr(1, 2) * sqrt_up(2 / (102 * PI)) * sqrt_up(Fr(2021 * 10, 9 * 2020))
print("         ((f')2b in its first form, with II <= ubar(1919)*sqrt(20/19) from (R6): %s; not used)" % dec(old2b))
'''
assert s.count(old) == 1
open(p, 'w').write(s.replace(old, new))
print('edited p3consts.py')
