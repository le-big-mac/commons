# First copy: a multiset on Z_135 lifted to Z_945 so that its fourteen elements fall two by two into the seven classes
# modulo 7 (the author's step from E1 to E2), counted from the definition with tests/ex14.py (exact, and floating point).
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fifteen/referee-t14c/tests')
from ex14 import analyse, floatcount
cases = [('(6,6,2), the text\'s best (594)', [5, 33, 42, 46, 46, 59, 61, 78, 96, 103, 103, 114, 115, 132]),
         ('(8,4,2), the test copy\'s best (582)', [18, 18, 20, 20, 41, 41, 58, 58, 62, 62, 89, 89, 103, 103]),
         ('(8,4,2), the text\'s best (576)', [0, 3, 9, 13, 18, 31, 32, 41, 54, 69, 84, 103, 130, 132])]
for name, B in cases:
    a = analyse(B, 135)
    L = sorted((b + 135 * (((t // 2 - b) * pow(135, -1, 7)) % 7)) % 945 for t, b in enumerate(sorted(B)))
    assert sorted(x % 135 for x in L) == sorted(B)
    assert sorted(x % 7 for x in L) == [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]
    c = analyse(L, 945)
    f = floatcount(L, 945)
    print(name)
    print('   on Z_135', sorted(B), 'split', a['split'], 'Bad\\F0', a['beyond'], 'II\\F0', a['II0'], 'III\\F0', a['III0'], "N'", a['Np'], 'bad', a['total'])
    print('   on Z_945', L, 'split', c['split'], 'Bad\\F0', c['beyond'], 'II\\F0', c['II0'], 'III\\F0', c['III0'], "N'", c['Np'], 'bad', c['total'],
          '; floating point', f[0], 'EQUAL' if f[0] == c['total'] else 'DIFFERENT')
