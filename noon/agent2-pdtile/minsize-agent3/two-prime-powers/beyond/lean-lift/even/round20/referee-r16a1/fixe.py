s = open('tt.py').read()
old = """        B, _ = build5(m, sizes, n5pow, rest)
        n = 5 ** n5pow
        for P in rest: n *= P
"""
new = """        n = 5 ** n5pow
        for P in rest: n *= P
        if n > 9000: continue                      # larger moduli: the table of x^k modulo Phi_d takes minutes (first run with seed 31 was ended for it)
        B, _ = build5(m, sizes, n5pow, rest)
"""
assert s.count(old) == 1; s = s.replace(old, new)
open('tt.py', 'w').write(s)
print("ok")
