s = open('ta_run.py').read()
old = """    mode = rng.randrange(4)
"""
new = """    mode = rng.choice([0, 1, 2, 3, 4, 4, 4, 4])
"""
assert old in s
s = s.replace(old, new)
old = """        elif mode == 2:
            base = rng.randrange(5)
"""
new = """        elif mode == 4:
            # a type for each class: one residue (often a common one); all different; a random composition
            ty = rng.random()
            if ty < 0.45:
                r5 += [big if rng.random() < 0.6 else rng.randrange(5)] * sz
            elif ty < 0.75 and sz <= 5:
                pool5 = [x for x in range(5) if x != big] + [big]
                r5 += pool5[:sz] if rng.random() < 0.7 else rng.sample(range(5), sz)
            else:
                k = rng.randrange(1, min(sz, 5) + 1)
                parts = [1] * k
                for _ in range(sz - k):
                    parts[rng.randrange(k)] += 1
                rs = rng.sample(range(5), k)
                for pz, rr in zip(parts, rs):
                    r5 += [rr] * pz
        elif mode == 2:
            base = rng.randrange(5)
"""
assert old in s
s = s.replace(old, new)
open('ta_run.py', 'w').write(s)
