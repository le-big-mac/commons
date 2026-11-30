s = open('tt.py').read()
old = """    if r in (3, 5, 7, 9): return [c0] + pr((r - 1) // 2)
"""
new = """    if r in (3, 5, 7, 9): return [c0] * r if rng.random() < .5 else [c0] + pr((r - 1) // 2)
"""
assert s.count(old) == 1; s = s.replace(old, new)
old = """    return [x for _ in range(R // 2) for x in [rng.randrange(7)] * 2] + [rng.randrange(7)] * (R % 2)
"""
new = """    if rng.random() < .5: return [rng.randrange(7)] * R
    return [x for _ in range(R // 2) for x in [rng.randrange(7)] * 2] + [rng.randrange(7)] * (R % 2)
"""
assert s.count(old) == 1; s = s.replace(old, new)
open('tt.py', 'w').write(s)
print("ok")
