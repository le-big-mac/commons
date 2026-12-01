import re
s = open('ta_run.py').read()
old = """        specs[7] = (s7, order_with(rng, 22, 0) if rng.random() < 0.6 else None)
        if rng.random() < 0.5:
            # S_5 inside one class of 7: put four neighbours of the order at 7 as S_5
            o7 = specs[7][1]
            if o7 is not None:
                st = rng.choice([0, 1, 5, 12])
                s5 = o7[st:st + 4]
"""
new = """        specs[7] = (s7, order_with(rng, 22, rng.choice([0, 0, 0, 22, rng.randrange(23)])) if rng.random() < 0.8 else None)
        if rng.random() < 0.6:
            # S_5 inside one class of 7: put four neighbours of the order at 7 as S_5
            o7 = specs[7][1]
            if o7 is not None:
                st = rng.randrange(0, 20)
                s5 = o7[st:st + 4]
"""
assert old in s
s = s.replace(old, new)
old2 = """if __name__ == '__main__':"""
new2 = '''def fam_g(rng, count):
    """Rule R7' under stress: a full group of 7 without a single element at level 1, the residues modulo 5
    (or 25) chosen class by class, mostly equal, so that the pairs of subclasses have signings bad at powers of 5"""
    from ta_lib import crt
    shapes = [[5, 3, 3, 3, 3, 3, 3], [4, 4, 3, 3, 3, 3, 3], [5, 3, 3, 3, 3, 3, 3], [4, 4, 3, 3, 3, 3, 3], [11, 2, 2, 2, 2, 2, 2],
              [5, 4, 4, 4, 2, 2, 2], [4, 4, 4, 4, 3, 2, 2], [6, 5, 4, 2, 2, 2, 2], [7, 4, 4, 2, 2, 2, 2], [8, 5, 2, 2, 2, 2, 2],
              [9, 4, 2, 2, 2, 2, 2], [7, 6, 2, 2, 2, 2, 2], [6, 6, 3, 2, 2, 2, 2], [5, 5, 5, 2, 2, 2, 2], [10, 3, 2, 2, 2, 2, 2],
              [5, 5, 3, 3, 3, 2, 2], [6, 4, 4, 3, 2, 2, 2], [9, 3, 3, 2, 2, 2, 2], [7, 5, 3, 2, 2, 2, 2], [4, 4, 4, 3, 3, 3, 2]]
    sh = rng.choice(shapes)
    a5 = 1 if rng.random() < 0.85 else 2
    n = 7 * 5 ** a5
    r7 = []
    digs = rng.sample(range(7), 7)
    for sz, dg in zip(sh, digs):
        r7 += [dg] * sz
    mode = rng.randrange(4)
    r5 = []
    q = rng.choice([0.5, 0.7, 0.85])
    pair = (rng.randrange(5), rng.randrange(5))
    big = rng.randrange(5)
    for sz in sh:
        if mode == 0:
            r5 += [big if rng.random() < q else rng.randrange(5) for _ in range(sz)]
        elif mode == 1:
            if sz == 2:
                r5 += list(pair) if rng.random() < 0.9 else [rng.randrange(5), rng.randrange(5)]
            else:
                # the other residues once each, the rest in one class
                others = [x for x in range(5) if x not in pair]
                k = rng.choice([0, len(others), len(others), rng.randrange(0, 4)])
                k = min(k, sz - 1)
                cl = rng.sample(range(5), k) if rng.random() < 0.3 else (others + list(pair))[:k]
                r5 += cl + [rng.choice(others) if rng.random() < 0.7 else rng.randrange(5)] * (sz - k)
        elif mode == 2:
            base = rng.randrange(5)
            k = rng.choice([0, 0, 1, 2, 4])
            k = min(k, sz - 1)
            r5 += [rng.randrange(5) for _ in range(k)] + [base] * (sz - k)
        else:
            base = big
            k = min(rng.choice([0, 1, 1, 2, 3, 4]), sz)
            r5 += rng.sample([x for x in range(5) if x != base], k) + [base] * (sz - k)
    if a5 == 2:
        r5 = [x + 5 * (rng.randrange(5) if rng.random() < 0.3 else 0) for x in r5]
    B = [crt([r7[j], r5[j]], [7, 5 ** a5]) for j in range(23)]
    analyse(B, n, "g: Rule R7' under stress")


if __name__ == '__main__':'''
assert old2 in s
s = s.replace(old2, new2)
s = s.replace("{'a': fam_a, 'b': fam_b, 'c': fam_c, 'd': fam_d, 'e': fam_e, 'f': fam_f}", "{'a': fam_a, 'b': fam_b, 'c': fam_c, 'd': fam_d, 'e': fam_e, 'f': fam_f, 'g': fam_g}")
open('ta_run.py', 'w').write(s)
