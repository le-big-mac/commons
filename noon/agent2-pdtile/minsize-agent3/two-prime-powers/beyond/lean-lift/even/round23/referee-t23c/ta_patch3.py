s = open('ta_run.py').read()
old = """            if ty < 0.45:
                r5 += [big if rng.random() < 0.6 else rng.randrange(5)] * sz
            elif ty < 0.75 and sz <= 5:"""
new = """            if ty < 0.6:
                r5 += [big if rng.random() < 0.5 else rng.randrange(5)] * sz
            elif ty < 0.85 and sz <= 5:"""
assert old in s
open('ta_run.py', 'w').write(s.replace(old, new))
