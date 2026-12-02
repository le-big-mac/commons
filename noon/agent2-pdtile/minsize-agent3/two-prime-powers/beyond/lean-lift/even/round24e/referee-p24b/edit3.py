t = open('pairs_ref.py').read()
old = '''            u = rng.random()
            if u < 0.07:
                A = [int(rng.integers(0, m)) * 3 ** K3 % n if m > 1 else 0] * 12  # no split level
            elif u < 0.14:
                Kk = [0] * 10
'''
new = '''            u = rng.random()
            def nosplit(r):
                # r elements in one class modulo 3^K3 (no split level), with residues modulo m from a pattern
                if m % 5 == 0 and rng.random() < 0.7:
                    pat = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4] if r == 12 else [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
                    if rng.random() < 0.3:
                        pat = [int(z) for z in rng.integers(0, 5, size=r)]
                    return [crt(0, K3, (p * (m // 5)) % m, m) for p in pat]
                return [(3 ** K3 * int(z)) % n for z in rng.integers(0, max(m, 1), size=r)]
            if u < 0.06:
                A = nosplit(12)
            elif u < 0.12:
                Kk = nosplit(10)
            elif u < 0.16:
                A = nosplit(12); Kk = nosplit(10)
'''
assert old in t
t = t.replace(old, new)
open('pairs_ref.py', 'w').write(t)
s = open('lists_ref.py').read()
s += '''
# assertions of the numbers of the text (Statements 4 and 9)
assert case_i[(8, 2, 2)] == 52820 and case_i[(6, 4, 2)] == 50492 and case_i[(7, 5)] == 48972 and case_i[(10, 2)] == 47532 and case_i[(4, 4, 4)] == 45140
assert sorted(case_i.values())[-6] == 43732
assert case_ii[(6, 2, 2)] == 56816 and case_ii[(4, 4, 2)] == 49180 and case_ii[(4, 3, 3)] == 48236 and case_ii[(7, 3)] == 47068 and case_ii[(5, 5)] == 43632 and case_ii[(8, 2)] == 41860
assert sorted(case_ii.values())[-7] == 37860
assert iii_min[((10, 2), (6, 2, 2))] == 33416 == max(iii_min.values()) and iii_min[((8, 2, 2), (6, 2, 2))] == 32420
assert r9 == 52436 and lemma == 56816 and lemma9 == 52820
assert E + S + 2 * lemma + NP == 493296 and E + S + 2 * lemma9 + NP == 485304 and 2 * lemma9 == 105640
# the referee's clause for j_K < j_C (T22's proof of Lemma P1010 with the classes exchanged)
mirror = {s: 924 * O10[s] + 146 * m_of(s) + 2336 for s in O10 if len(s) > 1}
print("the referee's clause for j_K < j_C, by s_K:", sorted(mirror.items(), key=lambda t: -t[1]))
both = {s: min(mirror[s], case_ii[s]) for s in mirror}
print("   the smaller of it and of (ii), by s_K:", sorted(both.items(), key=lambda t: -t[1]))
lem2 = max(max(case_i.values()), max(both.values()), max(iii_min.values()), case_ii[(10,)])
print("   the lemma's number with it, without Remark 9:", lem2, "; the row:", E + S + 2 * lem2 + NP)
assert mirror[(6, 2, 2)] == 52144 and lem2 == 52820
print("without the step of T22's Remark P1010': (8,2,2) in (i):", 40 * m_of((8, 2, 2)) + 2 * 1078 + 252 * O12[(8, 2, 2)])
print("all assertions of lists_ref.py passed")
'''
open('lists_ref.py', 'w').write(s)
