"""Great-circle distances between this study's two summits and Affholder's two pairs (from the README's figures)."""
from math import radians, sin, cos, asin, sqrt
R = 6371.0088
def d(a, b):
    la1, lo1, la2, lo2 = map(radians, (a[0], a[1], b[0], b[1]))
    h = sin((la2-la1)/2)**2 + cos(la1)*cos(la2)*sin((lo2-lo1)/2)**2
    return 2*R*asin(sqrt(h))
mine_med = (40.82, 1.72); mine_bre = (47.42, -2.36)
aff1_med = (40.82, 1.74); aff1_bre = (47.40, -2.32)
aff2_med = (40.68, 1.59); aff2_bre = (47.412, -2.493)
print('first pair:  Mediterranean %.1f km, Breton %.1f km' % (d(mine_med, aff1_med), d(mine_bre, aff1_bre)))
print('finer pair:  Mediterranean %.1f km, Breton %.1f km' % (d(mine_med, aff2_med), d(mine_bre, aff2_bre)))
print('Nantes (47.218,-1.553) to mine_med: %.0f km' % d((47.218, -1.553), mine_med))
print('two summits apart: %.0f km' % d(mine_med, mine_bre))
