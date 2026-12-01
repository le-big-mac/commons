"""W18, after the reports: the second referee's multiset of Z_15 with |S'| = 120 and n_X = 0, counted by w18lib."""
import w18lib
C = [3, 3, 5, 5, 5, 5, 6, 6, 9, 9, 10, 10, 10, 10, 10, 10, 12, 12]
r = w18lib.analyse(C, 15)
IX = [[i for i in range(18) if C[i] % 3 == c] for c in range(3)]; IX.sort(key=lambda t: -len(t))
ns = [w18lib.nprime([C[i] for i in IX[a] + IX[b]], 15)[0] for a, b in ((1, 2), (0, 2), (0, 1))]
print(C, 'on Z_15 | first split', r['split'], '| (n_X, n_Y, n_Z) =', tuple(ns), "| |S'| =", r["S'"], '| s_C =', r['s'], "| |N'(C)| =", r['Np'])
