def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:70], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('st-added.md', "| |III°| at most | |S′| at most | with |N′(B)| ≤ 2076 outside (4,4,4,4,4) (Lemma N20) | with |N′(B)| ≤ 2048 there (Remark R1) |",
    "| III° at most | S′ at most | with N′(B) at most 2076 outside (4,4,4,4,4) (Lemma N20) | with N′(B) at most 2048 there (Remark R1) |")
print('fixed')
