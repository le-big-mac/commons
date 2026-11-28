"""job list of the fourth round: climbs inside shape (S11) from half-random starts, each visited decoration compared with what
the proof gives for its modulus (Proposition S modulus by modulus)."""
import random
from fam import singles, layer3
from kval import shape
rnd = random.Random(404)
out = []
for L, rmax, sec in ((105, 17, 50), (165, 17, 50), (315, 16, 50), (525, 16, 55), (1155, 16, 55)):
    m = L // (3 if L % 9 else 9)
    q3 = L // m
    e1, e2 = layer3(L, 1, 1)
    # start A: b_1 = b_2 modulo the part prime to 3, not 0 there; with one element in each nonzero class modulo 5
    x = (q3 * rnd.randrange(1, m)) % L
    A = [(e1 + x) % L, (e2 + x) % L] + singles(L, 5)
    assert shape(L, A)[0] == 'S11'
    out.append(f"{L} ; S11 ; {rmax} ; {sec} ; {rnd.randrange(10**6)} ; {','.join(map(str, A))}")
    # start B: the pair of 3 and six random multiples of 3
    B = [e1, e2] + [(3 * rnd.randrange(1, L // 3)) % L for _ in range(6)]
    B = [b for b in B if b]
    assert shape(L, B)[0] == 'S11'
    out.append(f"{L} ; S11 ; {rmax} ; {sec} ; {rnd.randrange(10**6)} ; {','.join(map(str, B))}")
print('\n'.join(out))
