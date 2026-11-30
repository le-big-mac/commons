# one-off edit: make m_row2.py from the copy of m_row.py (second version: my own sharper numbers for Lemma S44, and a
# mode "b44" in which every built multiset is (4,4,4,4,4) at 5)
s = open("m_row2.py").read()
a = '        chk(nS <= 224, "S44: > 224", nS)\n'
assert s.count(a) == 1
s = s.replace(a, a + '        chk(nS <= 160, "referee E1: > 160 under (4,4,4,4,4)", nS)\n        if not two: chk(nS <= 44, "referee E1: > 44 for the other positions", nS, kY, kZ)\n        chk(nS + nN <= 2338, "referee E1: > 2338", nS + nN)\n')
b = '    if u < 0.6:\n'
assert s.count(b) == 1
s = s.replace(b, '    if u < 0.6 or mode == "b44":\n')
c = 'elif mode == "built":\n'
assert s.count(c) == 1
s = s.replace(c, 'elif mode in ("built", "b44"):\n')
s = s.replace("# usage: m_row.py seed seconds mode     mode: named | built | climbS | climbT", "# usage: m_row2.py seed seconds mode     mode: named | built | b44 | climbS | climbT   (second version: see m_edit.py)")
open("m_row2.py", "w").write(s)
print("edited")
