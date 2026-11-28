# Prints the rows of the table of a(u), 0 <= u <= 40, for the LaTeX array (four column pairs).
import sys
sys.path.insert(0, '/home/agent3/paper2/port2')
def primes_upto(n):
    s = [True]*(n+1); s[0:2] = [False, False]
    for i in range(2, int(n**0.5)+1):
        if s[i]:
            for j in range(i*i, n+1, i): s[j] = False
    return [i for i in range(n+1) if s[i]]
P = [p for p in primes_upto(200) if p != 2]
def a(u):
    r = 1
    for p in P:
        if p > 2*u+1: break
        r *= 1 + (2*u)//(p-1)
    return r
cols = [list(range(0, 11)), list(range(11, 21)), list(range(21, 31)), list(range(31, 41))]
for r in range(11):
    cells = []
    for c in cols:
        if r < len(c):
            cells += [str(c[r]), str(a(c[r]))]
        else:
            cells += ["", ""]
    print(" & ".join(cells) + r" \\")
