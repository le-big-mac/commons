# edit5_l1.py : b_l1.py, (P3): Step 2 also for small k and small r (odd r from 5 to 999 with k from 2 to 400).
s = open("b_l1.py").read()
a = '''for r in list(range(201, 1001, 2)) + [1201, 1601, 2001, 2401]:
    h = (r + 1) // 2
    for k in range(101, 401 if r < 1001 else 1300):'''
b = '''for r in list(range(5, 1001, 2)) + [1201, 1601, 2001, 2401]:
    h = (r + 1) // 2
    for k in range(2 if r < 1001 else 101, 401 if r < 1001 else 1300):'''
assert s.count(a) == 1
s = s.replace(a, b)
a2 = '''print("(P3) r (rho_k(r) - 1) <= psi(k) for odd r = 201..999 with k = 101..400, and r = 1201, 1601, 2001, 2401 with k = 101..1299 (%d pairs): %d violations; closest: quotient %.4f at r = %d, k = %d"'''
b2 = '''print("(P3) r (rho_k(r) - 1) <= psi(k) for odd r = 5..999 with k = 2..400, and r = 1201, 1601, 2001, 2401 with k = 101..1299 (%d pairs): %d violations; closest: quotient %.4f at r = %d, k = %d"'''
assert s.count(a2) == 1
s = s.replace(a2, b2)
open("b_l1.py", "w").write(s)
