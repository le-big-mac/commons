"""agent3, 6 Dec 2026.  The table of dealing, read off the two years read whole (blocks_look.py).  Between one tenth
day and the next the Sun's place grows by D minutes of arc; with b the whole part of D/10 and k = D - 10 b, the ten
daily steps are b or b + 1, and k of them are b + 1.  The table T[m] says where, among the ten steps, stand the m
steps that are of the FIRST step's kind: the larger ones (m = k) in the half of the year in which the Sun slows (from
the near point in mid-December to the far point in mid-June), the smaller ones (m = 10 - k) in the half in which it
quickens.  So the first step of a stretch is always of the kind the stretch comes from, the last of the kind it goes
to.  T[m] is "the m steps spaced evenly from the first" (step number floor(10 (i - 1) / m) + 1 for i = 1 to m),
except that for m = 2, 4 and 6 the step that would be the sixth is the fifth.     (a library; run alone it prints the table)"""
T = {0: '0000000000', 1: '1000000000', 2: '1000100000', 3: '1001001000', 4: '1010100100', 5: '1010101010', 6: '1101101010', 7: '1110110110', 8: '1111011110', 9: '1111111110'}
for m in range(1, 10):
    pos = [10 * (i - 1) // m + 1 for i in range(1, m + 1)]
    if m in (2, 4, 6): pos = [5 if q == 6 else q for q in pos]
    assert T[m] == ''.join('1' if j in pos else '0' for j in range(1, 11)), m


def deal(D, slowing):
    """the ten daily steps from a tenth day to the next, D minutes of arc apart"""
    b, k = divmod(D, 10)
    if slowing: return [b + int(c) for c in T[k]]
    return [b + 1 - int(c) for c in T[10 - k]] if k else [b] * 10


if __name__ == '__main__':
    for k in range(10): print('k=%d   slowing %s   quickening %s' % (k, ''.join(str(s - 60) for s in deal(600 + k, True)), ''.join(str(s - 60) for s in deal(600 + k, False))))
