"""Arithmetic of the referee's 2.4 and of its two remarks, from the constants of this text and the fractions of quarter/one's table.out."""
from fractions import Fraction as Fr
F6 = lambda x: Fr(x, 10**6)
sig0, R1, L5, rec = F6(14671), F6(86204), F6(172351), Fr(9876481, 8388608)
k1 = L5 + Fr(1, 2) + sig0; base = sig0 + R1
print("threshold for b7:", float((rec - 1 - base) / (k1 / 2)))
print("line with b(7) = 15/64:", float(1 + base + Fr(15, 64) * k1 / 2), " with 905/4096:", float(1 + base + Fr(905, 4096) * k1 / 2), " with 7/32:", float(1 + base + Fr(7, 32) * k1 / 2))
for m, tbar, W, Wp in [(9, Fr(35, 256), Fr(13, 128), Fr(5, 64)), (11, Fr(63, 512), Fr(55, 512), Fr(21, 256)), (13, Fr(231, 2048), Fr(119, 1024), Fr(369, 4096)), (15, Fr(429, 4096), Fr(119, 1024), Fr(119, 1024))]:
    print("m =", m, " tbar + W =", tbar + W, float(tbar + W), "  b = tbar + W' =", tbar + Wp, float(tbar + Wp))
k1r = F6(163462) + Fr(1, 2) + sig0
print("with 0.163462 in place of Lambda5: lemma", float(k1r), " line", float(1 + base + Fr(905, 4096) * k1r / 2))
