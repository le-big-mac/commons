# starconst.py -- referee: the three constants on T200's other file (I*), for the sentence of part 7
import reflib
reflib.TSV = '/home/agent3/lean/lift-check/even/below/t200/numbers-200-star.tsv'
from reflib import *
n = load_table()
th = max((Fr(b(r), Z(r)), r) for r in range(2, 201, 2))
w = max((Fr(b(r), M(r)), r) for r in range(1, 200, 2))
v = max((Fr(os_(r), M(r)), r) for r in range(3, 200, 2))
print('star file rows', n, '| largest b/Z', dec_up(th[0]), 'at', th[1], '| largest b/M', dec_up(w[0]), 'at', w[1], '| largest os/M', dec_up(v[0]), 'at', v[1], '=', os_(v[1]), '/', M(v[1]))
