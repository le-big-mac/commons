s = open('satest.py').read()
old = '''                E = rho - 1
                assert E >= E0 and nocc >= E0 + 1, ('Lemma C / R', info, d)
                bd = L.c(h) * two * F(1, 2 ** E)
                assert nd <= bd, ('S3 rank', info, d)
                stat(key + ' | n_d over c_h 2^(m-E), E by the ranks', F(nd) / bd, info)
                tC = L.two_prime_term(pat, m, 'C')[0] * two'''
new = '''                E = rho - 1
                assert E >= E0 and nocc >= E0 + 1, ('Lemma C / R', info, d)
                bd = L.c(h) * two * F(1, 2 ** E)
                assert nd <= bd, ('S3 rank', info, d)
                stat(key + ' | n_d over c_h 2^(m-E), E by the ranks', F(nd) / bd, info)
                # Lemma A6 with S_c = the min(p-1, #O_c) largest classes of every cell
                a6 = F(two)
                for cc, pl in cells.items():
                    order = sorted(pl, key=lambda y: -pl[y])
                    sc = min(p - 1, len(order))
                    assert rank_exact([list(vecs(g)[y]) for y in order[:sc]]) == sc     # independent
                    a6 *= F(1, 2 ** (rank_components(sorted(pl), p, q) - sc))
                    for y in order[:sc]:
                        a6 *= L.c(pl[y])
                nbd = int(bad[d].sum())
                assert nd <= nbd <= a6, ('A6', info, d)
                stat(key + ' | (bad at d) over the bound of Lemma A6 for this B', F(nbd) / a6, info)
                bd = min(bd, a6)
                tC = L.two_prime_term(pat, m, 'C', True, RMX)[0] * two'''
assert old in s
s = s.replace(old, new)
old = "                            tJ = L.two_prime_term(pat, m, 'J')[0] * two"
new = "                            tJ = L.two_prime_term(pat, m, 'J', True, RMX)[0] * two"
assert old in s
s = s.replace(old, new)
old = "rng = random.Random(seed)"
new = "rng = random.Random(seed)\nRMX = max(MS)"
assert old in s
s = s.replace(old, new)
open('satest.py', 'w').write(s)
