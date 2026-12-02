s = open("t_named.py").read()
old = "for tag, n, X, Y, want in named:"
assert s.count(old) == 1
new = '''

def crt3(r81, r5, r7, n=2835):
    for x in range(r81, n, 81):
        if x % 5 == r5 and x % 7 == r7: return x

# (e) case (C2) with pairs of type B1: X as in (d), in one class modulo 7; Y in one class modulo 5, with the residues
# 0, 0, 0, 1 / 0, 1 / 0, 1 modulo 7 in its classes of four, two, two (R1084's Remark C (1), one prime).  Expected 11008.
Xe = two(crt3(0, 0, 0)) + two(crt3(0, 1, 0)) + two(crt3(27, 2, 0)) + two(crt3(54, 3, 0)) + two(crt3(3, 4, 0)) + two(crt3(6, 4, 0))
Ye = [crt3(0, 0, 0)] * 3 + [crt3(0, 0, 1)] + [crt3(1, 0, 0), crt3(1, 0, 1)] + [crt3(2, 0, 0), crt3(2, 0, 1)]
named.append(("(e)", 2835, Xe, Ye, 11008))
'''
s = s.replace(old, new + old)
old2 = " (d) case (C2): the pair of (a) with the levels of X and Y exchanged (j_Y = 1 < j_X = 2 < j_8 = 3)."
assert s.count(old2) == 1
s = s.replace(old2, " (d) case (C2): the pair of (a) with the levels of X and Y exchanged (j_Y = 1 < j_X = 2 < j_8 = 4).\n (e) case (C2) with pairs of type B1, on Z_2835 (see below).  Expected 11008.")
open("t_named.py", "w").write(s)
