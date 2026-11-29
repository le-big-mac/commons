# Referee's generator of multisets of nine elements with chosen trees, on Z_(3^a 5^b 7^c [* 11 or 13]).
import sys; sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n2')
from mylib import *

def split_full(rng, g, p, heavy):
    g = g[:]; rng.shuffle(g); digs = list(range(p)); rng.shuffle(digs)
    out = {e: digs[t] for t, e in enumerate(g[:p])}
    rest = g[p:]
    if heavy: 
        d0 = rng.choice(digs)
        for e in rest: out[e] = d0 if rng.random() < 0.85 else rng.choice(digs)
    else:
        for e in rest: out[e] = rng.choice(digs)
    return out

def tree(rng, p, a, m=9, pfull=0.6, directed=None):
    """digits of m elements at levels 1..a of p; directed = (level, sizes) forces: one class before that level and the
    given class sizes at it (sizes may have fewer than p parts)."""
    dig = [[0]*a for _ in range(m)]
    groups = [list(range(m))]
    for i in range(1, a+1):
        new = []
        for g in groups:
            if directed and i < directed[0]:
                d0 = rng.randrange(p); asg = {e: d0 for e in g}
            elif directed and i == directed[0]:
                gg = g[:]; rng.shuffle(gg); digs = list(range(p)); rng.shuffle(digs); asg = {}; pos = 0
                for t, sz in enumerate(directed[1]):
                    for e in gg[pos:pos+sz]: asg[e] = digs[t]
                    pos += sz
            else:
                r = rng.random()
                if len(g) >= p and r < pfull: asg = split_full(rng, g, p, rng.random() < 0.6)
                elif r < pfull + 0.15 or len(g) == 1:
                    d0 = rng.randrange(p); asg = {e: d0 for e in g}
                elif r < pfull + 0.3:       # peel one or two elements off
                    gg = g[:]; rng.shuffle(gg); kk = rng.choice((1, 1, 2)); d0, d1 = rng.sample(range(p), 2)
                    asg = {e: (d1 if t < kk else d0) for t, e in enumerate(gg)}
                    if rng.random() < 0.3 and kk == 2 and p > 2:
                        d2 = rng.choice([x for x in range(p) if x not in (d0, d1)]); asg[gg[1]] = d2
                else:
                    kk = rng.randint(2, min(p, len(g))); digs = rng.sample(range(p), kk)
                    asg = {e: rng.choice(digs) for e in g}
            sub = defaultdict(list)
            for e in g: dig[e][i-1] = asg[e]; sub[asg[e]].append(e)
            new.extend(sub.values())
        groups = new
    return [sum(dg[t]*p**t for t in range(a)) for dg in dig]

def crt_list(parts):
    """parts: list of (residues list, modulus); returns the list of integers modulo the product, and the product"""
    n = 1
    for _, q in parts: n *= q
    m = len(parts[0][0]); out = [0]*m
    for res, q in parts:
        Mq = n//q; inv = pow(Mq, -1, q)
        for e in range(m): out[e] = (out[e] + res[e]*Mq*inv) % n
    return out, n

MODS = [(1,1,1),(2,1,1),(1,2,1),(1,1,2),(3,1,1),(2,2,1),(2,1,2),(1,3,1),(4,1,1),(1,2,2),(3,2,1),(3,1,2),(2,2,2),
        (2,1,0),(3,1,0),(2,2,0),(3,2,0),(4,1,0),(1,2,0),(4,2,0),(2,0,1),(3,0,1),(2,0,2),(1,0,2),(3,0,0),(4,0,0),(5,0,0),(1,3,0),(2,3,0)]
def pick_mod(rng, cap):
    while True:
        a, b, cc = rng.choice(MODS)
        n = 3**a*5**b*7**cc
        if n <= cap and rng.random() < min(1.0, 400.0/n + 0.08): return a, b, cc

def gen(rng, cap=12000):
    a, b, cc = pick_mod(rng, cap)
    kind = rng.random()
    parts = []
    if kind < 0.45:      # the heavy pair, first split and first live level of 5 at random levels
        i0 = rng.randint(1, a); parts.append((tree(rng, 3, a, directed=(i0, (7, 1, 1))), 3**a))
        if b:
            j = rng.randint(1, b); parts.append((tree(rng, 5, b, directed=(j, (5, 1, 1, 1, 1))), 5**b))
        if cc:
            r = rng.random()
            if r < 0.3: k = rng.randint(1, cc); parts.append((tree(rng, 7, cc, directed=(k, (3, 1, 1, 1, 1, 1, 1))), 7**cc))
            elif r < 0.45: k = rng.randint(1, cc); parts.append((tree(rng, 7, cc, directed=(k, (2, 2, 1, 1, 1, 1, 1))), 7**cc))
            elif r < 0.75 and cc >= 2:
                sz = rng.choice(((7, 2), (7, 1, 1), (8, 1)))
                parts.append((tree(rng, 7, cc, pfull=0.95, directed=(1, sz)), 7**cc))
            else: parts.append((tree(rng, 7, cc, pfull=0.7), 7**cc))
        tag = 'heavy'
    elif kind < 0.7:     # a directed first split of 3 of any kind, 5 and 7 mostly full
        i0 = rng.randint(1, a)
        s = rng.choice([(8,1),(7,2),(6,3),(5,4),(7,1,1),(6,2,1),(5,3,1),(5,2,2),(4,4,1),(4,3,2),(3,3,3),(3,3,3),(6,3),(5,2,2)])
        parts.append((tree(rng, 3, a, directed=(i0, s)), 3**a))
        if b: parts.append((tree(rng, 5, b, pfull=0.85), 5**b))
        if cc: parts.append((tree(rng, 7, cc, pfull=0.85), 7**cc))
        tag = 'split'
    else:
        parts.append((tree(rng, 3, a), 3**a))
        if b: parts.append((tree(rng, 5, b), 5**b))
        if cc: parts.append((tree(rng, 7, cc), 7**cc))
        tag = 'random'
    if rng.random() < 0.04 and 3**a*5**b*7**cc <= 400:
        q = rng.choice((11, 13)); parts.append(([rng.randrange(q) for _ in range(9)], q)); tag += '+%d' % q
    B, n = crt_list(parts)
    return B, n, tag
