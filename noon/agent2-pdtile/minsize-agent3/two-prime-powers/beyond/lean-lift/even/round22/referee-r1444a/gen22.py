# Referee's generator of multisets of twenty-two elements with first split (14,4,4) for row22chk.py.
# usage: gen22.py SEED COUNT SOURCE OUT     SOURCE: "t14" (T14's multiset on Z_945 and neighbours) or a json of zclimb.py
import sys, random, json
from zz14lib import *

seed = int(sys.argv[1]); count = int(sys.argv[2]); src = sys.argv[3]; out = sys.argv[4]
random.seed(seed)
T14M = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]

def crt_parts(x, n):
    return [(p ** a, x % (p ** a)) for p, a in sorted(factor(n).items())]

def from_parts(parts, n):
    x = 0
    for q, r in parts:
        m = n // q
        x += r * m * pow(m, -1, q)
    return x % n

def neighbour(C, n):
    C = list(C)
    vals = sorted(set(C))
    v = random.choice(vals)
    parts = crt_parts(v, n)
    i = random.randrange(len(parts))
    q, r = parts[i]
    if q % 3 == 0:
        r2 = (r % 3 + 3 * random.randrange(q // 3)) % q      # keep the class modulo 3
    else:
        o = random.choice(vals)
        r2 = o % q if random.random() < 0.6 else random.randrange(q)
    parts[i] = (q, r2)
    w = from_parts(parts, n)
    return [w if x == v else x for x in C]

def four(n3, cls, C3, kind):
    """a class of four elements of Z_{n3} congruent to cls modulo 3; C3 = the tripled class of fourteen"""
    m = n3 // 3
    def el(base):
        # an element congruent to cls mod 3 and to base modulo n3/3^k (the part prime to 3) ...
        k = v3(n3); n0 = n3 // 3 ** k
        r3 = cls + 3 * random.randrange(3 ** (k - 1))
        return from_parts([(3 ** k, r3)] + [(q, base % q) for q, _ in crt_parts(0, n0)], n3) if n0 > 1 else r3
    if kind == "equal":
        a = el(random.choice(C3 + [0, 0]))
        return [a] * 4
    if kind == "small":
        return [cls] * 4
    if kind == "pairs":
        a = el(random.choice(C3)); b = el(random.choice(C3))
        return [a, a, b, b]
    if kind == "pairs-near":
        a = el(random.choice(C3))
        k = v3(n3)
        b = (a + random.choice((1, 2)) * random.choice([n3 // p for p in factor(n3)])) % n3
        if b % 3 != cls:
            b = a
        return [a, a, b, b]
    return [el(random.choice(C3)) for _ in range(4)]

lines = []
if src == "t14":
    bases = [(945, T14M)]
else:
    J = json.load(open(src))
    bases = []
    for s, (z, n, B) in J["best"].items():
        if z > 0:
            bases.append((n, B))
tries = 0
while len(lines) < count and tries < 100 * count:
    tries += 1
    n, C = random.choice(bases)
    r = random.random()
    if r < 0.5:
        C = neighbour(C, n)
    elif r < 0.65:
        C = neighbour(neighbour(C, n), n)
    j0, sizes, cs = split3(C, n)
    # triple it: the class of fourteen lies in the class 0 modulo 3 of Z_{3n}
    n3 = 3 * n
    C3 = [3 * x % n3 for x in C]
    ky = random.choice(("equal", "small", "pairs", "pairs-near", "free", "equal", "small"))
    kz = random.choice(("equal", "small", "pairs", "pairs-near", "free", "equal", "small"))
    Y = four(n3, 1, C3, ky); Z = four(n3, 2, C3, kz)
    B = C3 + Y + Z
    if split3(B, n3)[1] != (14, 4, 4):
        continue
    lines.append("%d | %s | C of 3-split %s (%s, %s)" % (n3, " ".join(map(str, B)), sizes, ky, kz))
open(out, "w").write("\n".join(lines) + "\n")
print(len(lines), "multisets written to", out)
