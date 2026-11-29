"""adds to t12test.py the assertion of Remark B' (a multiset with exactly 154: the class of four modulo 5^i1 is P u P')"""
p = open('t12test.py').read()
old = "    if nout == 154: stats['multisets with exactly 154 beyond sum 0'] += 1\n"
new = old + ("    if nout == 154:\n"
             "        c3 = {}\n"
             "        for k, b in enumerate(B): c3.setdefault(b % 3 ** j0, []).append(k)\n"
             "        pairs = sorted(k for c in c3.values() if len(c) == 2 for k in c); c5 = {}\n"
             "        for k, b in enumerate(B): c5.setdefault(b % 5 ** i1 if i1 else 0, []).append(k)\n"
             "        four = [sorted(c) for c in c5.values() if len(c) == 4]\n"
             "        if pat != (8, 2, 2) or four != [pairs]: fail(\"exactly 154 without: split (8,2,2) and the class of four modulo 5^i1 is P u P'\", B, n)\n"
             "        stats[\"multisets with exactly 154 on which Remark B' was checked\"] += 1\n")
assert old in p and 'Remark B' not in p
open('t12test.py', 'w').write(p.replace(old, new)); print('ok')
