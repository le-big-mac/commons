# adds the family 'plantedD' to count_r.py (multisets on Z_15, Z_45, Z_75 with a planted signing whose three class sums differ)
s = open('count_r.py', encoding='utf-8').read()
old = "def randomcase(rng, mrange):"
new = '''def plantedD(rng, mrange):
    # three classes with signed residue counts a, a - k, a - l modulo 5, k, l, k - l all different from 0
    while True:
        m = rng.randint(*mrange)
        a = [rng.choice([0, 0, 0, 1, -1, 2]) for _ in range(5)]
        k, l = rng.choice([(2, -2), (-2, 2), (2, 4), (4, 2), (-2, -4), (1, -1), (1, 2), (2, 1), (1, 3), (3, 1), (-1, 2)])
        vec = [a, [t - k for t in a], [t - l for t in a]]; rng.shuffle(vec)
        base = [sum(abs(t) for t in v) for v in vec]
        if sum(base) > m or (m - sum(base)) % 2: continue
        pairs = [0, 0, 0]
        for _ in range((m - sum(base)) // 2): pairs[rng.randrange(3)] += 1
        if min(base[i] + 2 * pairs[i] for i in range(3)) < 1: continue
        f = rng.choice([1, 1, 3, 5]); n = 15 * f; elems = []
        for t in range(3):
            resid = []
            for rr in range(5): resid += [rr] * abs(vec[t][rr])
            for _ in range(pairs[t]):
                rr = rng.randrange(5); resid += [rr, rr]
            for rr in resid:
                if f == 3: elems.append(crt([t + 3 * rng.randrange(3), rr], [9, 5], n))
                elif f == 5: elems.append(crt([t, rr + 5 * rng.randrange(2)], [3, 25], n))
                else: elems.append(crt([t, rr], [3, 5], n))
        return n, elems

def randomcase(rng, mrange):'''
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "            n, el = planted(rng, (lo, hi)) if fam == 'planted' else randomcase(rng, (lo, hi))"
new2 = "            n, el = planted(rng, (lo, hi)) if fam == 'planted' else plantedD(rng, (lo, hi)) if fam == 'plantedD' else randomcase(rng, (lo, hi))"
assert s.count(old2) == 1
s = s.replace(old2, new2)
s = s.replace("# usage: count_r.py FAMILY SEED NCASES     FAMILY in: planted, random, big", "# usage: count_r.py FAMILY SEED NCASES [MMIN MMAX]    FAMILY in: planted, plantedD, random, big")
open('count_r.py', 'w', encoding='utf-8').write(s)
print("patched")
