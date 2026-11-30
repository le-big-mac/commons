# referee: three built multisets of twenty elements, counted from the definition (t20.pieces).
import rf, t20
def show(name, n, B):
    p = t20.pieces(B, n)
    print(name, 'Z_%d' % n, B); print('   3-split', p['sp'], 'at level', p['j0'], '| bad', p['bad'], '| outside F_0', p['out'], '| III outside F_0', p['IIIout'], "| III outside F_0 and N'", p['III0'], "| N'", p['Np'], '| first bad at', p['first'], flush=True)
# (1) 27 || n: the largest column for a modulus not divisible by 81 (referee's E1): X = (4,4,2) at level 2, Y = (2,2,2) at level 3
show('E1: X (4,4,2) at 9, Y (2,2,2) at 27', 27, [0, 0, 0, 0, 3, 3, 3, 3, 6, 6, 1, 1, 10, 10, 19, 19, 2, 2, 2, 2])
# (2) III outside F_0 larger than III outside F_0 and N': X = ((2,2,2),2,2) at 27, 81, five pairs modulo 5; Y = (2,2,2) at 243, congruent modulo 5
a3 = [0, 0, 27, 27, 54, 54, 9, 9, 18, 18, 1, 1, 82, 82, 163, 163, 2, 2, 2, 2]; r5 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4] + [0] * 10
show('X five pairs modulo 5 with the tree ((2,2,2),2,2) at 27, 81; Y (2,2,2) at 243', 1215, [rf.crt(a, 243, r, 5) for a, r in zip(a3, r5)])
# (3) the same without the 5
show('the same on Z_243', 243, a3)
