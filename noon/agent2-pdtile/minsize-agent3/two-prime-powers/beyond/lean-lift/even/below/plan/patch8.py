# rulesrun8.py from rulesrun7.py: MODE mix:S:NU:ODD takes NP(r) = min(S*2^r, NU*Z(r)) for even r >= 26
src = open('rulesrun7.py').read()
old = """    if MODE.startswith('abs:'):"""
new = """    if MODE.startswith('mix:'):
        _, sa, nb, no = MODE.split(':')
        if m % 2 == 0: val = int(min(float(sa) * 2.0 ** m, float(nb) * Zr[m])) + 1
        else:
            sh, _ = prime_to_3_share(m, no)
            val = int(sh * (1 + 1e-9) * 2.0 ** m) + 1
    elif MODE.startswith('abs:'):"""
assert src.count(old) == 1
open('rulesrun8.py', 'w').write(src.replace(old, new))
print("written rulesrun8.py")
