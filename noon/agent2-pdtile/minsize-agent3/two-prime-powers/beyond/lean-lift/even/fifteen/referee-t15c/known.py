"""The examples named in the sources, counted with the referee's counter: |Bad| and |N| (bad at some e prime to 3)."""
import numpy as np
from refcount import Eng
from rows26 import nu, b
EX = [('third text, five on Z_15', [0, 1, 2, 3, 9], 15), ('third text, six on Z_3', [0, 0, 1, 1, 2, 2], 3), ('third text, seven on Z_105', [0, 1, 2, 3, 39, 75, 90], 105),
      ('third text, eight on Z_3', [0, 0, 0, 0, 1, 1, 2, 2], 3), ('N1, nine on Z_105', [0, 0, 0, 1, 2, 3, 39, 75, 90], 105), ('N1, ten on Z_45', [2, 9, 15, 18, 20, 21, 22, 31, 33, 39], 45),
      ('N1, eleven on Z_1155', [0, 1, 2, 3, 315, 390, 525, 735, 774, 930, 945], 1155), ('T12, eleven on Z_385 (for N)', [92, 149, 165, 168, 175, 266, 280, 320, 350, 360, 370], 385),
      ('T12, twelve on Z_45', [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38], 45), ('T13, thirteen on Z_15015', [0, 11935, 8855, 13146, 12432, 11718, 11004, 6000, 10005, 14010, 3000, 7005, 11010], 15015)]
for name, B, n in EX:
    e = Eng(len(B), 3); bv = e.allbad(B, n); Bad = np.zeros(e.H, bool); N = np.zeros(e.H, bool)
    for d, v in bv.items():
        Bad |= v
        if d % 3: N |= v
    r = len(B); print(name, '| elements', r, '| Bad', 2 * int(Bad.sum()), 'b(r)', b[r], '| N', 2 * int(N.sum()), 'nu(r)', nu[r])
