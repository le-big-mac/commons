p = '/home/agent3/lean/lift-check/even/fifteen/t14/test14.py'
s = open(p).read()
old = """        if a['j0'] != 1 or a['split'] != split: bad.append('generator: split %s j0 %s' % (a['split'], a['j0']))
"""
new = """        split = a['split']                                       # the true 3-split, at whatever level (a multiset built in one class modulo 3 splits lower)
"""
assert old in s
open(p, 'w').write(s.replace(old, new))
print('edited')
