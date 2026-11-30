# second look: Remark C18' (b) with my own table program: n(12) = 126 at powers of 5
import mytab as T
T.N5[12] = 126
w, wo = T.level_table(7, 18, T.N5, T.W5, eighteen=True)
allv = sorted(w + wo, key=lambda t: -t[0])
print("eighteen, level of 7, n(12) = 126, top 7:", allv[:7])
m7_18 = allv[0][0]
w19, wo19 = T.level_table(7, 19, T.N5, T.W5)
v19 = sorted({v for v, _, _ in w19 + wo19}, reverse=True)
print("nineteen, level of 7, n(12) = 126, largest and second:", v19[:2])
print("structures of nineteen or eighteen at 7 whose number uses n(12):",
      [(m, g, R, v) for m, tab in ((19, w19), (18, w)) for v, g, R in tab if 12 in g])
m11 = max(v for v, _, _ in T.level_table(11, 18, T.NA, T.WA)[0])
m13 = max(v for v, _, _ in T.level_table(13, 18, T.NA, T.WA)[0])
p18 = T.pure5_table(18, True)[0][0]
print("eighteen: one level of 5 outside sum 0:", p18, " at 7:", m7_18, " at 11:", m11, " at 13:", m13)
for lev, y7 in ((2, 330), (2, m7_18), (4, m7_18)):
    nd = lev * p18 + y7 + m11 + m13
    e5 = y7 + m11 + m13
    print("levels of 5:", lev, " at 7:", y7, " N'(D) <=", nd, " under (E5):", e5,
          " not heavy at 5:", 48620 + 10296 + 3466 + 254 + 70 + 6 + 2 + nd,
          " heavy at 5, not at 7:", 48620 + 12870 + 2796 + 254 + 70 + 6 + 2 + e5)
print("to spare: 65526 - 64026 =", 65526 - 64026, " 65258 - 64026 =", 65258 - 64026, " 65174 - 64026 =", 65174 - 64026,
      " 65258 - 65126 =", 65258 - 65126, " 65174 - 65126 =", 65174 - 65126)
