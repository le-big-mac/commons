# Reader: side facts of the table (ranges; is G the same when the three places are read backwards?)
import json, sys
T = json.load(open(sys.argv[1]))
G = {tuple(sorted(tuple(c) for c in json.loads(k))): v for k, v in T["G"].items()}
PHI = {tuple(sorted(tuple(c) for c in json.loads(k))): v for k, v in T["Phi"].items()}
print("G: least", min(G.values()), "largest", max(G.values()), " odd entries", sum(1 for v in G.values() if v % 2), "of", len(G), " zero entries", sum(1 for v in G.values() if v == 0))
print("Phi: least", min(PHI.values()), "largest", max(PHI.values()), " odd entries", sum(1 for v in PHI.values() if v % 2), "of", len(PHI), " Phi(empty)", PHI[()])
nf = 0
for d, v in G.items():
    f = tuple(sorted((u, 2 - vv, z) for (u, vv, z) in d))
    if G[f] != v:
        nf += 1
print("parts d with G(d read backwards along the wall) != G(d):", nf)
# Phi under the exchange of the two faces (x <-> z) and under reading backwards (t -> 1 - t)
ns = sum(1 for s, v in PHI.items() if PHI[tuple(sorted((z, t, x) for (x, t, z) in s))] != v)
nb = sum(1 for s, v in PHI.items() if PHI[tuple(sorted((x, 1 - t, z) for (x, t, z) in s))] != v)
print("states with Phi(faces exchanged) != Phi:", ns, "; with Phi(read backwards) != Phi:", nb)
# the constant of the theorem from the largest entries
from fractions import Fraction as Fr
g = Fr(max(abs(v) for v in G.values()), T["scale"]); f = Fr(max(abs(v) for v in PHI.values()), T["scale"])
K = 8 * 504 + 16 * 189 + 16 * g
const = Fr(-21 * 24 + 24 * f + 6 * K + 24 * 9 * 63, 63)
print("g", g, "f", f, "K_face", K, " constant of 7|C| - mnh:", const, " a seventh of it:", const / 7, "=", float(const / 7))
print("(6 K_face + 24*9*63)/63 =", Fr(6 * K + 24 * 9 * 63, 63), float(Fr(6 * K + 24 * 9 * 63, 63)))
# with the range of Phi in place of 2f, and without the unused 756 a face
rng = Fr(max(PHI.values()) - min(PHI.values()), T["scale"])
const2 = Fr(-21 * 24 + 12 * rng + 6 * (K - 756) + 24 * 9 * 63, 63)
print("(aside) with max Phi - min Phi =", rng, "for 2f and K_face - 756:", const2, float(const2 / 7))
