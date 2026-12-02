s = open('t_v5.py').read()
i = s.index("# the formulas against the whole count on Z_15\n")
tail = '''# the formulas against the whole count on Z_15: the five structures named above, then random structures that have a
# signing in S' (most random structures have none, and N' empty)
XL = list(map(tuple, X)); YL = list(map(tuple, Y))
todo = [(XL.index(where[k][0]), YL.index(where[k][1]), where[k][2]) for k in ('SX', 'SY', 'SZD', 'U', 'mn')]
done = 0; nonzero = 0
while done < ncheck:
    if todo: i, j, z = todo.pop(0)
    else:
        z = rng.choice(shapes); i = rng.randrange(len(X)); j = rng.randrange(len(Y))
        if int(res_all[z][0][i, j] + res_all[z][1][i, j] + res_all[z][2][i, j]) == 0: continue
    x, y = X[i], Y[j]
    rows = 1
    for v in list(x) + list(y) + list(z): rows *= v + 1
    if rows > 1500000: continue
    items = [((6 * c) % 15, int(x[c])) for c in range(5) if x[c]] + [((6 * c + 10) % 15, int(y[c])) for c in range(5) if y[c]] + [((6 * c + 5) % 15, int(z[c])) for c in range(5) if z[c]]
    res = P.pieces(items, 15)
    SX, SY, SZD, NP, inter = res_all[z]
    got = (res['SX'], res['SY'], res['SZD'], res['Np'], res['SpuNp']); want = (int(SX[i, j]), int(SY[i, j]), int(SZD[i, j]), int(NP[i, j]), int(SX[i, j] + SY[i, j] + SZD[i, j] + NP[i, j] - inter[i, j]))
    assert got == want, (items, got, want)
    done += 1; nonzero += got[0] + got[1] + got[2] > 0
    print('   Z_15, x = %s, y = %s, z = %s: |S_X|, |S_Y|, |S_ZD|, |N\\'|, |S\\' u N\\'| = %s by the formulas and by the count over all signings' % (tuple(int(a) for a in x), tuple(int(a) for a in y), z, got), flush=True)
print('%d structures on Z_15 (%d of them with a signing in S\\'): the formulas equal the counts; no assertion failed  [%d s]' % (done, nonzero, time.time() - t0))
'''
open('t_v5.py', 'w').write(s[:i] + tail)
