"""R1084: variants of the planner's best multiset of the row (10,8,4) on Z_8505: the same residues modulo 35, the levels
of the 3-tree changed.  Counted exactly by the planner's pieces22.analyse (counter exactn.py)."""
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round22/plan')
import pieces22

def crt(r243, r35):
    for x in range(r243, 8505, 243):
        if x % 35 == r35: return x

def build(jX, j6, jY, six=(10, 18, 15), P=12, P2=21, four=(13, 16), yp=(12, 29), z=(9, 20), j4=None, jZ=None):
    """X = 0 mod 3: split (6,2,2) at level jX, its six (2,2,2) at level j6; Y = 1 mod 3: (4,2,2) at level jY,
    its four (2,2) at level j4 (None: equal modulo 243); Z = 2 mod 3 (jZ: (2,2) at that level)."""
    res = []
    a = 3 ** (jX - 1); b = 3 ** (j6 - 1)
    for t, r in enumerate(six): res.append(crt((t * b) % 243, r))
    res.append(crt(a % 243, P)); res.append(crt((2 * a) % 243, P2))
    c = 3 ** (jY - 1)
    for t, r in enumerate(four):
        res.append(crt((1 + (t * 3 ** (j4 - 1) if j4 else 0)) % 243, r))
    res.append(crt((1 + c) % 243, yp[0])); res.append(crt((1 + 2 * c) % 243, yp[1]))
    for t, r in enumerate(z):
        res.append(crt((2 + (t * 3 ** (jZ - 1) if jZ else 0)) % 243, r))
    return res

if __name__ == '__main__':
    for name, kw in [('planner order jX=2 < j6=3 < jY=5', dict(jX=2, j6=3, jY=5)),
                     ('jX=2 < jY=3 < j6=4', dict(jX=2, j6=4, jY=3)),
                     ('jX=2 < jY=3 < j6=5', dict(jX=2, j6=5, jY=3)),
                     ('jY=2 < jX=3 < j6=4', dict(jX=3, j6=4, jY=2)),
                     ('jY=2 = jX=2 < j6=3', dict(jX=2, j6=3, jY=2)),
                     ('jX=2 < jY=3 = j6=3', dict(jX=2, j6=3, jY=3))]:
        P = build(**kw)
        print('==', name, sorted(P), flush=True)
        pieces22.analyse(8505, sorted(P + P))
