"""Role R1644, after the second looks, test run (i): the three necessary conditions of Statement 14 do not suffice
(referee r1644a's second report, change 3: 421330 with all three).  One multiset with the three conditions is counted:
M3 reduced modulo 1155 = 3*5*7*11 (the same residues modulo 3, 5, 7 and 11 as M3, no 3-part above 3).
ASSERTED: first split (16,4,4); (8,4,4,4,4) modulo 5 and (8,4,4,2,2,2,2) modulo 7 with Y u Z the class of eight of
both; (4,2^10) modulo 11; 421330 = 382096 + 8706 + 0 + 30528 outside sum 0; |R| = 512; |A(B)| = 1800.
usage: run_i.py"""
import collections
import cnt1644
C3 = [9483, 9483, 20199, 20199, 54432, 54432, 71205, 71205, 76359, 76359, 88698, 88698, 90162, 90162, 90900, 90900]
Y3 = [20656, 20656, 71686, 71686]; Z3 = [93071] * 4
n = 1155
C = [c % n for c in C3]; Y = [c % n for c in Y3]; Z = [c % n for c in Z3]; B = C + Y + Z
cls = lambda q: collections.Counter(b % q for b in B)
assert sorted(cls(5).values(), reverse=True) == [8, 4, 4, 4, 4] and sorted(cls(7).values(), reverse=True) == [8, 4, 4, 2, 2, 2, 2] and sorted(cls(11).values(), reverse=True) == [4] + [2] * 10
assert len(set(b % 5 for b in Y + Z)) == 1 and cls(5)[Y[0] % 5] == 8 and len(set(b % 7 for b in Y + Z)) == 1 and cls(7)[Y[0] % 7] == 8
r = cnt1644.analyse(n, C, Y, Z, 'M3 reduced modulo 1155')
R = r['S'] - r['S_PP']
assert r['main'] and (r['outside'], r['E'], r['S'], r['IIIo'], r['Np']) == (421330, 382096, 8706, 0, 30528) and R == 512 and r['AB'] == 1800 and r['S_PP'] == 8194
print('M3 reduced modulo 1155: C = %s, Y = %s, Z = %s' % (sorted(C), sorted(Y), sorted(Z)))
print('run (i): the three conditions hold; outside sum 0 %d = %d + %d + %d + %d; |R| = %d; |A(B)| = %d; pure on both sides %d; every assertion passed' % (r['outside'], r['E'], r['S'], r['IIIo'], r['Np'], R, r['AB'], r['S_PP']))
