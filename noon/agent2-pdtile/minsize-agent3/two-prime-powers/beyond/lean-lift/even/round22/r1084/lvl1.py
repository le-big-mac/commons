"""R1084: the planner's best multiset of the row (10,8,4), reduced modulo 105, counted exactly (t_row.analyse)."""
import t_row
P = [1237, 2533, 4641, 5294, 5580, 6259, 6421, 6948, 7257, 8210, 8235]
B = sorted([p % 105 for p in P] * 2)
r = t_row.analyse(105, B)
print('the planner\'s multiset modulo 105: Z_105 %s: %d bad signings; E %d, S\' %d = %d + %d + %d (S_X, S_Y, S_Z u D), N\' %d, III° %d' % (B, r['total'], r['E'], r['S'], r['SX'], r['SY'], r['SZD'], r['Np'], r['IIIo']))
