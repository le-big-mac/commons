s = open('test_row884.py').read()
old = """BEST = (2835, [82, 82, 219, 219, 769, 769, 1083, 1083, 1093, 1093, 1190, 1190, 1830, 1830, 1946, 1946, 2131, 2131, 2307, 2307])"""
new = old + """
C12 = (4725, [135, 135, 650, 650, 1351, 1351, 1627, 1627, 1678, 1678, 1729, 1729, 2655, 2655, 3350, 3350, 3690, 3690, 4320, 4320])   # cand12.py: 33456 (added for the second run)"""
assert old in s; s = s.replace(old, new)
old = """n, B = BEST; b = check(B, n, 'named'); print('the best multiset known: bad outside F_0', b, pieces(B, n), flush=True)"""
new = """n, B = BEST; b = check(B, n, 'named'); print('the brief\\'s multiset: bad outside F_0', b, pieces(B, n), flush=True)
n, B = C12; b = check(B, n, 'named'); print('the built multiset under (12,2,2,2,2): bad outside F_0', b, pieces(B, n), flush=True)"""
assert old in s; s = s.replace(old, new)
old = """    if u < 0.4:
        n, B = BEST; cur = check(B, n, 'walk')"""
new = """    if u < 0.4:
        n, B = BEST if rng.random() < 0.4 else C12; cur = check(B, n, 'walk')"""
assert old in s; s = s.replace(old, new)
old = """the residues modulo 3 are kept);"""
new = """the residues modulo 3 are kept; in the second run also from the built multiset with 33456 on Z_4725);"""
assert old in s; s = s.replace(old, new)
open('test_row884.py', 'w').write(s)
print('edited')
