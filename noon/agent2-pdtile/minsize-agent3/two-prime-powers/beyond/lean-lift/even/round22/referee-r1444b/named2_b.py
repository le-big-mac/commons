# Referee b: a multiset built for Lemma S64, a position that is NOT "both of the three kinds":
# (6,4,4,4,4) at 5, y = z = (0,1,1,1,1); (16,1^6) at 7, the six single elements of 7 being the class of six of 5.
import t22_b2

def crt3(a, b, c):
    n = 105
    x = 0
    for q, r in ((3, a), (5, b), (7, c)):
        M = n // q
        x += r * M * pow(M, -1, q)
    return x % n

C = [(0, 0, r) for r in range(1, 7)] + [(0, t, 0) for t in range(1, 5) for _ in range(2)]
Y = [(1, t, 0) for t in range(1, 5)]
Z = [(2, t, 0) for t in range(1, 5)]
B = [crt3(*t) for t in C + Y + Z]
st = {}
r = t22_b2.analyse(B, 105, st)
print("twenty-two:", B, "on Z_105: row, |S'|, III outside F_0 and N', |N'(B)|:", r)
for k, v in st.items():
    print("    ", k, ":", v)
print("failures:", len(t22_b2.fails), t22_b2.fails[:3])
