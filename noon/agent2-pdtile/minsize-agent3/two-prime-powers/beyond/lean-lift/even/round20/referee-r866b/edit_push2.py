s = open('push_one.py').read()
a = """def val(o):
    if o['kind'].startswith('c'):
        return -1
"""
assert s.count(a) == 1
s = s.replace(a, """def val(o):
    if target == 'S44444':
        full = o['kind'].startswith('d') or ('s' in o and sorted(o['s']) == [4, 4, 4, 4, 4])
        return o['Sp'] if full else -1
    if o['kind'].startswith('c'):
        return -1
""")
a = "best = []\nn_start = 0\n"
assert s.count(a) == 1
s = s.replace(a, """if target == 'S44444':
    SEEDS5 = [([0, 0, 1, 1, 2, 2, 3, 3], [0, 0, 1, 1, 4, 4], [2, 2, 3, 3, 4, 4]),
              ([0, 0, 1, 1, 2, 2, 3, 3], [0, 0, 2, 2, 4, 4], [1, 1, 3, 3, 4, 4]),
              ([0, 0, 1, 1, 2, 2, 3, 3], [0, 0, 4, 4, 4, 4], [1, 1, 2, 2, 3, 3]),
              ([0, 0, 0, 0, 1, 1, 1, 1], [2, 2, 3, 3, 4, 4], [2, 2, 3, 3, 4, 4])]
""" + a)
open('push_one.py', 'w').write(s)
print('edited')
