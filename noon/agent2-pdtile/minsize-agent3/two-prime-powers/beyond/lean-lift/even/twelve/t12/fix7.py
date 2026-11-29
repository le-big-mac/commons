"""last edits: the fourteen-element count in parts 0 and 7; titles of the small tests and the Remark B' line in mkpart3.py; the fourteen block in assemble.py"""
p = open('part4567.md').read()
old = 'I stopped\n  here, as the brief says.'
assert old in p
p = p.replace(old, 'One count was made for\n  fourteen elements (`t14ex.py`, `fourteen.out`; the first multiset recounted by a second path, `t14re.py`,\n'
  '  `fourteen-recount.out`; the lines stand at the end of this part): the brief\'s ten-element multiset A on Z_45, put\n'
  '  into the class 0 modulo 3 as 3A, with two pairs of equal elements in the classes 1 and 2 modulo 3, both pairs in one\n'
  '  class modulo 5 (3-split (10,2,2); classes (6,2,2,2,2) modulo 5), on Z_135. Its count is a lower bound for β(14) and\n'
  '  nothing more. Q3 prints 0.2449 as the largest share that its searches met for fourteen elements; I know no other\n'
  '  value (I opened none of the other texts, and searched nothing). I stopped here, as the brief says.')
open('part4567.md', 'w').write(p)
q = open('part0.md').read()
old = '- **Fourteen elements:** not done; part 7 says what the method would need and where it is too coarse.'
assert old in q
q = q.replace(old, old + ' A by-product, a count\n  and not a theorem: @@FOURTEEN@@. (Q3 prints 0.2449 as the largest share its searches met for fourteen elements; this\n  count is above it; I know no other value.)')
open('part0.md', 'w').write(q)
m = open('mkpart3.py').read()
for a, b in (("'**(8.11) directly** (`t12small.py r11`):'", "'**(8.11) directly** (`t12small.py r11`; \"largest met\" is the largest |N| met; allowed 94):'"),
             ("(`t12small.py nine`; (a) and (b) asserted on every multiset):'", "(`t12small.py nine`; (a) and (b) asserted on every multiset; \"largest met\": the largest number of bad signings, the largest number of bad signings with a sum other than ±3 (allowed 30), the largest sum of the two (allowed 126)):'"),
             ("'**Lemma 7s directly** (`t12small.py seven`):'", "'**Lemma 7s directly** (`t12small.py seven`; asserted: the counts by sum, and \"sum ±3\" = \"bad at a power of 3\"; \"largest met\": the largest numbers of bad signings with sum ±3 (allowed 20), with sum ±1 or ±5 (allowed 6), with sum ±7 (allowed 2)):'"),
             ("every common divisor d, not only those of III):'", "every common divisor d, not only those of III; \"largest met\": the largest number of pairs bad at a common divisor whose sums do not add up to 0, for five and five elements (allowed 32) and for seven and five (allowed 128)):'")):
    assert a in m; m = m.replace(a, b)
old = "out.append('By 3-split, over these runs (signings of 4096):\\n')"
assert old in m
m = m.replace(old, "rb = [(r[0], r[3].get(\"multisets with exactly 154 on which Remark B' was checked\", 0)) for r in runs]\n"
  "out.append('Remark B′ (a multiset with exactly 154 has 3-split (8,2,2) and its class of four modulo 5^(i_1) is P ∪ P′) was added to the program after the first three runs; it was asserted on every multiset with exactly 154 of the later runs: %d multisets (%s), and on the multiset of the brief.\\n' % (sum(x[1] for x in rb), ', '.join('%d in `%s`' % (x[1], x[0]) for x in rb if x[1])))\n" + old)
open('mkpart3.py', 'w').write(m)
a = open('assemble.py').read()
old = "out += ('\\n**Files**"
assert old in a
a = a.replace(old, "out += '\\n**The counts for fourteen elements** (the lines of `fourteen-recount.out`, then of `fourteen.out`):\\n\\n```\\n' + open('fourteen-recount.out').read() + open('fourteen.out').read() + '```\\n'\n" + old)
old = "p0 = open('part0.md').read().replace('@@MINUTES@@', minutes).replace('@@TESTLINE@@', line)"
assert old in a
a = a.replace(old, "s14 = [l for l in open('fourteen-recount.out').read().splitlines() if l.startswith('SUMMARY: ')][0][9:]\n" + old + ".replace('@@FOURTEEN@@', s14)")
a = a.replace("`t12ex15.py`, `mkpart3.py`", "`t12ex15.py`, `t14ex.py`, `t14re.py`, `mkpart3.py`").replace("`fix5.py`, `fix6.py`, `addb.py`, `edit15.py`", "`fix5.py`, `fix6.py`, `fix7.py`, `addb.py`, `edit15.py`").replace("`small-*.out`, `examples.out`,", "`small-*.out`, `examples.out`, `fourteen.out`, `fourteen-recount.out`,")
open('assemble.py', 'w').write(a); print('ok')
