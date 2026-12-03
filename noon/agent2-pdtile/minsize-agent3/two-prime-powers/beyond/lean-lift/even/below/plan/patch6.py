# rulesrun6.py from rulesrun5.py: MODE abs:S:ODD takes NP(r) = floor(S*2^r) + 1 for even r >= 26
# (S = 0.0046355: Theorem V (a) of kpairs' combination with the heavy step of limits.md for a class of at least one element)
src = open('rulesrun5.py').read()
old = """    if MODE.startswith('nu2:'):"""
new = """    if MODE.startswith('abs:'):
        _, sa, no = MODE.split(':')
        if m % 2 == 0: val = int(float(sa) * 2.0 ** m) + 1
        else:
            sh, _ = prime_to_3_share(m, no)
            val = int(sh * (1 + 1e-9) * 2.0 ** m) + 1
    elif MODE.startswith('nu2:'):"""
assert src.count(old) == 1
open('rulesrun6.py', 'w').write(src.replace(old, new))
print("written rulesrun6.py")
