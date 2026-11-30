s = open('test_p88.py').read()
old = """def one(n, C, K, tag=''):"""
new = """# two named pairs for the cases with a lower class of 3-split (6,1,1) and (4,3,1) (added after the second run, which met no pair there)
named.append((189, [crt([(27, 0), (7, r)]) for r in range(6)] + [crt([(27, 1), (7, 6)]), crt([(27, 2), (7, 6)])], [crt([(27, t), (7, 0)]) for t in (0, 0, 0, 0, 3, 3, 6, 6)]))
named.append((135, [crt([(27, 0), (5, r)]) for r in (1, 2, 3, 4)] + [crt([(27, 1), (5, 0)])] + [crt([(27, 2), (5, 0)])] * 3, [crt([(27, t), (5, 0)]) for t in (0, 0, 0, 0, 3, 3, 6, 6)]))
def one(n, C, K, tag=''):"""
assert old in s; s = s.replace(old, new)
open('test_p88.py', 'w').write(s)
print('edited')
