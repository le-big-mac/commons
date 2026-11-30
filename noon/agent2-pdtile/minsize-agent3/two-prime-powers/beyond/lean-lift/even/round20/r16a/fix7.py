s = open('r0.md').read()
old = "2208 is the number of the best multiset's class of sixteen (1872 + 336), which is why that class is not a best sixteen: a best sixteen has its 2348 as 2208 + 4 + 136, and the 136 are its N′, which W cannot use."
new = "2208 is the number of the best multiset's class of sixteen (1872 + 336, with N′ of the class empty); a best sixteen has its 2348 as 1872 + 336 + 4 + 136 (T16's Corollary D16), and its 136 signings of N′ are not counted in X_W unless they lie in II or III of the class as well: for W the class of the record is as good as a best sixteen up to the 4·s_C, and that is traded away."
assert s.count(old) == 1; s = s.replace(old, new)
old = "(the structure of every record of the brief)"
new = "(the structure modulo 5 of the three records that the brief describes)"
assert s.count(old) == 1; s = s.replace(old, new)
open('r0.md', 'w').write(s)
