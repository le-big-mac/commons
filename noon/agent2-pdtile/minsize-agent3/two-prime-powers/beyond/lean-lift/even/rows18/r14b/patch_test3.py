s = open('test_r14b.py').read()
a = '''    act = sorted(set(active(list(C), n)) | set(active(list(C) + list(P), n)) | set(active(list(C) + list(Q), n)))
    assert all(m0 % d == 0 for d in act), 'the active divisors divide m_0 (F2, F3)'
    Kc = all((P[0] - P[1]) % d == 0 and (Q[0] - Q[1]) % d == 0 for d in act)
'''
b = '''    actC = active(list(C), n); actP = active(list(C) + list(P), n); actQ = active(list(C) + list(Q), n); act = sorted(set(actC) | set(actP) | set(actQ))
    assert all(m0 % d == 0 for d in act), 'the active divisors divide m_0 (F2, F3)'
    # (K0): both pairs congruent modulo the active divisors of C, and P congruent modulo those of C u P or Q modulo those of C u Q
    Kc1 = all((P[0] - P[1]) % d == 0 and (Q[0] - Q[1]) % d == 0 for d in actC)
    Kc2 = all((P[0] - P[1]) % d == 0 for d in actP) or all((Q[0] - Q[1]) % d == 0 for d in actQ)
    Kc = Kc1 and Kc2
    if Kc1: assert nXN == 0, '(K0)(i): X_N empty'
    if Kc2: assert nS0 == 0, '(K0)(ii): S_0 in N\\'(B)'
'''
assert a in s; s = s.replace(a, b, 1)
open('test_r14b.py', 'w').write(s); print('patched')
