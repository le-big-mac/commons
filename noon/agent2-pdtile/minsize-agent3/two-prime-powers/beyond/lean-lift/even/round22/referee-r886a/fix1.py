import io
s = open('reftrip.py').read()
old = """        half = gen3(m // 2, k, rng) if rng.random() < 0.3 else None
        if half is not None:
            return half + half
"""
new = """        if rng.random() < 0.3:
            half = tails3(m // 2, k, rng.randrange(0, k), rng)
            return half + half
"""
assert s.count(old) == 1
open('reftrip.py', 'w').write(s.replace(old, new))
print("fixed")
