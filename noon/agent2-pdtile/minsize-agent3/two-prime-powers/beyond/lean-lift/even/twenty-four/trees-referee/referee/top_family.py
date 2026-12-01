# Referee: for one size M and H levels, EVERY tree whose top parting is a given (a, b, c): the largest exact count outside
# "sum 0" bad at some level (tables of alltrees.py), against D(M) and, for a top parting into parts not all even, G(M).
# usage: top_family.py M H a,b,c [a,b,c ...]
import sys, re, time
from alltrees import gen, pair_stage, root_value
M = int(sys.argv[1]); H = int(sys.argv[2])
D = {}; G = {}
for line in open("own_numbers-52.out"):
    if line.startswith("DNUM"):
        D[int(line.split("m=")[1].split(":")[0])] = int(line.split("even parts, two or three ")[1].split(";")[0])
    mm = re.match(r"GTABLE x=(\d+): G=(\d+) ", line)
    if mm: G[int(mm.group(1))] = int(mm.group(2))
for arg in sys.argv[3:]:
    a, b, c = sorted((int(t) for t in arg.split(",")), reverse=True)
    assert a + b + c == M
    t0 = time.time()
    A = gen(a, H - 1); B = gen(b, H - 1); Cc = gen(c, H - 1)
    best = 0; n = 0
    for i, (T1, f1) in enumerate(A):
        for j, (T2, f2) in enumerate(B):
            if a == b and j < i: continue
            Gp = pair_stage(T1, T2)
            for k, (T3, f3) in enumerate(Cc):
                if b == c and k < j: continue
                v = root_value(Gp, T3); n += 1
                if v > best: best = v
    mixed = (a % 2 or b % 2 or c % 2)
    print(f"TOPFAMILY m={M} levels<={H}, top parting ({a}, {b}, {c}): every tree below it ({n} triples of subtree tables); largest count outside sum 0: {best}; D(m) = {D[M]}: "
          f"{'equal' if best == D[M] else ('MORE' if best > D[M] else 'less')}" + (f"; G(m) = {G[M]}, half of it {G[M] // 2}" if mixed else "") + f"; seconds {time.time() - t0:.0f}", flush=True)
