# tbedge.py : the author's thresholds "raised alone" at their edges, by referee tb's program
import tbrules as R
import tbrun as V
def go(b24=3206110, over=None):
    T, _ = V.base(b24=b24, over=over)
    res = V.recursion(T)
    X = [res[m]['X'] for m in range(26, 39, 2)]
    return X, [x * x * m < 4 ** m for x, m in zip(X, range(26, 39, 2))]
X0, c0 = go()
for lab, kw in (('b(24) = 3401956', dict(b24=3401956)), ('b(24) = 3401958', dict(b24=3401958)),
                ('b(24) = 3584232', dict(b24=3584232)), ('b(24) = 3584234', dict(b24=3584234)),
                ('b(22) = 872970', dict(over={22: 872970})), ('b(22) = 872972', dict(over={22: 872972})),
                ('b(20) = 230688', dict(over={20: 230688})), ('b(20) = 230690', dict(over={20: 230690})),
                ('b(18) = 59930', dict(over={18: 59930})), ('b(18) = 59932', dict(over={18: 59932})),
                ('b(18) = 58392 (T18 as returned)', dict(over={18: 58392})),
                ('b(18) = 58392, b(20) = 220314 (as returned), 851172, 3261692', dict(b24=3261692, over={18: 58392, 20: 220314, 22: 851172}))):
    X, c = go(**kw)
    print('%-62s X unchanged: %-5s all close: %-5s X(38) = %d share %d' % (lab, X == X0, all(c), X[-1], V.share_up(X[-1], 38)))
