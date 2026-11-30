import re
s = open('rf_lib.py').read()
old_start = s.index("        else:\n            # v < j or no split level")
old_end = s.index("    out = dict(j=j")
new = "        else:\n            below |= b      # 0 < v < j, or no split level: Lemma T's first case says these are bad at d / 3^v\n"
s = s[:old_start] + new + s[old_end:]
s = s.replace("    III = np.zeros(1 << m, dtype=bool)\n    for d in divisors(n):", "    III = np.zeros(1 << m, dtype=bool)\n    below = np.zeros(1 << m, dtype=bool)\n    for d in divisors(n):")
s = s.replace("               a_f0=f0, a_N=N, a_II=II, a_III=III)", "               a_f0=f0, a_N=N, a_II=II, a_III=III, below_not_in_N=int((below & ~N).sum()))")
open('rf_lib.py','w').write(s)
