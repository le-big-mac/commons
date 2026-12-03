# rulesrun7.py from rulesrun6.py: with the fourth argument "oddpsi" the odd sizes from 25 on take no rule of this folder:
# b(r) = floor(0.9702 * 2^r / sqrt(r)) (root/three, as copy B read it: sqrt(m)*Psi(m) <= 0.9702 for odd m from 17 on)
# and os(r) = b(r).  NU(r) for odd r stays the texts' termwise bound.
src = open('rulesrun6.py').read()
old = """        b[m] = w[0]; os_[m] = min(b[m], osb)"""
new = """        b[m] = w[0]; os_[m] = min(b[m], osb)
        if 'oddpsi' in sys.argv:
            b[m] = isqrt((97020 ** 2 << (2 * m)) // (m * 10 ** 10)); os_[m] = b[m]"""
assert src.count(old) == 1
open('rulesrun7.py', 'w').write(src.replace(old, new))
print("written rulesrun7.py")
