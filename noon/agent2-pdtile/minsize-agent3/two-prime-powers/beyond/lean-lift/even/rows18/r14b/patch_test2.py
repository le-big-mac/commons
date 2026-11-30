s = open('test_r14b.py').read()
a = "def m0part(n):"
b = '''def all_live(A_, d):
    """every level of d is live for the multiset A_ (some group at that level has all its subclasses occupied)"""
    for p, q in lib18.ppfac(d):
        groups = {}
        for x in A_: groups.setdefault(x % (q // p), set()).add(x % q)
        if not any(len(v) == p for v in groups.values()): return False
    return True
def active(A_, n):
    """the e' > 1 prime to 3 all of whose levels are live for A_ and at which a signing of A_ outside sum 0 is bad"""
    Asg = lib18.signs(len(A_)); nzA = Asg.sum(axis=1, dtype=np.int64) != 0; out = []
    for d in lib18.divisors(n):
        if d % 3 and d > 1 and all_live(A_, d) and (lib18.bad_at(A_, d, Asg) & nzA).any(): out.append(d)
    return out
def m0part(n):'''
assert a in s; s = s.replace(a, b, 1)
a = "    tot = 2 * int(bad.sum())\n    if K:\n"
b = '''    tot = 2 * int(bad.sum())
    act = sorted(set(active(list(C), n)) | set(active(list(C) + list(P), n)) | set(active(list(C) + list(Q), n)))
    assert all(m0 % d == 0 for d in act), 'the active divisors divide m_0 (F2, F3)'
    Kc = all((P[0] - P[1]) % d == 0 and (Q[0] - Q[1]) % d == 0 for d in act)
    assert Kc or not K
    KP = (P[0] - P[1]) % m0 == 0; KQ = (Q[0] - Q[1]) % m0 == 0
    if KP or KQ: assert nS0 == 0, "Remark 2': half of (K) puts S_0 into N'(B)"
    if (KP or KQ) and not np.any(VC & NpC): assert nXN == 0 and tot <= 8974, "Remark 2'"
    if Kc:
        assert nXN == 0 and nS0 == 0, 'under (K0): X_N empty, S_0 in N\\'(B)'
        assert tot <= 8974, ('Theorem 2 with (K0)', tot)
    if K:
'''
assert a in s; s = s.replace(a, b, 1)
a = "    key = 'K' if K else 'notK'\n"
b = "    key = 'K' if K else ('K0 only' if Kc else 'neither')\n"
assert a in s; s = s.replace(a, b, 1)
s = s.replace("    return dict(tot=tot, R=nR,", "    mx(key + ' V(C) meets N\\'(C)', 2 * int((VC & NpC).sum()))\n    return dict(Kc=Kc, act=act, tot=tot, R=nR,", 1)
s = s.replace("nK += o['K'];", "nK += o['K']; nKc += o['Kc'];").replace("k = 0; nK = 0;", "k = 0; nK = 0; nKc = 0;")
s = s.replace("print('of them with (K): %d; with S(C) not empty: %d' % (nK, nSCpos))", "print('of them with (K): %d; with (K0): %d; with S(C) not empty: %d' % (nK, nKc, nSCpos))")
open('test_r14b.py', 'w').write(s)
print('patched', s.count('Kc'))
