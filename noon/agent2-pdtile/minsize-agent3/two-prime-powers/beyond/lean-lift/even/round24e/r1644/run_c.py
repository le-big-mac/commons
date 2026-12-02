"""Role R1644, test run (c): built multisets that can break single steps: a second level of 5 (five and five; a class
of ten as (2,2,2,2,2); a class of twelve as (4,2,2,2,2); a class of seven and a class of five in A; the class of eight
of (8,4,4,4,4) with a second level), a built family with signings of S' that are bad at 3*5*7 and at no smaller
divisor of that kind (placement (1,1,1,1,0) twice under (8,4,4,4,4)), and multisets that are not heavy.
Every statement is ASSERTED by cnt1644.analyse.
usage: run_c.py seed"""
import sys, random
import cnt1644, arith1644 as ar
seed = int(sys.argv[1]); rnd = random.Random(seed)
def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m; x += r * q * pow(q, -1, m)
    return x % n
X = [978, 3165, 3189, 3402, 3648, 5112, 5850, 8319]
C3 = [x % 243 for x in X for _ in (0, 1)]; C7 = [x % 7 for x in X for _ in (0, 1)]
Y3 = 3646 % 243; Z3 = 8021 % 243
def lift25(cls, pattern):
    """residues modulo 25 for a list of classes modulo 5; pattern: dict class -> list of second digits for its elements in order"""
    cnt = {}; out = []
    for t in cls:
        k = cnt.get(t, 0); cnt[t] = k + 1
        dig = pattern.get(t)
        out.append(t + 5 * (dig[k] if dig else 0))
    return out
ncase = 0
def run(name, n, mods, C, Y, Z):
    global ncase
    r = cnt1644.analyse(n, [crt(list(t), mods) for t in C], [crt(list(t), mods) for t in Y], [crt(list(t), mods) for t in Z], name)
    ncase += 1
    return r
def case25(name, s, y, z, digC, digY, digZ, seven='best', shuffle=False):
    """digC[t], digY[t], digZ[t]: second digits modulo 25 of the elements of C, Y, Z in the class t"""
    c = [st - yt - zt for st, yt, zt in zip(s, y, z)]
    c5 = [t for t in range(5) for _ in range(c[t])]
    if shuffle: rnd.shuffle(c5)
    y5 = [t for t in range(5) for _ in range(y[t])]; z5 = [t for t in range(5) for _ in range(z[t])]
    c25 = lift25(c5, digC); y25 = lift25(y5, digY); z25 = lift25(z5, digZ)
    if seven == 'best': c7, y7, z7 = C7, [6] * 4, [6] * 4
    else: c7 = [rnd.randrange(7) for _ in range(16)]; y7 = [rnd.randrange(7) for _ in range(4)]; z7 = [rnd.randrange(7) for _ in range(4)]
    return run(name, 243 * 25 * 7, [243, 25, 7], list(zip(C3, c25, c7)), list(zip([Y3] * 4, y25, y7)), list(zip([Z3] * 4, z25, z7)))
for seven in ('best', 'rand'):
    # D1: five and five under (6,6,4,4,4): A = B \ Z has five elements in each class of six, each (1^5) at the second level
    case25('D1a (6,6,4,4,4) five and five in A and in A\', 7:' + seven, (6,6,4,4,4), (1,1,2,0,0), (1,1,2,0,0), {0: [0,1,2,3], 1: [0,1,2,3]}, {0: [4], 1: [4]}, {0: [4], 1: [4]}, seven)
    case25('D1b (6,6,4,4,4) five and five in A, A\' heavy, 7:' + seven, (6,6,4,4,4), (0,0,0,2,2), (1,1,2,0,0), {0: [0,1,2,3,4], 1: [0,1,2,3,4]}, {}, {0: [0], 1: [0]}, seven)
    case25('D1c (6,6,4,4,4) five and five in A (C and Y), 7:' + seven, (6,6,4,4,4), (2,2,0,0,0), (1,1,2,0,0), {0: [0,1,2], 1: [0,1,2]}, {0: [3,4], 1: [3,4]}, {0: [0], 1: [0]}, seven)
    # D2: a class of ten as (2,2,2,2,2) under (10,4,4,4,2)
    case25('D2a (10,4,4,4,2) class of ten (2,2,2,2,2), z a class of four, y inside the ten, 7:' + seven, (10,4,4,4,2), (4,0,0,0,0), (0,4,0,0,0), {0: [0,0,1,1,2,2]}, {0: [3,3,4,4]}, {}, seven)
    case25('D2b (10,4,4,4,2) class of ten (2,2,2,2,2), y and z classes of four, 7:' + seven, (10,4,4,4,2), (0,0,4,0,0), (0,4,0,0,0), {0: [0,0,1,1,2,2,3,3,4,4]}, {}, {}, seven)
    case25('D2c (10,4,4,4,2) class of ten (2,2,2,2,2), both inside the ten, 7:' + seven, (10,4,4,4,2), (4,0,0,0,0), (4,0,0,0,0), {0: [0,0]}, {0: [1,1,2,2]}, {0: [3,3,4,4]}, seven)
    # D3: a class of twelve as (4,2,2,2,2) under (12,4,4,2,2)
    case25('D3a (12,4,4,2,2) class of twelve (4,2,2,2,2), z the two classes of two, y in the twelve, 7:' + seven, (12,4,4,2,2), (4,0,0,0,0), (0,0,0,2,2), {0: [0,0,0,0,1,1,2,2]}, {0: [3,3,4,4]}, {}, seven)
    case25('D3b (12,4,4,2,2) class of twelve (4,2,2,2,2), z the two classes of two, y a class of four, 7:' + seven, (12,4,4,2,2), (0,4,0,0,0), (0,0,0,2,2), {0: [0,0,0,0,1,1,2,2,3,3,4,4]}, {}, {}, seven)
    case25('D3c (12,4,4,2,2) class of twelve (4,2,2,2,2), both in the twelve, 7:' + seven, (12,4,4,2,2), (4,0,0,0,0), (4,0,0,0,0), {0: [1,1,2,2]}, {0: [0,0,0,0]}, {0: [3,3,4,4]}, seven)
    # D4: a class of seven (3,1,1,1,1) and a class of five (1^5) in A under (8,6,4,4,2)
    case25('D4a (8,6,4,4,2) A = (7,5,4,4,0), 7:' + seven, (8,6,4,4,2), (0,0,2,2,0), (1,1,0,0,2), {0: [0,0,0,1,2,3,4], 1: [0,1,2,3,4]}, {}, {0: [0], 1: [0]}, seven)
    case25('D4b (8,6,4,4,2) A = A\' = (7,5,4,4,0)-like, 7:' + seven, (8,6,4,4,2), (1,1,2,0,0), (1,1,0,0,2), {0: [0,0,0,1,2,3], 1: [0,1,2,3]}, {0: [4], 1: [4]}, {0: [4], 1: [4]}, seven)
    # D5: the class of eight of (8,4,4,4,4) with a second level
    case25('D5a (8,4,4,4,4) Y u Z the class of eight, (4,1,1,1,1) at the second level, 7:' + seven, (8,4,4,4,4), (4,0,0,0,0), (4,0,0,0,0), {}, {0: [0,1,2,3]}, {0: [4,0,0,0]}, seven)
    case25('D5b (8,4,4,4,4) Y u Z the class of eight, (2,2,2,1,1), 7:' + seven, (8,4,4,4,4), (4,0,0,0,0), (4,0,0,0,0), {}, {0: [0,0,1,1]}, {0: [2,2,3,4]}, seven)
    case25('D5c (8,4,4,4,4) Y u Z the class of eight, Y and Z constant and different at the second level, 7:' + seven, (8,4,4,4,4), (4,0,0,0,0), (4,0,0,0,0), {}, {0: [0,0,0,0]}, {0: [1,1,1,1]}, seven)
    case25('D5d (8,4,4,4,4) class of eight = 4 of C, 2 of Y, 2 of Z, (4,1,1,1,1), 7:' + seven, (8,4,4,4,4), (2,2,0,0,0), (2,0,2,0,0), {0: [0,1,2,3]}, {0: [4,0]}, {0: [0,0]}, seven)
    case25('D5e (8,4,4,4,4) y = z = (1,1,1,1,0), class of eight (3,1,1,1,1)+1, 7:' + seven, (8,4,4,4,4), (1,1,1,1,0), (1,1,1,1,0), {0: [0,0,0,1,2,3]}, {0: [4]}, {0: [4]}, seven)
# X: signings of S' bad at 3*5*7 with A full of both parities, under (8,4,4,4,4), y = z = (1,1,1,1,0)
c5 = [0]*6 + [1]*2 + [2]*2 + [3]*2 + [4]*4; c7 = [4,5,0,0,1,1] + [4,5] + [4,5] + [4,5] + [0,1,2,3]
y5 = [0,1,2,3]; y7 = [6,6,6,6]; z5 = [0,1,2,3]; z7 = [6,6,6,6]
r = run('X1 (8,4,4,4,4) y = z = (1,1,1,1,0), the family at 3*5*7', 8505, [243, 5, 7], list(zip(C3, c5, c7)), list(zip([Y3]*4, y5, y7)), list(zip([Z3]*4, z5, z7)))
r = run('X2 the same with random 3-parts above 3', 8505, [243, 5, 7], [(3 * rnd.randrange(81), b, d) for b, d in zip(c5, c7)], [(1 + 3 * rnd.randrange(81), b, d) for b, d in zip(y5, y7)], [(2 + 3 * rnd.randrange(81), b, d) for b, d in zip(z5, z7)])
# NH: multisets that are not heavy
for k in range(4):
    run('NH random %d on Z_945' % k, 945, [27, 5, 7], [(3 * rnd.randrange(9), rnd.randrange(5), rnd.randrange(7)) for _ in range(16)], [(1 + 3 * rnd.randrange(9), rnd.randrange(5), rnd.randrange(7)) for _ in range(4)], [(2 + 3 * rnd.randrange(9), rnd.randrange(5), rnd.randrange(7)) for _ in range(4)])
# ((6,4,4,4,4); 2) at the second level of 5: twenty-two elements in one class modulo 5 with classes (6,4,4,4,4) modulo 25, two outside
c25 = [0]*2 + [5]*4 + [10]*4 + [15]*4 + [1]*2; y25 = [0]*4; z25 = [20]*4
run('NH ((6,4,4,4,4); 2) at 25, the two others in C', 243 * 25 * 7, [243, 25, 7], list(zip(C3, c25, C7)), list(zip([Y3]*4, y25, [6]*4)), list(zip([Z3]*4, z25, [6]*4)))
c25 = [0]*6 + [5]*4 + [10]*4 + [15]*2; y25 = [15, 15, 1, 1]; z25 = [20]*4
run('NH ((6,4,4,4,4); 2) at 25, the two others in Y', 243 * 25 * 7, [243, 25, 7], list(zip(C3, c25, C7)), list(zip([Y3]*4, y25, [6]*4)), list(zip([Z3]*4, z25, [6]*4)))
for sizes in ((7,5,4,4,4), (5,5,5,5,4), (9,4,4,4,3), (8,4,4,4,3)):
    cls = [t for t in range(len(sizes)) for _ in range(sizes[t])]
    if len(cls) < 24: cls = cls + [rnd.randrange(5) for _ in range(24 - len(cls))]
    rnd.shuffle(cls)
    run('NH classes %s modulo 5' % str(sizes).replace(' ', ''), 8505, [243, 5, 7], list(zip(C3, cls[:16], C7)), list(zip([Y3]*4, cls[16:20], [6]*4)), list(zip([Z3]*4, cls[20:], [6]*4)))
print('run (c), seed %d: %d multisets, every assertion passed' % (seed, ncase))
