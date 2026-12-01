s = open('iiisearch.py').read()
old = "    return out\ndef move(st):"
new = '''    if p >= 2:
        def mk2(x3, y3, z3, x5, y5, z5, x7, y7, z7):
            return [[r3 % L3, r5 % PP[0], r7 % PP[1]] + [0] * (p - 2) for r3, r5, r7 in zip(x3 + y3 + z3, x5 + y5 + z5, x7 + y7 + z7)]
        out.append(('one below, Y laid out by 7 (the author\\'s on Z_8505)', mk2(X3, Y3, Z3, X5, [0] * 6, [0] * 6, [0] * 10, Y5, [0] * 6)))
        out.append(('one below, Y laid out by 5 and by 7', mk2(X3, Y3, Z3, X5, Y5, [0] * 6, [0] * 10, [0, 1, 1, 0, 0, 1], [0] * 6)))
        out.append(('one below, N\\'(X) by 7 and 5 ((6,1,1,1,1) at 5, (4,1^6) at 7), Y by 5', mk2(X3, Y3, Z3, [0, 0, 0, 0, 0, 0, 1, 2, 3, 4], Y5, [0] * 6, [1, 2, 3, 4, 5, 6, 0, 0, 0, 0], [0] * 6, [0] * 6)))
        out.append(('none below, N\\'(X) not empty, Y by 7', mk2([0, 0, 9, 9, 18, 18, 1, 1, 2, 2], [0, 0, 3, 3, 6, 6], Z3, [0, 0, 1, 1, 2, 2, 3, 3, 4, 4], [0] * 6, [0] * 6, [0] * 10, [0, 1, 0, 1, 0, 1], [0] * 6)))
    return out
def move(st):'''
assert s.count(old) == 1
open('iiisearch.py', 'w').write(s.replace(old, new))
print("seeds with a second prime added")
