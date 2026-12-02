# The case list of Lemma A1010 with Lemma A1010+ (1) and Statement 1R, formed again from the table of the three numbers
T = {(9, 1): (0, 0, 0), (8, 2): (16, 140, 156), (7, 3): (36, 28, 56), (6, 4): (12, 120, 132), (5, 5): (32, 34, 64),
     (8, 1, 1): (26, 26, 0), (7, 2, 1): (0, 0, 0), (6, 3, 1): (24, 24, 0), (5, 4, 1): (20, 0, 0), (6, 2, 2): (38, 80, 88),
     (5, 3, 2): (28, 24, 32), (4, 4, 2): (32, 72, 72), (4, 3, 3): (36, 36, 24)}
assert len(T) == 13
omax = max(v[0] for v in T.values()); assert omax == 38
out = {}
out['K1'] = max(T[a][0] * T[c][0] + T[a][0] * T[c][1] + T[c][0] * T[a][1] for a in T for c in T)
for a in T:
    if a == (6, 2, 2): continue
    o, M, m = T[a]
    lemma = 252 * o + omax * m + 2 * (o + M)
    if a == (7, 3):
        plus = max(252 * 36 + 2 * 64, max(36 * T[c][1] + 56 * T[c][0] + 2 * 64 for c in T))
        assert lemma == 11328 and plus == 9200
        out['K2 %s first' % (a,)] = plus
    else:
        out['K2 %s first' % (a,)] = lemma
out['(i)'] = 252 * 30 + 80 * omax + 2 * 110
out['(ii)'] = 252 * 38 + 32 * omax + 2 * 118
lem3 = {}
for c in T:
    o, M, m = T[c]
    lem3[c] = 7560 + 8 * M + 88 * o + 2 * 118              # Lemma A1010 (iii)
    if c == (6, 2, 2):
        r = max(7560 + 8 * 80 + 30 * 80, 7560 + 640 + 2400 + 256, 7560 + 256 + 2400 + 640) + 220
        assert (7560 + 640 + 2400, 7560 + 640 + 2400 + 256, 7560 + 256 + 2400 + 640) == (10600, 10856, 10856)
    elif c in ((4, 4, 2), (7, 3), (4, 3, 3)):
        r = 7560 + 8 * M + 80 * o + 220
    else:
        r = 7560 + 8 * M + 88 * o + 220
    out['(iii) with %s' % (c,)] = r
assert max(lem3.values()) == 11780 and lem3[(4, 3, 3)] == 11252
assert (out['(iii) with (4, 4, 2)'], out['(iii) with (7, 3)'], out['(iii) with (4, 3, 3)']) == (10916, 10884, 10948)
assert (7560 + 576 + 2560 + 220, 7560 + 224 + 2880 + 220, 7560 + 288 + 2880 + 220, 7560 + 272 + 2816 + 220) == (10916, 10884, 10948, 10868)
others = {c: out['(iii) with %s' % (c,)] for c in T if c not in ((6, 2, 2), (4, 4, 2), (7, 3), (4, 3, 3))}
assert max(others.values()) == 10868 and others[(5, 5)] == 10868
# without the 80 of (R2) the three first splits would pass 11076:
print('with 88 for 80 the three first splits of (R2) would have', [7560 + 8 * T[c][1] + 88 * T[c][0] + 220 for c in ((4, 4, 2), (7, 3), (4, 3, 3))])
vals = sorted(out.values())
assert vals[-4:] == [10948, 11008, 11028, 11076], vals[-6:]
assert out['K1'] == 7524 and out['(i)'] == 10820 and out['(ii)'] == 11028 and out['K2 (4, 4, 2) first'] == 11008 and out['K2 (5, 5) first'] == 10628
assert max(v for k, v in out.items() if not k.startswith('(iii)')) == 11028
assert 6 * 11076 == 66456 and 381600 + 17714 + 66456 + 30928 == 496698 == 501954 - 5256 and 381600 + 15698 + 66456 + 30928 == 494682 and 2704156 + 496698 == 3200854
assert 36 * 140 + 56 * 16 == 5936 == max(36 * T[c][1] + 56 * T[c][0] for c in T) and 7560 + 640 + 3040 + 220 == 11460
assert 10856 + 2 * 110 == 11076 and 10856 + 2 * 50 == 10956 and 10856 + 2 * 70 == 10996 and 10856 + 2 * 94 == 11044 and 10792 + 2 * 118 == 11028 and 10800 + 2 * 104 == 11008
assert 381600 + 14498 + 70680 + 30928 == 497706 and 578 + 2 * 6960 == 14498 and 6 * 10916 == 65496 and 6 * 10956 == 65736
print('; '.join('%s: %d' % kv for kv in out.items()))
print('the largest 11076, then 11028, 11008, 10948; every assertion passed')
