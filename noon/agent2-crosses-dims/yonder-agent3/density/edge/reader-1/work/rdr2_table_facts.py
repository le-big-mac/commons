# Reader, second look: side facts of the table for width 5.
import json, sys
from fractions import Fraction as Fr
T = json.load(open(sys.argv[1]))
print("keys:", [k for k in T], " Wd", T.get("Wd"), " scale", T["scale"], " Lambda", T["Lambda"])
G = T["G"]; PHI = T["Phi"]
print("entries of G:", len(G), " entries of Phi:", len(PHI))
print("all whole:", all(type(v) is int for v in G.values()) and all(type(v) is int for v in PHI.values()))
print("G: least", min(G.values()), "largest", max(G.values()), "; Phi: least", min(PHI.values()), "largest", max(PHI.values()), " Phi(empty)", PHI.get("[]"))
ks = list(PHI)[:3] + list(PHI)[-2:]
for k in ks: print("  a key of Phi:", k, PHI[k])
cells = set()
for k in PHI:
    for c in json.loads(k): cells.add((c[0], c[2])); assert c[1] in (0, 1)
print("cells (x, z) met in the keys of Phi:", len(cells), sorted(cells))
S = T["scale"]
g = Fr(max(abs(v) for v in G.values()), S); rng = Fr(max(PHI.values()) - min(PHI.values()), S); lam = Fr(T["Lambda"], S)
W = T["Wd"] - 2
K = 8 * 504 + 4 * W * W * 189 + 8 * W * g
const = (-24 * lam + 12 * rng + 6 * K + 24 * 9 * 63) / 63
print("g", float(g), " Phi range", float(rng), " Lambda", lam, " K_face", float(K), " constant of 7|C| - mnh", float(const), " a seventh", float(const / 7))
print("allowed gap of Lemma 4: (6 K + 24*9*63)/63 =", float((6 * K + 24 * 9 * 63) / 63), "; an edge above Lambda a position: range/63 =", float(rng / 63))
print("coefficient of m+n+h in |C|:", lam * 4 / 63 / 7)
# Theorem 7 against Theorem 6
from math import ceil
x = Fr(228 - 159) / (Fr(4, 21) - Fr(4, 175)); print("Theorem 7 smaller when m+n+h >", x, "=", float(x))
