# Referee: families of multisets of the row (10,6,6), counted WHOLE on Z_467775 = Z_(3^5*5^2*7*11) (Remark B's residues modulo 3^5,
# so the 3-trees of the three classes are those of Remark B), every assertion of rowlib.pieces on each
# (the cover; E = 103230; Lemma S1066 (a), (b), (c); 11054; III° <= 17104; at most 131388 outside sum 0).
# families: odd (unions two full groups of odd sizes at 25), n7x (unions with N_7x), six4 (one full group (6,4,4,4,4) at 5, random vectors),
#           six4n (the same, one union not large by force), mix (random structure at 25)
# usage: rowfam.py SEED SECONDS
import sys, time, random
import numpy as np
from rowlib import *
seed = int(sys.argv[1]); secs = float(sys.argv[2]); random.seed(seed)
pos = [33129, 106602, 165678, 226776, 291305, 308225, 312910, 398770, 410515, 423425, 463704]
B0 = [b for b in pos for _ in range(2)]; n = 467775
j0, cls = split3(B0, n)
order = cls[0] + cls[1] + cls[2]
R243 = [B0[i] % 243 for i in order]       # ten of X, six of Y, six of Z
MODS = [243, 25, 7, 11]
def crt(res):
    x = 0
    for r, q in zip(res, MODS):
        mm = n // q
        x = (x + r * mm * pow(mm, -1, q)) % n
    return x
def spread(vec, lift=False):
    out = []
    for c, k in enumerate(vec): out += [c] * k
    random.shuffle(out)
    return out
def r7_pool():
    k = random.choice(['zero', 'few', 'n7x', '4444222', 'yz'])
    if k == 'zero': return [0] * 22
    if k == 'few':
        pool = [random.randrange(7) for _ in range(random.choice([2, 3, 7]))]
        return [random.choice(pool) for _ in range(22)]
    if k == 'n7x': return [0] * 10 + [1, 2, 3, 4, 5, 6] + [1, 2, 3, 4, 5, 6]
    if k == 'yz':
        y = [random.randrange(7) for _ in range(6)]
        return [random.randrange(2) for _ in range(10)] + y + y
    v = spread([4, 4, 4, 4, 2, 2, 2]); return v
def r11_pool():
    k = random.choice(['zero', 'zero', 'few', 'pairs'])
    if k == 'zero': return [0] * 22
    if k == 'few':
        pool = [random.randrange(11) for _ in range(random.choice([2, 3, 11]))]
        return [random.choice(pool) for _ in range(22)]
    v = [i // 2 for i in range(22)]; random.shuffle(v); return v
def comp(total, parts):
    # random composition with all parts possible zero
    v = [0] * parts
    for _ in range(total): v[random.randrange(parts)] += 1
    return v
def family(name):
    if name == 'odd':
        r25 = [0, 5, 10, 15, 20, 1, 6, 11, 16, 21] + [0] * 12
        if random.random() < .6:      # move one or two elements
            for _ in range(random.choice([1, 2])):
                i = random.randrange(22); r25[i] = random.choice([0, 5, 10, 15, 20, 1, 6, 11, 16, 21])
    elif name == 'n7x':
        r25 = [1] * 7 + [2, 3, 4] + [0] * 12
        r7 = [0] * 10 + [1, 2, 3, 4, 5, 6] + [1, 2, 3, 4, 5, 6]
        if random.random() < .5:
            i = random.randrange(22); r7[i] = random.randrange(7)
        return r25, r7, r11_pool()
    elif name in ('six4', 'six4n'):
        while True:
            s = [6, 4, 4, 4, 4]; random.shuffle(s)
            slots = []
            for c, k in enumerate(s): slots += [c] * k
            random.shuffle(slots)
            r25 = slots[:]          # first ten: X, then Y, then Z
            if random.random() < .5: r25 = sorted(slots[:10]) + slots[10:]
            break
        r25 = [c + 5 * random.randrange(5) if random.random() < .15 else c for c in r25]
    else:
        pool = [random.randrange(25) for _ in range(random.choice([3, 5, 6, 8]))]
        r25 = [random.choice(pool) for _ in range(22)]
    return r25, r7_pool(), r11_pool()
t0 = time.time(); cnt = {}; rec = {}
names = ['odd', 'n7x', 'six4', 'six4n', 'mix']
k = 0
while time.time() - t0 < secs:
    name = names[k % len(names)]; k += 1
    r25, r7, r11 = family(name)
    B = [crt([R243[t], r25[t], r7[t], r11[t]]) for t in range(22)]
    o = pieces(B, n)
    cnt[name] = cnt.get(name, 0) + 1
    both = o['lXY'] and o['lXZ']
    for key, val in (("outside sum 0", o['outside']), ("III°", o['IIIo']), ("N'", o['Np']),
                     ("S' both large" if both else "S' not both large", o['Sp']),
                     ("S'+N' both large" if both else "S'+N' not both large", o['Sp'] + o['Np']),
                     ("n of a union that is not large", max([o[a] for a, l in (('nXY', 'lXY'), ('nXZ', 'lXZ')) if not o[l]] + [-1])),
                     ("S_Y u D or S_Z u D", max(o['SY'], o['SZ']) + o['D']), ("n_YZ", o['nYZ'])):
        if val > rec.get((name, key), -1): rec[(name, key)] = val
        if val > rec.get(('all', key), (-1,))[0] if isinstance(rec.get(('all', key)), tuple) else True:
            if val > (rec.get(('all', key)) or (-1, None))[0]: rec[('all', key)] = (val, sorted(B))
print("seed %d: multisets of the row counted whole on Z_%d, by family: %s (%.0f s); no assertion failed" % (seed, n, cnt, time.time() - t0))
for name in names:
    print(name, ":", "; ".join("%s %d" % (key, rec[(nm, key)]) for (nm, key) in sorted(rec) if nm == name))
for (nm, key) in sorted(rec):
    if nm == 'all': print("largest", key, ":", rec[(nm, key)][0], rec[(nm, key)][1])
