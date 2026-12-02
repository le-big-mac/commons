# one-off edit of my split20.py: count the signings eta_st of the kind E that were met, by (elements of the union, size of the sum)
s = open('split20.py').read()
old = "                assert nU >= 14 and d in SIG[nU], (C, n, c, sums)                                    # ASSERT Proposition 3, kind E\n"
assert s.count(old) == 1
s = s.replace(old, old + "                sumstat[(nU, abs(d), n)] = sumstat.get((nU, abs(d), n), 0) + 1\n")
old2 = "t0 = time.time(); stats = {}; nm = 0\n"
assert s.count(old2) == 1
s = s.replace(old2, old2 + "sumstat = {}\n")
s += "\nprint('signings eta_st of the kind E met in Y, by (elements of the union, size of the sum, modulus): %s' % sorted(sumstat.items()))\n"
open('split20.py', 'w').write(s)
