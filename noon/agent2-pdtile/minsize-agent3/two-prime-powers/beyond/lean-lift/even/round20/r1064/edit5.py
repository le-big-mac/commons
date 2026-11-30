# one-off edit of t_pairs.py (target mode): the parts of X split at level 2 with probability 0.6, into parts that are
# equal elements or again split at level 3; a part of three is (1,1,1) at level 2 with probability 0.7.
t = open('t_pairs.py').read()
old = "    def sub(sz, K, l0):\n        return [3 ** (l0 - 1) * 0 + 3 * t for t in digits(rng, sz, K - 1, rng.random() < 0.6)]      # residues that are 0 modulo 3\n"
new = """    def sub(sz, K, l0):
        if sz == 1: return [0]
        if sz == 3 and rng.random() < 0.7: return [0, 3, 6]
        if rng.random() < 0.6:                          # a split at level 2 into two or three parts
            npart = rng.choice([2, 3, 3]) if sz >= 3 else 2
            cuts = sorted(rng.sample(range(1, sz), npart - 1)); parts = [b - a for a, b in zip([0] + cuts, cuts + [sz])]
            out = []
            for part, g in zip(parts, rng.sample(range(3), npart)):
                if part == 3 and rng.random() < 0.5: out += [3 * g + 9 * h for h in range(3)]
                elif part >= 2 and rng.random() < 0.3:
                    out += [3 * g + 9 * rng.randrange(3) for _ in range(part)]
                else: out += [3 * g] * part
            return out
        return [3 * t for t in digits(rng, sz, K - 1, rng.random() < 0.6)]      # residues that are 0 modulo 3
"""
assert t.count(old) == 1; t = t.replace(old, new)
old = "        ykind = rng.choice(['222', '222', '222', '411', '33']); lv = rng.randint(1, K - 1)       # the level at which Y splits\n"
new = "        ykind = rng.choice(['222', '222', '222', '411', '33']); lv = rng.choice([1, 2, 2, 2, 3, 3]) if K >= 4 else rng.randint(1, K - 1)       # the level at which Y splits\n"
assert t.count(old) == 1; t = t.replace(old, new)
open('t_pairs.py', 'w').write(t); print('edit made')
