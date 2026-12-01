import re, sys
A = [1869000, 3888720, 6416520, 7261800, 8940120, 9216480, 9597588, 10577280, 12558546, 16633680, 18073440, 21609000, 22496760, 22666644, 23652720, 24552000, 24690120, 26971945, 29074320, 32186280, 32660265, 35327292, 35565530]
B = [37182145, 25355330, 32978946, 7759752, 31039008, 15519504, 34702305, 12858120, 3851760, 24515040, 6379560, 27042840, 8907360, 26683020, 2675400, 36865920, 32257680, 27649440, 14087640, 3510360, 31731840, 21154560, 10577280]
for name, L in (('reader, Z_38798760', A), ('referee x0, Z_38798760', B)):
    print(name, 'elements', len(L), 'odd', sum(x % 2 for x in L), 'even', sum(1 - x % 2 for x in L))
t = open(sys.argv[1]).read()
for m in re.finditer(r'\[([0-9, ]+)\]', t):
    L = [int(x) for x in m.group(1).split(',')]
    if len(L) == 23: print('x1 list', 'elements', len(L), 'odd', sum(x % 2 for x in L), 'even', sum(1 - x % 2 for x in L)); break
else: print('no list of 23 found in', sys.argv[1]); print(t[:600])
