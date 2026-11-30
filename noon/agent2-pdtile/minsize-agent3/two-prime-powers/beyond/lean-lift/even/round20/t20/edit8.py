p = 'assemble.py'; s = open(p).read()
old = "import os\nSUB['NOW'] = os.environ['NOWUTC']\n"
new = old + "SUB['TRADE'] = '; '.join('%s: %d' % (nm(k), t.LIMIT - t.row(k)[0] - t.row(k)[2]) for k, v in order if v > t.LIMIT)\n"
assert old in s; open(p, 'w').write(s.replace(old, new))
p = 'part7.md'; s = open(p).read()
old = "- **Lemma N20 (c) is crude**"
new = "- *What a trade would have to give* (a lead, nothing proved): with E and the bound for III of the table, a row closes if |S′| + |N′(B)| is at most 34434 − E − III, that is @@TRADE@@. N′ alone can be 2178, so for (16,2,2), (10,6,4) and (8,6,6) a bound for S′ and N′ together cannot do it without a better III (or III in the trade), while for (12,4,4) and (8,8,4) it could. The signings of E, S′ and N′(B) are those bad at divisors d with v_3(d) ≤ j_0; they depend only on B modulo 3^(j_0)·m (m the part of n prime to 3), a multiset whose 3-tree has one level.\n" + old
assert old in s; open(p, 'w').write(s.replace(old, new)); print('trade lead added')
