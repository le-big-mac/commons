# builds named35.py from count.py (everything but its last line) plus a list of aimed decorations
head -n -1 count.py > named35.py
cat >> named35.py <<'PY'

# named35.py: aimed decorations for the divisors with two primes >= 5 (structure: a full row of single elements
# modulo 5 and a full column of double elements modulo 7, as in the earlier text's Lemma Y), on Z_35 and, as
# multiples of 3 with first layers of several shapes, on Z_105.
def main4():
    row35 = [21, 7, 28, 14]                  # 0 mod 7; 1, 2, 3, 4 mod 5
    col35 = [15, 30, 10, 25, 5, 20]          # 0 mod 5; 1, 2, 3, 4, 5, 6 mod 7
    cases = []
    cases.append((35, 'row singles, column doubles', row35 + col35 * 2))
    cases.append((35, 'row doubles, column singles', row35 * 2 + col35))
    cases.append((35, 'row singles, column doubles, one more 0', row35 + col35 * 2 + [0]))
    cases.append((35, 'row singles, column doubles, one column element tripled', row35 + col35 * 2 + [15]))
    def lift(x):                              # the multiple of 3 on Z_105 that is x modulo 35
        return next(y for y in range(0, 105, 3) if y % 35 == x)
    base = [lift(x) for x in row35 + col35 * 2]
    for name, layer in (('(S11)', [70, 35]), ('(S1n)', [70, 70, 70, 35]), ('(M0)', [70]), ('(M2)', [70, 35, 35]),
                        ('(E0)', [70, 70]), ('(EE)', [70, 70, 35, 35]), ('all 0 mod 3', []), ('(S1n), layer 1 mod 35', [1, 1, 1, 71])):
        cases.append((105, 'row singles, column doubles, times 3, layer ' + name, base + layer))
    for L, name, D in cases:
        M = Mod(L)
        st = Stats(M)
        K, Ks = st.add(np.array([D], dtype=np.int64).reshape(1, len(D)), 'named')
        r = len(D)
        K2, Ks2, Nd, Pn, Pe, acc = analyse(M, np.array([D], dtype=np.int64).reshape(1, r))
        pos = {d: str(F(int(Nd[d][0]), 2 ** r)) for d in M.divs[1:] if Nd[d][0]}
        print(f"L={L} r={r} {name}: K_other={F(int(K[0]), 2**r)} = {float(F(int(K[0]), 2**r)):.6f}; bound (a) tail {M.tail}; N_d>0: {pos}; "
              f"Lemma C bounds: { {d: str(M.lemC[d]) for d in pos} }; failures {st.fail}", flush=True)
main4()
PY
