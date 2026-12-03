def rep(fn, old, new):
    s = open(fn).read()
    assert s.count(old) == 1, (fn, old[:50], s.count(old))
    open(fn, 'w').write(s.replace(old, new))
f = 'part2-statements.md'
rep(f, "- (a) *(d* = p^j)* n_d(B)", "- (a) (d\\* a prime power pattern p^j) n_d(B)")
rep(f, "- (b) *(two primes p < q)* n_d(B)", "- (b) (two primes p < q) n_d(B)")
rep(f, "- (c) *(three primes or more)* n_d(B)", "- (c) (three primes or more) n_d(B)")
rep(f, "- (d) *(every pattern)* n_d(B)", "- (d) (every pattern) n_d(B)")
rep(f, "(two cells (1,1,1,1,1); the multiset of NP(10) = 2) have h_25 = 1 = m/10.",
       "(two cells (1,1,1,1,1); by hand n_25 = 2, the two signings with all signs equal, which is NP(10)) have h_25 = 1 = m/10.")
rep(f, "0.003035·2^m at 40, 0.02442·C(m, m/2) at 60 and 0.02677·C(m, m/2) at 200, as the lead says; both sums take P2's weights as if they held without NS).",
       "0.003035·2^m at 40, 0.02442·C(m, m/2) at 60 and 0.02677·C(m, m/2) at 200, close to the lead's \"about 0.0030\", \"about 0.024\" and \"a limit near 0.026\"; at 26 the same reading gives 0.02157·C(26, 13), not the lead's \"about 0.016\", and I did not find out how the lead got that number; both sums take P2's weights as if they held without NS).")
rep(f, "(a factor 1/2 a cell against a factor below √2 in c)", "(a factor 1/2 a cell, against a factor in c that the program finds below 2: it takes the maximum over k)")
