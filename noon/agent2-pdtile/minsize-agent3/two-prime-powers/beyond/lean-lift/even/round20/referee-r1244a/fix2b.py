s = open('fix2.py').read()
a = s.index("            def one():\n                c = rng.choice(pool)")
b = s.index("            a1 = one()\n            if style == 'const':\n                return [a1] * 4\n            if style == 'pairs':\n                b1 = one()\n                return [a1, a1, b1, b1]\n            return [a1, one(), one(), one()]\n        return n, C, four2")
new = '''            def one():
                c = rng.choice(pool)
                t3 = 3 ** L.v3(n)
                other = n // t3
                # residue r3 modulo 3; the higher 3-adic digits like those of an element of C, or random; modulo the rest like C or random
                x3 = r3 + 3 * (((c // 3) % (t3 // 3)) if rng.random() < 0.5 else rng.randrange(t3 // 3))
                if other == 1:
                    return x3
                xo = c % other if rng.random() < 0.8 else rng.randrange(other)
                return L.crt([x3, xo], [t3, other])
'''
s = s[:a] + new + s[b:]
open('fix2.py', 'w').write(s)
