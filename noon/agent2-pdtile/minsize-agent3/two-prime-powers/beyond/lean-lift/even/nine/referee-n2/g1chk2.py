import sys; sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n2')
from mylib import *
E = E3tab(8); n = 0
for s in [(9-r, r) for r in range(1, 5)] + list(parts_exact(9, 3)):
    g = sum(PS(s[0], v)*PS(s[1], v)*PS(s[2], v) for v in range(-9, 10) if v != 0) if len(s) == 3 else Fr(0)
    pr = Fr(1); pc = Fr(1)
    for x in s: pr *= c(x)+E[x]; pc *= c(x)
    assert pc == 0 and g + pr == T3(s), s
    n += 1
print('first splits into two or three classes:', n, '; for each, g + prod(c+E3) = T3 and prod c = 0')
exc = [(a, b) for a in range(1, 8) for b in range(1, a+1) if a+b <= 8 and a in (3, 5) and b in (3, 5)]
print('two sizes from {3,5} with sum at most 8:', exc)
# E3 without the exception, to see which of E3(1..8) it changes
def E3noexc(M):
    Ex = {1: Fr(0), 2: Fr(0)}
    for m in range(3, M+1):
        best = Fr(0)
        for r1 in range(1, m//2+1):
            r0 = m-r1; best = max(best, c(r0)*Ex[r1] + c(r1)*Ex[r0] + Ex[r0]*Ex[r1])
        for r2 in range(1, m//3+1):
            for r1 in range(r2, (m-r2)//2+1): best = max(best, term3((m-r1-r2, r1, r2), Ex))
        Ex[m] = best
    return Ex
Ex = E3noexc(8)
print('E3(m) changed by leaving the exception out, m <= 8:', [(m, str(E[m]), str(Ex[m])) for m in range(1, 9) if E[m] != Ex[m]])
