# edit_p2b.py -- second edit of p2_families.py: the cover of the sizes above 600 is asserted: the rows of the families
# are pairwise different, have no class of one element, are exactly the rows that part (P3) leaves (hand_lib.case_of
# is None), and for sizes up to 1100 the set of the family rows equals the set of all such first splits of the size.
s = open('p2_families.py', encoding='utf-8').read()
a = "import tail_lib as tl\n"
assert s.count(a) == 1
s = s.replace(a, a + "import hand_lib as hl\n")
a = """        assert sps[0] == m - sum(key) and tl.heavy(sps) and sps[0] > 400
"""
b = """        assert sps[0] == m - sum(key) and tl.heavy(sps) and sps[0] > 400
        assert sps not in seen_sp and min(sps) >= 2 and tl.parity_ok(sps) and hl.case_of(sps) is None
        seen_sp.add(sps)
"""
assert s.count(a) == 1
s = s.replace(a, b)
a = """    top = {}
    topex = {}
"""
b = """    seen_sp = set()
    top = {}
    topex = {}
"""
assert s.count(a) == 1
s = s.replace(a, b)
a = """    if is_first:
        allproof &= okall
"""
b = """    if is_first:
        allproof &= okall
    if m <= 1100:
        left = set(sp for sp in tl.splits(m) if tl.parity_ok(sp) and hl.case_of(sp) is None)
        nall = sum(1 for sp in tl.splits(m) if tl.parity_ok(sp))
        assert left == seen_sp
        print('m = %d: COVER: %d first splits; %d fall under exactly one family of (P2), the %d others under exactly one case of (P3)' % (
            m, nall, len(seen_sp), nall - len(seen_sp)))
"""
assert s.count(a) == 1
s = s.replace(a, b)
open('p2_families.py', 'w', encoding='utf-8').write(s)
print('edited')
