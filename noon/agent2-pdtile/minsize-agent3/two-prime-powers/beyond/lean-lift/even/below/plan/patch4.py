# fixpts2.py: the terms t_Y, t_Z of (R4) (products with the exact NP(y+z)) were missing in fixpts.py
src = open('fixpts.py').read()
old = """            uX = nu * min(c(y), c(z)); uY = min(nu * c(z), npyz); uZ = min(nu * c(y), npyz)
            D = 0.0 if NPx[y + z] == 0 else nu"""
new = """            tY = nu * NPx[y + z] / 2 ** (z + 1); tZ = nu * NPx[y + z] / 2 ** (y + 1)
            uX = nu * min(c(y), c(z)); uY = min(nu * c(z), npyz, tY); uZ = min(nu * c(y), npyz, tZ)
            D = min(nu, tY, tZ)"""
assert src.count(old) == 1
open('fixpts2.py', 'w').write(src.replace(old, new))
