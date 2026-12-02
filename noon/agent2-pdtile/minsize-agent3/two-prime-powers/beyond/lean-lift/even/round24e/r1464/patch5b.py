"""R1464: the report of the fifth form prints the two added maxima (pairs of the large class of X with Y) on lines of their own."""
p = 't_pairs24.py'; s = open(p).read()
a = "    for k in sorted(k for k in stats if k not in ('n', 'cases', 'model')):\n"
b = ("    extra = [k for k in stats if k.startswith('PP(X_10') or k.startswith('pairs of (X_')]\n"
     "    for k in sorted(extra):\n"
     "        v = stats[k]; print('  fifth form: %-72s largest met %4d (the number of the texts %4d) on Z_%d %s with Y = %s%s' % (k, v[0], v[2], v[3], v[4], v[5], ('; the larger set of R1064\\'s Lemma A there: %d' % v[6]) if v[6] else ''))\n"
     "    for k in sorted(k for k in stats if k not in ('n', 'cases', 'model') and k not in extra):\n")
assert s.count(a) == 1
s = s.replace(a, b); open(p, 'w').write(s); print('report patched')
