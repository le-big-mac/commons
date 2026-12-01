# Referee's generators of multisets of twenty-two elements with structure at every prime power of the modulus.
import rcount as rc
import rcheck as ck

NAMED = {
    5: [(6,4,4,4,4), (6,6,4,4,2), (8,4,4,4,2), (6,6,6,2,2), (8,6,4,2,2), (10,4,4,2,2), (12,4,2,2,2), (10,6,2,2,2),
        (8,8,2,2,2), (14,2,2,2,2), (18,1,1,1,1), (20,2), (12,10), (10,10,2), (16,2,2,2), (18,4), (18,2,2), (22,), (9,5,5,3), (9,7,3,3), (7,5,5,5), (13,3,3,3)],
    7: [(4,4,4,4,2,2,2), (6,4,4,2,2,2,2), (6,6,2,2,2,2,2), (8,4,2,2,2,2,2), (10,2,2,2,2,2,2), (7,5,2,2,2,2,2), (16,1,1,1,1,1,1),
        (13,4,1,1,1,1,1), (4,3,3,3,3,3,3), (5,5,4,2,2,2,2), (22,), (20,2), (14,8), (11,4,3,1,1,1,1), (14,3,1,1,1,1,1), (9,8,1,1,1,1,1)],
    11: [(2,)*11, (12,)+(1,)*10, (7,6)+(1,)*9, (11,11), (22,), (10,3)+(1,)*9, (6,5,3)+(1,)*8, (8,5)+(1,)*9, (6,3,3,3)+(1,)*7, (8,3,3)+(1,)*8, (9,4)+(1,)*9],
    13: [(10,)+(1,)*12, (6,5)+(1,)*11, (8,3)+(1,)*11, (6,3,3)+(1,)*10, (22,), (7,4)+(1,)*11],
    17: [(6,)+(1,)*16, (22,), (4,3)+(1,)*15],
    19: [(4,)+(1,)*18, (22,)],
}

def rand_sizes(p, s, rnd, named_prob=0.5):
    if s == 22 and p in NAMED and rnd.random() < named_prob:
        return list(rnd.choice(NAMED[p]))
    if s == 1:
        return [1]
    for _ in range(50):
        kind = rnd.choice(['whole', 'big', 'two_big', 'three_big', 'even_full', 'odd_full', 'few', 'few_even', 'random'])
        if kind == 'whole':
            return [s]
        if kind == 'big' and s >= p:
            out = [s - p + 1] + [1] * (p - 1)
            return out
        if kind == 'two_big' and s >= p + 2:
            a = rnd.randint(2, s - p)
            return [a, s - p + 2 - a] + [1] * (p - 2)
        if kind == 'three_big' and s >= p + 3 and p >= 3:
            rest = s - (p - 3)
            a = rnd.randint(2, rest - 4); b = rnd.randint(2, rest - a - 2)
            return [a, b, rest - a - b] + [1] * (p - 3)
        if kind == 'even_full' and s % 2 == 0 and s >= 2 * p:
            out = [2] * p
            for _ in range((s - 2 * p) // 2):
                out[rnd.randrange(p) if rnd.random() < 0.5 else rnd.randrange(min(p, 2))] += 2
            return out
        if kind == 'odd_full' and (s - p) % 2 == 0 and s >= p:
            out = [1] * p
            for _ in range((s - p) // 2):
                out[rnd.randrange(p) if rnd.random() < 0.5 else rnd.randrange(min(p, 3))] += 2
            return out
        if kind in ('few', 'few_even'):
            c = rnd.randint(2, min(4, p, s))
            if kind == 'few_even' and s % 2 == 0 and s >= 2 * c:
                out = [2] * c
                for _ in range((s - 2 * c) // 2):
                    out[rnd.randrange(c)] += 2
                return out
            out = [1] * c
            for _ in range(s - c):
                out[rnd.randrange(c)] += 1
            return out
        if kind == 'random':
            c = rnd.randint(1, min(p, s))
            out = [1] * c
            for _ in range(s - c):
                out[rnd.randrange(c)] += 1
            return out
    return [s]

def arrange(sizes, rnd):
    k = rnd.random()
    if k < 0.4:
        return sorted(sizes, reverse=True)
    if k < 0.8:
        return sorted(sizes)
    out = list(sizes); rnd.shuffle(out); return out

def gen_prime(p, k, rnd, orders, fixed=None, named_prob=0.5):
    """residues modulo p^k of the 22 elements"""
    m = 22
    order = rnd.choice(orders)
    if fixed is not None:
        sizes = list(fixed); order = orders[0]
    else:
        sizes = arrange(rand_sizes(p, m, rnd, named_prob), rnd)
    res = ck.by_sizes(sizes, order, p, rnd)
    pk = p
    for lev in range(2, k + 1):
        classes = {}
        for t in order:
            classes.setdefault(res[t], []).append(t)
        big = max(classes.values(), key=len)
        new = list(res)
        for cl in classes.values():
            if cl is big or rnd.random() < 0.5:
                if rnd.random() < 0.3:
                    rnd.shuffle(cl)
                sz = arrange(rand_sizes(p, len(cl), rnd, named_prob), rnd)
                sub = ck.by_sizes(sz, list(range(len(cl))), p, rnd)
                for j, t in enumerate(cl):
                    new[t] = res[t] + pk * sub[j]
            else:
                lab = rnd.randrange(p)
                for t in cl:
                    new[t] = res[t] + pk * lab
        res = new
        pk *= p
    return res

def gen(n, rnd, fixed=None, named_prob=0.5):
    fixed = fixed or {}
    ident = list(range(22))
    p1 = ident[:]; rnd.shuffle(p1)
    orders = [ident, ident, ident[::-1], p1]
    res = {}
    for p, k in rc.factorize(n).items():
        res[p ** k] = gen_prime(p, k, rnd, orders, fixed.get(p), named_prob)
    return res

def move(res, rnd, frozen=()):
    """one move: one element (or two) gets, modulo one prime power, the residue of another element or a random one"""
    qs = [q for q in res if q not in frozen]
    q = rnd.choice(qs)
    new = dict(res); rs = list(res[q]); new[q] = rs
    for _ in range(rnd.choice([1, 1, 2])):
        t = rnd.randrange(22)
        if rnd.random() < 0.7:
            rs[t] = rs[rnd.randrange(22)]
        else:
            rs[t] = rnd.randrange(q)
    return new
