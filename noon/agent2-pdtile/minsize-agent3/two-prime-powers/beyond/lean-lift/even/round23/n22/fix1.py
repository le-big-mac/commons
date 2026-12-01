s = open('cnt22.py').read()
a = """    for t in range(h1):   # element 1 + t: its bit in I is bit (h1 - 1 - t)  (half_sums doubles: the first value is the top bit)
        S[:, 1 + t] = 1 - 2 * ((I >> (h1 - 1 - t)) & 1)
    for t in range(h2):
        S[:, 1 + h1 + t] = 1 - 2 * ((J >> (h2 - 1 - t)) & 1)"""
b = """    for t in range(h1):   # element 1 + t: its bit in I is bit t  (half_sums doubles: the value added last is the top bit)
        S[:, 1 + t] = 1 - 2 * ((I >> t) & 1)
    for t in range(h2):
        S[:, 1 + h1 + t] = 1 - 2 * ((J >> t) & 1)"""
assert s.count(a) == 1
open('cnt22.py', 'w').write(s.replace(a, b))
