s = open('fam_u.py').read()
a = """    n = len(signs)
    res = [None] * n
    minus = ["""
b = """    if kappa < 0:
        return balanced([-x for x in signs], fixed, -kappa, p)
    n = len(signs)
    res = [None] * n
    minus = ["""
assert s.count(a) == 1
open('fam_u.py', 'w').write(s.replace(a, b))
print('ok')
