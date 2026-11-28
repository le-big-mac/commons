s = open("systest.py").read()
a = """    if KF - N < d['Wnon'] - d['X']: stats['thm_a'] += 1; print("THEOREM 1 FAILS (first inequality)", primes, classes)
"""
b = a + """    if KF - N == d['Wnon'] - d['X']: stats['eqthm'] = stats.get('eqthm', 0) + 1
"""
assert a in s; s = s.replace(a, b)
a2 = """print("  N = W_ind - LB_lex in", stats['eqLB'],"""
b2 = """print("  equality K_fam - N = W_non - X(G) (first inequality of Theorem 1) in", stats.get('eqthm', 0), "systems with a shared element")
""" + a2
assert a2 in s; s = s.replace(a2, b2)
open("systest_eq.py", "w").write(s); print("written systest_eq.py")
