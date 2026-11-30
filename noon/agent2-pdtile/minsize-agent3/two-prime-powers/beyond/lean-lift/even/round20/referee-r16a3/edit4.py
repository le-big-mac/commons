# one-off edit of my own row20.py (third form) and famtest.py: a second claim of the referee's (E) is asserted:
# a class of sixteen with 3-split (10,4,2) and NO live level of 5 has X_W <= 1680 + 480 = 2160.
p = 'row20.py'
s = open(p).read()
old = '''def nprime(Bl, n):'''
new = '''def has_live(Bl, n, p):
    """is some level of p live for the list Bl (a class modulo p^(i-1) meeting all p classes modulo p^i)?"""
    for i in range(1, vp(n, p) + 1):
        groups = {}
        for b in Bl:
            groups.setdefault(b % p ** (i - 1), set()).add(b % p ** i)
        if any(len(v) == p for v in groups.values()):
            return True
    return False

def nprime(Bl, n):'''
assert s.count(old) == 1
s = s.replace(old, new)
old = '''    # A, A' and the maps eta, eta'
'''
new = '''    if splitC == (10, 4, 2) and not has_live(C, n, 5):
        chk(XW <= 2160, "REFEREE'S CLAIM (E): C of 3-split (10,4,2) without a live level of 5 has X_W > 2160")
        out['XW1042nolive'] = XW
    # A, A' and the maps eta, eta'
'''
assert s.count(old) == 1
s = s.replace(old, new)
open(p, 'w').write(s)
p = 'famtest.py'
s = open(p).read()
old = '''        if o['BAD'] > best[0]: best = (o['BAD'], n, sorted(B))
'''
new = '''        if o['BAD'] > best[0]: best = (o['BAD'], n, sorted(B))
        if 'XW1042nolive' in o:
            note['C (10,4,2) without a live level of 5: multisets'] += 1
            note['C (10,4,2) without a live level of 5: largest X_W'] = max(note['C (10,4,2) without a live level of 5: largest X_W'], o['XW1042nolive'])
        if o['splitC'] == (10, 4, 2):
            note['C (10,4,2): largest X_W'] = max(note['C (10,4,2): largest X_W'], o['XW'])
'''
assert s.count(old) == 1
s = s.replace(old, new)
open(p, 'w').write(s)
print("row20.py: third form; famtest.py: two more notes")
