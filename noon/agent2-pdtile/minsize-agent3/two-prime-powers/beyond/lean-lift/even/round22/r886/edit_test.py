"""one-off edit of test886.py (run through the wrapper; computes nothing): in the family 'special' on moduli with 25, when X' and Y lie
in one class modulo 5, lay X' u Y as one full group (6,2,2,2,2) modulo 25 with Y its class of six (both unions special, case (14,2,2,2,2))"""
s = open('test886.py').read()
old = """    elif shape in ('75', '525'):
        # a second level"""
new = """    elif shape in ('75', '525') and f == 'special' and len(set(r5[8:])) == 1 and rng.random() < 0.6:
        c0 = r5[8]; r5 = r5[:8] + [c0 + 5 * t for t in rng.choice([[1, 1, 2, 2, 3, 3, 4, 4], [1, 1, 2, 2, 3, 3, 4, 0], [1, 1, 1, 1, 2, 2, 3, 4]])] + [c0] * 6
        cols.append((r5, 25)); st['family special with X\\' u Y laid at a second level of 5'] += 1
    elif shape in ('75', '525'):
        # a second level"""
assert s.count(old) == 1
s = s.replace(old, new)
open('test886.py', 'w').write(s); print('test886.py edited')
