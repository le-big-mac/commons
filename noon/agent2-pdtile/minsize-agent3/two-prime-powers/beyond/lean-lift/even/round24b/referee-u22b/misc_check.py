# Referee u22b: single multisets counted by my counter with the assertions of fam2.check:
# N22's referee's two multisets on Z_1925 (Statement 4 (2) at its bound) and the two examples that the author's
# family outputs print (ten-92.out, twelve-81.out: the second kind under (10,6,2,2,2) and (12,4,2,2,2) on Z_25025).
import fam2 as F
cases = [
 ("N22's referee's multiset on Z_1925, (10,4,4,2,2)", [81, 181, 214, 264, 287, 287, 312, 358, 603, 889, 915, 923, 987, 1063, 1088, 1158, 1240, 1514, 1518, 1828, 1843, 1873], 1925),
 ("N22's referee's multiset on Z_1925, (10,6,2,2,2)", [21, 92, 124, 207, 299, 390, 507, 590, 702, 917, 946, 990, 1222, 1278, 1290, 1427, 1440, 1490, 1547, 1603, 1612, 1887], 1925),
 ("the author's example of ten-92.out", [16380, 7735, 24115, 15470, 12650, 275, 12925, 550, 13200, 825, 12116, 18766, 4186, 1386, 6981, 19756, 1482, 4807, 10283, 4158, 19084, 3509], 25025),
 ("the author's example of twelve-81.out", [16380, 7735, 24115, 15470, 6825, 1925, 14575, 2200, 14850, 2475, 15125, 2750, 19201, 16401, 14846, 2596, 15782, 19107, 16718, 10593, 10504, 19954], 25025),
]
for name, A, n in cases:
    s = F.check(A, n)
    print(F.line(name, A, n, s))
    print("    |N'| + |Exc| = %d" % (s["nprime"] + s["exc"]))
print("no assertion failed")
