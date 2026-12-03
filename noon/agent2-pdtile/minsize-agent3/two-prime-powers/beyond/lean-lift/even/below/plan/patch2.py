# rulesrun3.py from rulesrun2.py: MODE nu:NU_E:text takes the constant for even r and the texts' termwise bound for odd r
src = open('rulesrun2.py').read()
old = """        _, ne, no = MODE.split(':')
        v = float(ne) * Zr[m] if m % 2 == 0 else float(no) * Mr[m]
        val = int(v) + 1"""
new = """        _, ne, no = MODE.split(':')
        if m % 2 == 0: val = int(float(ne) * Zr[m]) + 1
        elif no in ('text', 'crude'):
            sh, _ = prime_to_3_share(m, no)
            val = int(sh * (1 + 1e-9) * 2.0 ** m) + 1
        else: val = int(float(no) * Mr[m]) + 1"""
assert src.count(old) == 1
open('rulesrun3.py', 'w').write(src.replace(old, new))
print("written rulesrun3.py")
