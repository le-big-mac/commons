"""R18a, after the second looks: the first referee's multiset with twenty-two different values (its offer O6), counted by
my two programs (lib22.py with exactn.py; float22.py, which shares no code with them).  ASSERTED: twenty-two different
values; the first split (18,2,2) with P = {31348, 48358}, P' = {18713, 1703}; 836930 = 705432 + 87516 + 2048 + 33728 + 8206;
the two elements of each pair differ modulo 11 only (their difference is 17010 = 2 * 8505)."""
import lib22, float22
B = [46170, 6075, 35559, 62289, 1134, 54594, 32322, 59052, 75360, 61995, 36264, 89724, 21147, 47877, 67326, 27231, 28941, 42306, 31348, 48358, 18713, 1703]
assert len(set(B)) == 22 and 48358 - 31348 == 17010 == 18713 - 1703 == 2 * 8505 and 93555 == 11 * 8505 and 17010 % 11 != 0
r = lib22.pieces(B, 93555)
print('Z_93555, %d different values:' % len(set(B)), lib22.line(r))
assert sorted(r['B'][18:20]) == [31348, 48358] and sorted(r['B'][20:22]) == [1703, 18713]
assert r['total'] == 836930 and r['F0'] == 705432 and (r['T'], r['S'], r['W'], r['Np']) == (87516, 2048, 33728, 8206) and r['disjoint'] and r['cover_ok'] and r['XW'] == 8432
f = float22.pieces(B, 93555)
print('   the same by float22.py:', f)
assert f == dict(total=836930, out0=131498, T=87516, S=2048, W=33728, Np=8206, XW=8432)
print('all asserted')
