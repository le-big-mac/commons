"""decorations for the starts: singles (one element in each nonzero class modulo p, = 0 modulo the other prime powers of L)
and first layers of 3 with given sizes (n1, n2), = 0 modulo the other prime powers."""
from kval import prime_factors
def unit_part(L, p):
    a = prime_factors(L)[p]; q = p ** a; m = L // q
    return q, m
def singles(L, p):
    q, m = unit_part(L, p)
    out = []
    for t in range(1, p):
        k = t * pow(m, -1, p) % p
        out.append(m * k % L)
    assert sorted(x % p for x in out) == list(range(1, p))
    return out
def layer3(L, n1, n2):
    s = singles(L, 3)
    e1 = [x for x in s if x % 3 == 1][0]; e2 = [x for x in s if x % 3 == 2][0]
    return [e1] * n1 + [e2] * n2
if __name__ == '__main__':
    import sys
    jobs = []
    def J(L, shp, rmax, sec, seed, els): jobs.append(f"{L} ; {shp} ; {rmax} ; {sec} ; {seed} ; {','.join(map(str, els))}")
    which = sys.argv[1]
    if which == 'mid':
        sec = 34
        for L in (315, 1575):
            s5, s7 = singles(L, 5), singles(L, 7)
            J(L, 'N', 14, sec, 1, [3 * x % L for x in s5 + s7])
            J(L, 'S11', 15, sec, 2, layer3(L, 1, 1) + s5 + s7)
            J(L, 'S1n', 15, sec, 3, layer3(L, 1, 3) + s5 + s7)
            J(L, 'OO', 16, sec, 4, layer3(L, 3, 3) + s5 + s7)
            J(L, 'M0', 15, sec, 5, [1, 4, 7] + s5 + s7)
            J(L, 'M2', 15, sec, 6, [1, 4, 7, 2, 2] + s5 + s7)
            J(L, 'E0', 15, sec, 7, [1, 1] + s5 + s7)
            J(L, 'EE', 15, sec, 8, [1, 1, 2, 2] + s5 + s7)
    elif which == 'big':
        for L, sec, rmax in ((1155, 170, 24), (3465, 190, 23), (5775, 190, 23)):
            els = layer3(L, 1, 1) + singles(L, 5) + singles(L, 7) + singles(L, 11)
            J(L, 'ANY', rmax, sec, 11, els)
    elif which == 'small':
        sec = 26
        for L, shp, rmax, els in (
            (45, 'OO', 14, [1, 2, 4, 8, 5, 10]), (135, 'OO', 14, [1, 2, 4, 8, 5, 10]), (105, 'OO', 16, [1, 2, 4, 8, 5, 10]),
            (45, 'M0', 14, [1, 4, 7, 18]), (135, 'M0', 14, [1, 4, 7, 18]), (225, 'M0', 14, [1, 4, 7, 18]),
            (45, 'S1n', 14, [1, 2, 4, 13]), (225, 'S1n', 14, [1, 2, 4, 13]),
            (45, 'E0', 14, [1, 19, 3, 42]), (225, 'E0', 14, [1, 19, 3, 42]),
            (45, 'M2', 14, [1, 2, 4, 38, 25]), (225, 'M2', 14, [1, 2, 4, 38, 25]),
            (45, 'EE', 14, [1, 1, 2, 2, 9, 18, 27, 36]), (225, 'EE', 14, [1, 1, 2, 2, 9, 18, 27, 36]),
            (175, 'N', 16, [35, 70, 105, 140, 25, 50, 75, 100, 125, 150]), (385, 'N', 20, [77, 154, 231, 308, 55, 110, 165, 220, 275, 330]),
        ):
            J(L, shp, rmax, sec, 20 + len(jobs), els)
        J(75, 'S11', 22, 62, 41, [25, 50, 15, 30, 45, 60])
        J(225, 'S11', 20, 62, 42, [75, 150, 45, 90, 135, 180])
    print('\n'.join(jobs))
