import re
s = open('rk_test.py').read()
new_builder = '''
def build_xi(rnd):
    """(Xi1) and (Xi2) exactly, and one-step perturbations of them"""
    o = list(range(M)); rnd.shuffle(o)
    which = rnd.choice([1, 2])
    exps = {3: rnd.choice([1, 1, 2]), 5: 1, 7: 1, 11: rnd.choice([1, 1, 2]), 13: rnd.choice([1, 1, 2])}
    pert = rnd.choice(['none', 'none', 'none', 'S3', 'move13single', 'movepair', 'swapT', 'none'])
    if which == 1:
        T = o[:10]; T2 = o[10:12]; S13 = o[12:]
        c13 = [T, T2] + [[i] for i in S13]
        c11 = [S13 + T2] + [[i] for i in T]
        S3 = sorted(T2)
        if pert == 'move13single': x = c11[0].pop(0); c11[rnd.randrange(1, 11)].append(x)
        if pert == 'movepair': c11[0].remove(T2[0]); c11[rnd.randrange(1, 11)].append(T2[0])
        if pert == 'swapT': x = c11[1].pop(); y = c11[0].pop(0); c11[1].append(y); c11[0].append(x)
        S11s = T
    else:
        T13 = o[:11]; S13 = o[11:]
        S3 = sorted(T13[:2])
        c13 = [T13] + [[i] for i in S13]
        c11 = [list(S13), list(S3)] + [[i] for i in T13[2:]]
        if pert == 'move13single': x = c11[0].pop(0); c11[rnd.randrange(1, 11)].append(x)
        if pert == 'movepair': c11[1].remove(S3[0]); c11[rnd.randrange(2, 11)].append(S3[0]); c11 = [c for c in c11 if c]
        if pert == 'swapT': x = c11[2].pop(); y = c11[0].pop(0); c11[2].append(y); c11[0].append(x)
        S11s = T13[2:]
    if pert == 'S3':
        S3 = sorted(rnd.sample(range(M), 2)) if rnd.random() < 0.5 else sorted([S3[0], rnd.choice([i for i in range(M) if i not in S3])])
    l13 = 2 if (exps[13] == 2 and rnd.random() < 0.5) else 1
    l11 = 2 if (exps[11] == 2 and rnd.random() < 0.5) else 1
    digs = {13: digits_from_classes(rnd, 13, exps[13], c13, l13), 11: digits_from_classes(rnd, 11, exps[11], c11, l11)}
    rest = [i for i in range(M) if i not in S3]
    w = rnd.random()
    def take(pool, k):
        pool = [i for i in pool if i not in S3]
        if len(pool) < k: return sorted(rnd.sample(rest, k))
        return sorted(rnd.sample(pool, k))
    if w < 0.3:
        S5 = take(S11s, 4); S7 = take([i for i in S13 if i not in S5], 6)
    elif w < 0.5:
        S5 = sorted(rnd.sample(list(S13) + list(S3), 4)); S7 = take([i for i in rest if i not in S5], 6)
    elif w < 0.8:
        rnd.shuffle(rest); S5 = sorted(rest[:4]); S7 = sorted(rest[4:10])
    else:
        S5 = sorted(rnd.sample(range(M), 4)); S7 = sorted(rnd.sample(range(M), 6))
    for p, S in ((3, S3), (5, S5), (7, S7)): digs[p] = single_digits(rnd, p, exps[p], S)
    if rnd.random() < 0.2:
        q = rnd.choice([17, 19, 23]); exps[q] = 1
        if q == 23: oo = list(range(M)); rnd.shuffle(oo); digs[q] = digits_from_classes(rnd, q, 1, [[i] for i in oo], 1)
        else: digs[q] = random_prime_digits(rnd, q, 1, S3, S5, S7)
    return digs, exps, 'xi%d:%s' % (which, pert)

def build_x(rnd):
    if rnd.random() < 0.35: return build_xi(rnd)
    return build_x_wide(rnd)

def build_x_wide(rnd):'''
assert s.count('\ndef build_x(rnd):') == 1
s = s.replace('\ndef build_x(rnd):', new_builder)
a = "jj = rnd.choice([0, 0, 1, 1, 1, 2, 2, 3, 4, 5])"; assert s.count(a) == 1
s = s.replace(a, "jj = rnd.choice([0, 0, 0, 1, 1, 1, 1, 1, 2, 2, 3, 4, 5])")
a = "hh = rnd.choice([0, 0, 1, 1, 2, 3, 4, 5]); hh = min(hh, k)"; assert s.count(a) == 1
s = s.replace(a, "hh = rnd.choice([0, 0, 0, 1, 1, 1, 1, 2, 2, 3, 4, 5]); hh = min(hh, k)")
a = "fromY = rnd.sample(Y, jj) if rnd.random() < 0.6 else"; assert s.count(a) == 1
s = s.replace(a, "fromY = rnd.sample(S7, jj) if rnd.random() < 0.7 else")
a = "if rnd.random() < 0.35 and k - hh >= 2: got += S3"; assert s.count(a) == 1
s = s.replace(a, "if rnd.random() < 0.25 and k - hh >= 2: got += S3")
open('rk_test.py', 'w').write(s)
print('edited')
