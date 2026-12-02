p = 'parts/part1.md'; s = open(p).read()
old = "Fact K (i); Fact 5; Fact II12; Fact W8; Remark W (1).* Let X (twelve elements)"
assert s.count(old) == 1
s = s.replace(old, "Fact K (i); Fact 5; Fact II12; Fact W8; Remark W (1); for the side clause on |II(X) \\ F_0(X)| ≤ 112 alone, the last sentence of R1264's Lemma A22 (C2b).* Let X (twelve elements)")
open(p, 'w').write(s)
p = 'hc.py'; s = open(p).read()
old = "best['(6,4,2,2,2)'] = max(vals.values()); assert best['(6,4,2,2,2)'] == 3584 == vals[(4, 0)]"
assert s.count(old) == 1
s = s.replace(old, old + "\nassert sum(1 for v in vals.values() if v == 3584) == 1")
open(p, 'w').write(s)
p = 'hc.py'; s = open(p).read()
old = "print('all assertions hold')"
assert s.count(old) == 1
s = s.replace(old, "assert E + 66912 + 16400 + 17440 == 483288 < 483664 and 11008 + 3 * 48 == 11152\n" + old)
open(p, 'w').write(s)
