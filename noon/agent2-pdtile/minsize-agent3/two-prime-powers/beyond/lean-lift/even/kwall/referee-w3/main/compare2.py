# the two tables printed in the text itself (selected rows of Proposition T; the twelve pairs of Theorem 2 (d)) against my numbers
import re
from fractions import Fraction as Fr
import mytable as T
txt = open('/home/agent3/lean/lift-check/even/kwall/w3/result.md').read().split('\n')
k = Fr(226173266, 10**9); kp = Fr(4, 3)*(Fr(1, 8) + T.U1s); U0 = Fr(18322498, 10**9)
cN = T.c(240); xN = T.XI309 + T.WT
def q(n): return (T.c(n), T.XB(n), T.xi(n)) if n != '>' else (cN, xN, T.XI309)
nsel = nd = 0; bad = []
for line in txt:
    m = re.match(r"\| \((>?\d+), (>?\d+)\) \|(.*)\|\s*$", line)
    if not m: continue
    a = int(m.group(1)) if m.group(1)[0] != '>' else '>'; b = int(m.group(2)) if m.group(2)[0] != '>' else '>'
    vals = [float(v) for v in m.group(3).split('|')]
    (c1, x1, xi1), (c2, x2, xi2) = q(a), q(b)
    if b == '>': t = cN if a == '>' else cN*(1 - c1)
    else: t = T.t1(a, b)
    g = x1*c2 + c1*x2 + x1*x2; ph = T.phi(t, c1, c2, xi1, xi2)
    if len(vals) == 8:      # t1 U c1c2 g Phi R(k*) P min
        U = T.U1s if (b != '>' and b <= 4) else T.U1
        R = t + U + c1*c2*k + g*(1 + k); Pv = ph + U + T.U2
        mine = [t, U, c1*c2, g, ph, R, Pv, min(R, Pv)]; nsel += 1
    else:                   # t1 c1c2 g_proved g_allowed R(kp) P
        R = t + U0 + c1*c2*kp + g*(1 + kp); Pv = ph + U0 + T.U2
        mine = [t, c1*c2, g, (kp*(1 - c1*c2) - t - U0)/(1 + kp), R, Pv]; nd += 1
    for u, v in zip(vals, mine):
        if abs(u - float(v)) > 1.01e-6: bad.append(((a, b), u, float(v)))
print("selected rows read:", nsel, " rows of Theorem 2 (d) read:", nd, " entries differing by more than 1e-6:", bad)
