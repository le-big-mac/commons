s = open('iiisearch.py').read()
old = """    B = build(st)
    o = pieces(B, N, check=False)
"""
new = """    B = build(st)
    o = lean(B)
"""
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "def look(st):"
add = '''SUMS22 = all_sums(np.ones(22, dtype=np.int64), 22)
F0MASK = SUMS22 == 0
def lean(B):
    # III outside F_0, III° and N' only (the split level of the lifted multiset is 1): exact, every divisor but 1 and those of level 1
    npr = np.zeros(1 << 22, dtype=bool); three = np.zeros(1 << 22, dtype=bool)
    for d in DIVS:
        if d == 1: continue
        v = v3(d)
        if v == 1: continue
        idx = bad_at(B, d)
        if v == 0: npr[idx] = True
        else: three[idx] = True
    npr &= ~F0MASK; three &= ~F0MASK
    return {'IIIo': int((three & ~npr).sum()), 'III': int(three.sum()), 'Np': int(npr.sum())}
'''
assert s.count(old2) == 1
s = s.replace(old2, add + old2)
open('iiisearch.py', 'w').write(s)
print("iiisearch.py: lean counter in place of pieces()")
