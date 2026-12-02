s = open('fam14_u.py').read()
a = """        for x in ('b1', 'b2', 'b3'):
            m13[x] = r13[10]
            m7[x] = c0
        m13['a4'] = m13['b4'] = r13[11]
        m7['a4'] = m7['b4'] = R.randrange(7)
"""
b = """        for j, x in enumerate(('b1', 'b2', 'b3')):
            m13[x] = r13[10 + j]
            m7[x] = c0
        m13['a4'] = m13['b4'] = m13['t1']
        m7['a4'] = m7['b4'] = R.randrange(7)
"""
assert s.count(a) == 1
open('fam14_u.py', 'w').write(s.replace(a, b))
print('ok')
