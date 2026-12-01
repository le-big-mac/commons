s = open('exh1422.py').read()
old = "def rgs(k, mx):"
new = '''FILTER = len(sys.argv) > 3 and sys.argv[3] == 'filter'
# the pairs of the tree: C_14 = the class modulo 3 with seven pairs; in it C_10 = the class modulo 9 with five pairs, Q and Q' the two others
c3 = Counter(a % 3 for a in r81); big3 = max(c3, key=c3.get); assert c3[big3] == 7
c9 = Counter(a % 9 for a in r81 if a % 3 == big3); big9 = max(c9, key=c9.get); assert c9[big9] == 5 and len(c9) == 3
C10_idx = [i for i, a in enumerate(r81) if a % 3 == big3 and a % 9 == big9]
Q_idx = [[i for i, a in enumerate(r81) if a % 3 == big3 and a % 9 == q] for q in c9 if q != big9]; assert all(len(q) == 1 for q in Q_idx)
U_idx = C10_idx + Q_idx[0]; U2_idx = C10_idx + Q_idx[1]; skipped = 0
def rgs(k, mx):'''
assert old in s; s = s.replace(old, new, 1)
old = "    if idx % parts != part: continue\n"
new = old + '''    if FILTER and len(set(g[i] for i in U_idx)) < 5 and len(set(g[i] for i in U2_idx)) < 5:
        skipped += 1; continue       # neither C_10 u Q nor C_10 u Q' meets all five residues: no signing of N' for them on Z_405 (m_Q = 0)
'''
assert old in s; s = s.replace(old, new, 1)
old = "print('part', part, 'of', parts, ': partitions', tot, ', multisets counted', cnt,"
new = "print('filter (only the placements in which C_10 u Q or C_10 u Q\\' meets all five residues):', FILTER, '; left out by it:', skipped)\nprint('part', part, 'of', parts, ': partitions', tot, ', multisets counted', cnt,"
assert old in s; s = s.replace(old, new, 1)
s = s.replace('usage: exh1422.py PART PARTS"""', '''usage: exh1422.py PART PARTS [filter]
With "filter" only the placements are counted in which C_10 u Q or C_10 u Q' (twelve elements each) meets all five residues modulo 5;
for the others m_Q = 0 on Z_405 (a union of twelve elements has a signing of N' there only with five even sizes >= 2), and the bound
8430 is Proposition 4 (a) alone.  The multisets left out are not counted; nothing is assumed about those that are counted."""''')
open('exh1422.py', 'w').write(s)
print('edited')
