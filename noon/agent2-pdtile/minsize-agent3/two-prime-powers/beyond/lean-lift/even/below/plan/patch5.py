# rulesrun5.py from rulesrun4.py: MODE nu2:NU_A:M1:NU_B:ODD  takes NP(r) = NU_A*Z(r) for 26 <= r <= M1 and NU_B*Z(r) beyond
src = open('rulesrun4.py').read()
old = """    if MODE.startswith('nu:'):"""
new = """    if MODE.startswith('nu2:'):
        _, na, m1, nb, no = MODE.split(':')
        if m % 2 == 0: val = int(float(na if m <= int(m1) else nb) * Zr[m]) + 1
        else:
            sh, _ = prime_to_3_share(m, no)
            val = int(sh * (1 + 1e-9) * 2.0 ** m) + 1
    elif MODE.startswith('nu:'):"""
assert src.count(old) == 1
open('rulesrun5.py', 'w').write(src.replace(old, new))
print("written rulesrun5.py")
