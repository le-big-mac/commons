s = open('o12.py').read()
old = '''        c2, c3 = ROW[sp]
        if a > c2 or b > c3 or o > c2 + c3:'''
new = '''        if o >= 146:
            # the structure of a class with 146 at the other primes: sizes of the classes modulo each prime
            key = tuple((p, tuple(sorted((sum(1 for x in els if x % p == t) for t in range(p)), reverse=True)[:6]))
                        for p in sorted(L.factor(n)) if p != 3)
            if key not in pat146:
                pat146[key] = [0, (n, els)]
            pat146[key][0] += 1
        c2, c3 = ROW[sp]
        if a > c2 or b > c3 or o > c2 + c3:'''
assert old in s
s = s.replace(old, new)
old = '''    viol = 0
    evals = 0
    moduli = {}
'''
new = '''    viol = 0
    evals = 0
    moduli = {}
    pat146 = {}
'''
assert old in s
s = s.replace(old, new)
old = '''    for sp in ROW:
        st = stat[sp]
        if st['wO']:'''
new = '''    print("multisets met with |O*| >= 146, by the sizes of their classes modulo the primes other than 3 (largest six): count, one example")
    for key, (c, ex) in sorted(pat146.items(), key=lambda t: -t[1][0])[:25]:
        print("  ", key, c, "Z_%d" % ex[0], ex[1])
    for sp in ROW:
        st = stat[sp]
        if st['wO']:'''
assert old in s
s = s.replace(old, new)
open('o12.py', 'w').write(s)
