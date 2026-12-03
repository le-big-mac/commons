s = open('salib.py').read()
a = s.index('def direct_tables(')
b = s.index('# ---------------------------------------------------------------- patterns')
new = '''def direct_tables(Xint, Aint, mmax, kmax):
    """D[k][n] >= 2^n * P(all k cells flat, not all values 0) for every way of putting n elements
    (n even) into k cells (text, Lemma S2).  A cell with an odd number of elements is flat only if
    it is p-full with odd subclasses, and then never with value 0.
    Two cases: no odd cell: sum over the cells i of x_i * prod_{c != i} a_c  (table V);
               some odd cell (then at least two, n being even): prod a_c    (table Po, state 2)."""
    Pe = [[0] * (mmax + 1) for _ in range(kmax + 1)]      # even cells only: largest prod a
    V = [[0] * (mmax + 1) for _ in range(kmax + 1)]       # even cells only
    Po = [[[0] * (mmax + 1) for _ in range(kmax + 1)] for _ in range(3)]   # by number of odd cells, capped at 2
    Pe[0][0] = 1
    Po[0][0][0] = 1
    for k in range(1, kmax + 1):
        for n in range(2 * k, mmax + 1):
            bp = 0
            bv = 0
            bo = [0, 0, 0]
            for R in range(2, n - 2 * (k - 1) + 1):
                a = Aint[R]
                if not a:
                    continue
                rest = n - R
                if R % 2 == 0:
                    x = Xint[R]
                    y = a * Pe[k - 1][rest]
                    if y > bp:
                        bp = y
                    if k == 1:
                        if rest == 0 and x > bv:
                            bv = x
                    else:
                        y = x * Pe[k - 1][rest] + a * V[k - 1][rest]
                        if y > bv:
                            bv = y
                    for s in range(3):
                        y = a * Po[s][k - 1][rest]
                        if y > bo[s]:
                            bo[s] = y
                else:
                    for s in range(3):
                        y = a * Po[s][k - 1][rest]
                        t = min(2, s + 1)
                        if y > bo[t]:
                            bo[t] = y
            Pe[k][n] = bp
            V[k][n] = bv
            for s in range(3):
                Po[s][k][n] = bo[s]
    D = [[max(V[k][n], Po[2][k][n]) for n in range(mmax + 1)] for k in range(kmax + 1)]
    return D, V, Po[2]


'''
s = s[:a] + new + s[b:]
old = '''        for N in range(k, min(k * g, m) + 1):
            if R[k][N] >= 10 ** 9:'''
new2 = '''        for N in range(max(k, e0 + 1), min(k * g, m) + 1):   # N_occ >= sum of ranks >= Emin + 1
            if R[k][N] >= 10 ** 9:'''
assert old in s
s = s.replace(old, new2)
open('salib.py', 'w').write(s)
t = open('sanum.py').read()
old = '''    Pi, Vt = L.direct_tables(Xint, Aint, RM, RM // 2)
    V[p] = Vt'''
new = '''    Dt, Vt, Pot = L.direct_tables(Xint, Aint, RM, RM // 2)
    V[p] = Dt
    VE = globals().setdefault('VE', {}); VE[p] = Vt
    PO = globals().setdefault('PO', {}); PO[p] = Pot'''
assert old in t
t = t.replace(old, new)
old = '''        direct = F(dv, two)
'''
new = '''        direct = F(dv, two)
        dcase = None
        if dk is not None:
            dcase = 'even cells' if VE[p][dk][m] >= PO[p][dk][m] else 'two odd cells'
'''
assert old in t
t = t.replace(old, new)
t = t.replace("parts[(p, j)] = dict(direct=direct, dk=dk,", "parts[(p, j)] = dict(direct=direct, dk=dk, dcase=dcase,")
t = t.replace("g5direct=float(g5['direct']), g5dk=g5['dk'],", "g5direct=float(g5['direct']), g5dk=g5['dk'], g5case=g5['dcase'],")
open('sanum.py', 'w').write(t)
