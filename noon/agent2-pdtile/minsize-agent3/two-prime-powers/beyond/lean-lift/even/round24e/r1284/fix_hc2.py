s = open('hc.py').read()
old = "print('all assertions hold')"
assert s.count(old) == 1
new = '''# ---- after the two referees' reports
assert E + 66912 + 16400 + 28584 == 494432 and 16400 + 28584 == 44984 and 14608 + 28584 == 43192          # without N24's Proposition P24
assert E + 66912 + 17456 + 17440 == 484344 > 483664 and 483664 - 483288 == 376                               # not heavy, with the Rules' S'
assert TARGET - E - 16400 - 30928 == 72090 == 6 * 12015 and 11872 <= 12015 < 12192 and 8 * 224 + 70 * 144 == 11872   # Remark J
assert E + 66912 + 16400 + 30920 == 496768 and E + 66912 + 16400 + 28880 == 494728                         # (V5)
assert F0 + E + 66912 + 32512 == 3186116 and 3186660 - 3186116 == 544                                        # Remark V's sum
assert [3960 + 594 * a for a in range(5)] == [3960, 4554, 5148, 5742, 6336] == [2 * (792 * a + 495 * (4 - a)) for a in range(5)]
assert comb(12, 7) == 792 and comb(12, 8) == 495 and 6 * 924 == 5544 < 5742                                # Remark Y
# the finer count of (7,5): type B at most 1120 + 70 a_N + M_Y a_S with a_N <= 56, a_N + a_S <= 128
for M in (0, 4, 6, 8, 24, 40):
    assert max(1120 + 70 * aN + M * aS for aN in range(57) for aS in range(129 - aN)) == 5040 + 72 * M
s75f = {sp: 5040 + 72 * MY[sp] + 168 * o[sp] for sp in MY}; s75f[(6, 1, 1)] = max(5040 + 72 * (8 - oo) + 168 * oo for oo in range(9))
assert s75f == {(4, 2, 2): 8112, (6, 2): 8592, (5, 3): 6816, (4, 3, 1): 6048, (3, 3, 2): 6336, (6, 1, 1): 6384}
assert max(5488, 10080, max(s75f.values())) == 10080
print('(7,5), the finer count (after the reports):', s75f, 'and 10080 for the 3-split')
assert max(10220 + 24 * 8, 10896 + 32 * 8, 10988, 4976) == 11152          # the lemma's number does not change
assert 6 * (10896 + 64) == 65760 and 11008 - 48 == 10960 == 11152 - 192 and 7456 + 192 + 3504 == 11152 and 7456 == 8 * 932
print("after the reports: without N24's Proposition P24 (V3) reads 494432 and Remark L (3) 44984 and 43192; not heavy with the Rules' S' 484344; 6 * 12015 = 72090; (V5) 496768 and 494728; Remark V's sum 3186116")
print('all assertions hold')'''
open('hc.py', 'w').write(s.replace(old, new))
