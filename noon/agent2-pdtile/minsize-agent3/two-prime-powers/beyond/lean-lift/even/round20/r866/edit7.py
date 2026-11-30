def rep(fn, old, new):
    s = open(fn).read(); assert s.count(old) == 1, (fn, old[:40], s.count(old)); open(fn, 'w').write(s.replace(old, new))
rep('r3b.md', "(random 3-trees with five moduli parts, built shapes", "(random 3-trees, the parts prime to 3 from pools of one to five residues; built shapes")
rep('r3b.md', "4544 MET (the nine built triples and in the random part; 34 random triples at 4000 or more)", "4544 MET (the nine built triples; in the random part 34 triples at 4000 or more)")
rep('r7.md', "I did not compute that number, and the classes of ten", "for (8,8,4) one line of arithmetic, NOT written out as a proof and NOT tested, gives 6·(8·70 + 8·24) = 4512 for III in place of T20's 4896 (two levels a < a′: 8 signings with all 70 of the other class, 8 with at most 24), a lead for that row and no more; the classes of ten")
print('edits done')
rep('r3c.md', "a structure (4,4,4,4,2,2) of 7", "the structure (4,4,4,2,2,2,2) of 7")
rep('r3c.md', "2178 MET; 2076 from above only (largest met without a heavy list: see below)", "2178 MET; 2076 from above only")
rep('r7.md', "a lead for that row and no more;", "a lead for that row and no more (with it T20's row (8,8,4) would read 26656 + 1120 + 4512 + 2178 = 34466, still 32 above);")
