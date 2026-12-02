# Copy A: three variants of the record for the main copy to count (no signings are counted here).
from collections import Counter
n = 467775
MODS = (243, 25, 7, 11)
B = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579, 237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]
def crt(res):
    x = 0
    for m, r in zip(MODS, res):
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n
def res(b):
    return [b % m for m in MODS]
assert all(crt(res(b)) == b for b in B)
def show(name, V):
    assert len(V) == 24
    print(name)
    print('  ', ' '.join(str(x) for x in sorted(V)))
    for q in (3, 5, 25, 7, 11):
        print('   modulo', q, 'sizes', sorted(Counter(x % q for x in V).values(), reverse=True))
    c3 = Counter(x % 3 for x in V)
    pairs = [sorted(x for x in V if x % 3 == r) for r in c3 if c3[r] == 2]
    for P in pairs:
        print('   pair', P, 'residues modulo 243, 25, 7, 11:', [res(x) for x in P])
p = 45826
# V25: one element of P gets another residue modulo 25 (the same modulo 5); all else kept
r = res(p); r2 = list(r); r2[1] = (r[1] + 5) % 25
V25 = list(B); V25[V25.index(p)] = crt(r2)
show('V25: one element of P moved modulo 25 (kept modulo 5, 243, 7, 11)', V25)
# V243: one element of P gets another residue modulo 243 (the same modulo 81)
r2 = list(r); r2[0] = (r[0] + 81) % 243
V243 = list(B); V243[V243.index(p)] = crt(r2)
show('V243: one element of P moved modulo 243 (kept modulo 81, 25, 7, 11)', V243)
# V11: the pair P' exchanges its residue modulo 11 with a class of two of C modulo 11 (B stays (4,2^10) at 11)
pp = 159401
c11 = {}
for b in B:
    c11.setdefault(b % 11, []).append(b)
two = [v for v in c11.values() if len(v) == 2 and v[0] % 3 == [x for x in B if x % 3 not in (p % 3, pp % 3)][0] % 3 and v[1] % 3 == v[0] % 3]
t = two[0]
V11 = list(B)
for x in t:
    rr = res(x); rr[3] = pp % 11
    V11[V11.index(x)] = crt(rr)
for _ in range(2):
    rr = res(pp); rr[3] = t[0] % 11
    V11[V11.index(pp)] = crt(rr)
show('V11: P\' and a class of two of C exchange their residues modulo 11', V11)
