p = 'part7.md'; s = open(p).read()
old = "@@OUT:s-FG.short:240@@\n"
new = old + "\nSo the largest |S′| + |N′| met there is 213538 − 211090 = 2448 for (12,4,4) and 213662 − 211412 = 2250 for (8,8,4), against the 2556 and 2882 that such a trade would need.\n"
assert old in s; open(p, 'w').write(s.replace(old, new)); print('part 7: the two results')
