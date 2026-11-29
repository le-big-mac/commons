s = open('mkpart3.py').read()
a = "        'unif': 'uniformly random residues',\n"; assert s.count(a) == 1
s = s.replace(a, a + "        'sq': 'the family of the run `main` on moduli divisible by 121 or by 169 (second levels of 11 and of 13; `test15sq.py`)',\n")
a = "in ('eq', 'main', 'y', 'h7', 'other', 'tree', 'unif')]"; assert s.count(a) == 1
s = s.replace(a, "in ('eq', 'main', 'y', 'h7', 'other', 'tree', 'unif', 'sq')]")
a = "P('By 3-split, over these runs"; assert s.count(a) == 1
s = s.replace(a, "for k in keys15:\n    r = runs[k]\n    if r['mode'] == 'sq': P('In the run `%s` (moduli with 121 or 169) the values of |N_11| met, with the number of multisets: %s; of |N_13|: %s.' % (k, ', '.join('%s in %d' % kv for kv in r['N11_values'].items()), ', '.join('%s in %d' % kv for kv in r['N13_values'].items()))); P()\n" + a)
open('mkpart3.py', 'w').write(s)
