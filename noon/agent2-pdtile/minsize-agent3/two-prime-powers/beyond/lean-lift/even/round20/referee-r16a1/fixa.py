s = open('tt.py').read()
old = """        dg = sub5(sz) if n5pow > i else [0] * sz
        for d in dg:
            x = base + 5 ** (i - 1) * c
            if n5pow > i:
                if d is None: x += 5 ** i * 0 + (5 ** (i + 1) * 1 if n5pow > i + 1 else 0)
                else: x += 5 ** i * d
            r5.append(x % 5 ** n5pow)
"""
new = """        dg = sub5(sz) if n5pow > i else [0] * sz
        deep = (None in dg) and n5pow > i + 1
        for d in dg:
            x = base + 5 ** (i - 1) * c
            if n5pow > i:
                if deep: x += (5 ** i) if d is None else (5 ** (i + 1) * d)
                else: x += 5 ** i * (0 if d is None else d)
            r5.append(x % 5 ** n5pow)
"""
assert s.count(old) == 1; s = s.replace(old, new)
old = """            if P7 == 49: r7 = 7 * r7 + 3 if rng.random() < .5 else r7 + 7 * rng.randrange(7)
"""
new = """            if P7 == 49: r7 = (7 * r7 + 3) if up else (r7 + 7 * ((t * 3) % 7))
"""
assert s.count(old) == 1; s = s.replace(old, new)
old = """    kind = rng.random()
    heavy7"""
new = """    kind = rng.random(); up = rng.random() < .5
    heavy7"""
assert s.count(old) == 1; s = s.replace(old, new)
old = """, ((6, 6) + (1,) * 9, -1)]"""
assert s.count(old) == 1; s = s.replace(old, "]")
open('tt.py', 'w').write(s)
print("ok")
