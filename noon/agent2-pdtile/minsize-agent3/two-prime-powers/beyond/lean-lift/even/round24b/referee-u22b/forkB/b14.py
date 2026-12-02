# Copy of referee u22b (item 7, the list (14,2,2,2,2)): built multisets, counted exactly with the referee's counter uc.py.
import sys
sys.path.insert(0, "/home/agent3/lean/lift-check/even/round24b/referee-u22b")
import uc

def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n, n

def build(table, mods):
    # table: list of rows (one per element), each row the residues for mods
    A = []
    for row in table:
        x, n = crt(row, mods)
        A.append(x)
    return A, n

def show(name, A, n, m=22):
    s = uc.summary(A, n)
    print(name, "| A =", sorted(A), "on Z_%d" % n, "| list at 5:", s["list5"], "level", s["level5"], "| |N'| =", s["nprime"], "|Exc| =", s["exc"],
          "|A(A)| =", s["aA"], "P5 =", s["p5"], "| pairs (minimal divisors, |sum|): signings =", sorted(s["pairs"].items()), "| largest |M| =", s["maxmin"])
    return s

if __name__ == "__main__":
    # Design 1: D = (10,1^4) at level 2 of 5; T with b_0 one group (1^11) at 11; 13: (6,3,3,1^10); 7 as the kind 13.7 needs.
    S = [0, 1, 2, 3]; T = list(range(4, 14)); a = [14, 16, 18, 20]; b = [15, 17, 19, 21]
    def design1(c1=0, c2=0, q11=(0, 0, 0, 0)):
        m25 = [0] * 22; m11 = [0] * 22; m13 = [0] * 22; m7 = [0] * 22
        for k, s in enumerate(S): m25[s] = 5 * (k + 1)
        for r in range(4): m25[a[r]] = m25[b[r]] = r + 1
        for j, t in enumerate(T): m11[t] = j + 1
        for r in range(4): m11[a[r]] = m11[b[r]] = q11[r]
        for s in S: m13[s] = 1
        m13[a[2]] = m13[a[3]] = 1
        m13[a[0]] = m13[b[0]] = m13[T[0]] = 2
        m13[a[1]] = m13[b[1]] = m13[T[1]] = 3
        for j in range(2, 10): m13[T[j]] = j + 2
        m13[b[2]] = 12; m13[b[3]] = 0
        for k, s in enumerate(S): m7[s] = k + 1
        m7[a[2]] = 5; m7[a[3]] = 6
        m7[a[0]] = m7[b[0]] = c1; m7[a[1]] = m7[b[1]] = c2
        return build(list(zip(m25, m7, m11, m13)), [25, 7, 11, 13])
    for c1, c2 in [(0, 0), (1, 2), (0, 3)]:
        A, n = design1(c1, c2)
        show("design 1 (c1, c2) = %s" % ((c1, c2),), A, n)
    A, n = design1(0, 0, (1, 2, 3, 4))
    show("design 1, the pairs of Q in four classes of T modulo 11", A, n)
