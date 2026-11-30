u = open('u18.py').read()
old = "        if MODE == 'e15plan' and npr: e15kinds"
new = """        if M == 20:
            # the kinds: a signing bad at a pure power of 7 (kind 7), or at none (then of kind 11 or 13): the two do not occur together, and the second has at most 28
            p7 = [d for d in divs if set(p for p, q in lib18.ppfac(d)) == {7}]
            k7 = sum(1 for s in idx if any(bad[d][s] for d in p7)); ko = len(idx) - k7
            assert not (k7 and ko), ('Fact E20: the kinds exclude', A, n, 2 * k7, 2 * ko); assert 2 * ko <= 28, ('Fact E20: kinds 11, 13', A, n, 2 * ko)
            exk['multisets with signings of kind 7'] += (k7 > 0); exk['multisets with signings of kind 11 or 13'] += (ko > 0); exk['largest number of kind 11 or 13'] = max(exk['largest number of kind 11 or 13'], 2 * ko)
        if MODE == 'e15plan' and npr: e15kinds"""
assert u.count(old) == 1; u = u.replace(old, new)
u = u.replace("e15kinds = Counter()\n", "e15kinds = Counter(); exk = Counter()\n")
old = "    if MODE == 'e15plan': print('structures met"
new = "    print('the kinds (asserted: never both in one multiset; at most 28 of kind 11 or 13): %s' % dict(exk))\n    if MODE == 'e15plan': print('structures met"
assert u.count(old) == 1; u = u.replace(old, new)
open('u18.py', 'w').write(u)
