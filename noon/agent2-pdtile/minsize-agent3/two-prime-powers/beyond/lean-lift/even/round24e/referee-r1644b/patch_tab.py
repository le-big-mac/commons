import re
src = open('tab_ref.py').read()
src = src.replace("import itertools, sys\n", "import itertools, sys\nfrom functools import lru_cache\n")
old = """            n = 0
            for tau in range(-4,5):
                n += C(c, c+u+tau)*C(y[t], y[t]+tau)*C(z[t], z[t]+tau)
            p1 *= n
            p0 *= C(c, c+u)*Zr(y[t])*Zr(z[t])"""
new = """            n, n0 = nfac(c, y[t], z[t], u)
            p1 *= n
            p0 *= n0"""
assert old in src
src = src.replace(old, new)
src = src.replace("def Fval(s,y,z):", """@lru_cache(maxsize=None)
def nfac(c, yt, zt, u):
    n = 0
    for tau in range(-4,5):
        n += C(c, c+u+tau)*C(yt, yt+tau)*C(zt, zt+tau)
    return n, C(c, c+u)*Zr(yt)*Zr(zt)
@lru_cache(maxsize=None)
def Fval(s,y,z):""")
src = src.replace("def K1(a):", "@lru_cache(maxsize=None)\ndef K1(a):")
src = src.replace("def nb(a):", "@lru_cache(maxsize=None)\ndef nb(a):")
open('tab_ref.py','w').write(src)
