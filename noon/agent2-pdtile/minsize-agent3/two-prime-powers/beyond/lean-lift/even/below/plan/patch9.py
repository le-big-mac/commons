# rulesrun9.py from rulesrun8.py: MODE best:S takes for even r >= 26 the smaller of S*2^r (the joined heavy bound) and the
# texts' termwise bound; odd r: the texts' termwise bound.  This is "the best that I can justify from the texts".
src = open('rulesrun8.py').read()
old = """    if MODE.startswith('mix:'):"""
new = """    if MODE.startswith('best:'):
        sh, _ = prime_to_3_share(m, 'text')
        val = int(sh * (1 + 1e-9) * 2.0 ** m) + 1
        if m % 2 == 0: val = min(val, int(float(MODE.split(':')[1]) * 2.0 ** m) + 1)
    elif MODE.startswith('mix:'):"""
assert src.count(old) == 1
open('rulesrun9.py', 'w').write(src.replace(old, new))
print("written rulesrun9.py")
