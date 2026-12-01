import re
s = open('t_w18.py').read()
a = s.index('    def res(shape, q, qq):'); b = s.index('    l5 = res(s5, 5, n5)')
new = '''    def res(shape, q, qq):
        out = []
        for c, s in enumerate(shape):
            for _ in range(s):
                if qq == q: out.append(c % q)
                elif c < q: out.append(q * c)                         # the full group: one class modulo q, the classes c modulo q^2
                else: out.append(1 + (c - q) % (q - 1))                # the other elements: other classes modulo q
        return out
'''
s = s[:a] + new + s[b:]
a = s.index('    if rng.random() < 0.5:\n        k2 ='); b = s.index('    A = []\n    for k in range(18):')
s = s[:a] + s[b:]
open('t_w18.py', 'w').write(s)
