# Copy A of the referee: the level of 7 with O21's numbers (n(12) = 126, omega(13) = 252) and with T21's
# (n(12) = 165, omega(13) = 330): which structures of twenty-one elements get another number.
from fa_lib import Level, OM5, N5, parts
M = 21
om_t = dict(OM5); om_t[13] = 330
n_t = dict(N5); n_t[12] = 165
LO = Level(7, OM5, N5, True)
LT = Level(7, om_t, n_t, True)
d = []
tot = 0
for g in range(7, M + 1):
    for G in parts(g, 7):
        a, b = LO.bound(G, M - g), LT.bound(G, M - g)
        tot += 1
        if a != b:
            d.append(((G, M - g), a, b))
print("structures at a level of 7:", tot, "; with another number under T21's n(12), omega(13):", len(d), d)
