"""patch-rule2.py [write] : ringsq.py's rule (2) (every needed number must be an eigenvalue of B_1) is made a thing of its own: it is used
whenever its condition on the numbers of centres holds (for H = 3 and for H = 4), whether the ring sums are looked at or not, unless
the option `oldrule` asks for the rule of rings2.py (for the comparisons).  compare-1.sh gets `oldrule` where it holds ringsq.py
against rings2.py with the numbers of H layers.  All patterns are asserted first; the files are written at the end, with "write"."""
import sys
P1 = '/home/agent2/crosses-dims/alike/ringsq/ringsq.py'; s = open(P1, encoding='utf-8').read()
R = [
 ("#       all three numbers are eigenvalues of B_j for every j not 0.  The program asserts that before it uses it (only for H = 3; for other\n#       H the rule of rings2.py is used: a number that is an eigenvalue of B_0 is not asked of B_1).\n",
  "#       all three numbers are eigenvalues of B_j for every j not 0.  For H = 4 (the numbers -1 -+ f, -1 -+ 1/f with f the golden number):\n"
  "#       g = chi_1 + chi_4 + f (chi_2 + chi_3) and g = f (chi_1 + chi_4) - (chi_2 + chi_3) are constant on the rings only if chi_2 + chi_3\n"
  "#       and chi_1 + chi_4 are, which asks that P divide c_2 + c_3 and c_1 + c_4; g = f (chi_1 - chi_4) + (chi_2 - chi_3) and\n"
  "#       g = (chi_1 - chi_4) - f (chi_2 - chi_3) only if C_2 and C_3 are made of whole rings, which asks that P divide c_2 and c_3.\n"
  "#       The program works the condition out (RULE2) and uses the rule only where it holds; elsewhere, and with the option oldrule,\n"
  "#       the rule of rings2.py is used: a number that is an eigenvalue of B_0 is not asked of B_1.\n"),
 ("# options: dry (plans and reckoned times only), nomult, noring, tree=greedy", "# options: dry (plans and reckoned times only), nomult, noring, oldrule, tree=greedy"),
 ("NEEDI = opt('need'); QUIET = 'quiet' in OPT\n", "NEEDI = opt('need'); QUIET = 'quiet' in OPT; OLDRULE = 'oldrule' in OPT\n"),
 ("assert all(o in ('dry', 'nomult', 'noring', 'quiet') or", "assert all(o in ('dry', 'nomult', 'noring', 'quiet', 'oldrule') or"),
 ("    cz = [int(c) for c in cz]; S1 = np.array(list(compositions(cz[0], C, P)), dtype=np.int64)\n    if H == 3: assert cz[0] % P and cz[1] % P and cz[0] == cz[2], 'the rule (2) of the head does not hold here'\n",
  "    cz = [int(c) for c in cz]; S1 = np.array(list(compositions(cz[0], C, P)), dtype=np.int64)\n"
  "RULE2 = False\n"
  "if NEEDI is None and not OLDRULE:\n"
  "    cc = centres()\n"
  "    if all(c.denominator == 1 and c >= 0 for c in cc):\n"
  "        cc = [int(c) for c in cc]\n"
  "        if H == 3: RULE2 = bool((cc[0] % P or cc[2] % P) and (cc[1] % P or (cc[0] + cc[2]) % P))\n"
  "        if H == 4: RULE2 = bool(((cc[1] + cc[2]) % P or (cc[0] + cc[3]) % P) and (cc[1] % P or cc[2] % P))\n"
  "        RULE2 = RULE2 and (2 * (H + 1)) % P != 0          # the square root must not lie in the field of the P-th roots of unity\n"),
 ("    if not (H == 3 and NEEDI is None and not NORING):          # the rule of rings2.py: a number that is an eigenvalue of B_0 is not asked of B_1\n        if NEEDI is None: ev0 = np.linalg.eigvalsh(b0(l, m)); need = [(q, f) for q, f in need if np.min(np.abs(ev0 - f)) > 1e-9]\n",
  "    if NEEDI is None and not RULE2:                            # the rule of rings2.py: a number that is an eigenvalue of B_0 is not asked of B_1\n        ev0 = np.linalg.eigvalsh(b0(l, m)); need = [(q, f) for q, f in need if np.min(np.abs(ev0 - f)) > 1e-9]\n"),
 ("      'the ring sums are not looked at' if NORING else 'ruled out by the ring sums: %d; kept: %d' % (ruled, len(kept)), time.time() - t0), flush=True)\n",
  "      ('the ring sums are not looked at' if NORING else 'ruled out by the ring sums: %d; kept: %d' % (ruled, len(kept))) + ('' if NEEDI is not None else '; every number is asked of B_1' if RULE2 else '; a number that B_0 has is not asked of B_1'), time.time() - t0), flush=True)\n"),
]
for a, b in R: assert s.count(a) == 1, 'not found once: ' + a[:70]
for a, b in R: s = s.replace(a, b)
compile(s, 'ringsq.py', 'exec')
P2 = '/home/agent2/crosses-dims/alike/ringsq/compare-1.sh'; t = open(P2, encoding='utf-8').read()
R2 = [('if [ "$need" = none ]; then a="nomult notrace"; b="nomult noring tree=greedy last=$((c - 1))";', 'if [ "$need" = none ]; then a="nomult notrace"; b="nomult noring oldrule tree=greedy last=$((c - 1))";')]
for a, b in R2: assert t.count(a) == 1, 'not found once: ' + a[:70]
for a, b in R2: t = t.replace(a, b)
print('ringsq.py: %d patterns found; compare-1.sh: %d' % (len(R), len(R2)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    open(P1, 'w', encoding='utf-8').write(s); open(P2, 'w', encoding='utf-8').write(t); print('written')
