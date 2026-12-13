# patches/plain-reader-reckon.py : the plain reader's points that touch reckon.py.  Every pattern is looked for first.
P = '/home/agent2/hales/reckon.py'; s = open(P, encoding='utf-8').read()
REPS = [
# rows in page order; plainer words
("add('I', 7, 'exact', 'one pound four ounces, the middle rate, are twenty ounces', 20, 1 * OZ_LB + 4)\nadd('I', 6, 'round', '5616 square inches are 39 square feet', 39, F(5616, 144), 1)",
 "add('I', 6, 'round', '5616 square inches are 39 square feet', 39, F(5616, 144), 1)"),
("add('I', 7, 'round', 'twenty ounces of water are 34 cubic inches', 34, cu(20), 1)",
 "add('I', 7, 'exact', 'one pound four ounces, the middle rate of page 5, are the twenty ounces of page 7', 20, 1 * OZ_LB + 4)\nadd('I', 7, 'round', 'twenty ounces of water are 34 cubic inches', 34, cu(20), 1)"),
("add('I', 8, 'exact', 'a sunflower of 3 pounds wasted 2 pounds 4 ounces in drying: 3/4 of its weight', F(3, 4), F(2 * OZ_LB + 4, 3 * OZ_LB))\nadd('I', 9, 'exact', 'a fourth part solid: the sap a third part faster, 45 1/3 inches in twelve hours for 34', F(136, 3), 34 / (1 - F(1, 4)))\nadd('I', 8, 'exact', '34 cubic inches through a stem of one square inch: 34 inches in twelve hours, if the stem were hollow', 34, F(34, 1))",
 "add('I', 8, 'exact', '34 cubic inches through a stem of one square inch: 34 inches in twelve hours, if the stem were hollow', 34, F(34, 1))\nadd('I', 8, 'exact', 'a sunflower of 3 pounds wasted 2 pounds 4 ounces in drying: 3/4 of its weight', F(3, 4), F(2 * OZ_LB + 4, 3 * OZ_LB))\nadd('I', 9, 'exact', 'a fourth of the stem solid, so the sap a third faster: 45 1/3 inches in twelve hours where 34 would do', F(136, 3), 34 / (1 - F(1, 4)))"),
("add('I', 11, 'round', '1/50 to 1/165 is \"as 50 : 15\"', 15, 50 / F(165, 50), 1, 'the second term')", "add('I', 11, 'round', 'the man\\'s 1/50 to the plant\\'s 1/165 is \"as 50 : 15\"', 15, 50 / F(165, 50), 1, 'the second term')"),
("add('I', 11, 'round', 'perspirations as 3 1/3 : 1 and heats as 2 : 1, so the pores \"as 16 : 1\"', 16, F(10, 3) / 2, F(1, 3), 'the sum gives 1 2/3 : 1')",
 "add('I', 11, 'round', 'the man loses 3 1/3 times as much and is twice as warm, so his pores must be to the plant\\'s \"as 16 : 1\"', 16, F(10, 3) / 2, F(1, 3), 'the sum gives 1 2/3 : 1')"),
# at odds: no nested brackets; one way of reckoning the apples; the fifteenth
("'gives %s : 1, that is 1 2/3; a guess: 1.6 written without its point (the type shows no gap where a point stood)' % show(F(10, 3) / 2))",
 "'gives %s : 1, that is 1 2/3; a guess: 1.6 written without its point, though the type shows no gap where a point stood' % show(F(10, 3) / 2))"),
("'as printed the apples equal the leaves; with 1/4, by the day: the two apples %s of the twelve leaves; one apple as %s leaves' % (show((F(1, 4) / 2) / (F(3, 4) / 3)), show(12 * (F(1, 4) / 2 / 2) / (F(3, 4) / 3))))",
 "'as printed the apples took as much in two days as the leaves in three, %s times as much by the day; with 1/4 a third as much, and by the day %s: one apple as %s leaves' % (show((F(3, 4) / 2) / (F(3, 4) / 3)), show((F(1, 4) / 2) / (F(3, 4) / 3)), show(12 * (F(1, 4) / 2 / 2) / (F(3, 4) / 3))))"),
("'a fifteenth of the leaves\\' share, where the text has a sixth: %s' % show((F(4, 5) - F(3, 4)) / F(3, 4)))", "'a fifteenth of the leaves\\' share (%s), where the text has a sixth' % show((F(4, 5) - F(3, 4)) / F(3, 4)))"),
# a second caution: how much leaf a sunflower of today carries (one source, another kind of plant)
("apple_d = [2.5, 3.0, 3.5]\nprint('   (c) his own words",
 "CUT_TODAY = dict(cm2=[2001.11, 2594.68], widest=4340.47, height=[128.60, 151.31], stem_mm=[12.55, 14.30])          # Tomasi and others 2024, a single-stemmed cut sunflower at two sites; the widest spacing (10 plants the square metre)\n"
 "hales_stem_mm = 2 * math.sqrt(1 * 645.16 / math.pi)\n"
 "X.update(cut_lo=min(CUT_TODAY['cm2']) / 1e4, cut_hi=max(CUT_TODAY['cm2']) / 1e4, cut_widest=CUT_TODAY['widest'] / 1e4, cut_h_lo=min(CUT_TODAY['height']), cut_h_hi=max(CUT_TODAY['height']), cut_stem_lo=min(CUT_TODAY['stem_mm']), cut_stem_hi=max(CUT_TODAY['stem_mm']), hales_stem_mm=hales_stem_mm,\n"
 "         both_over_cut_lo=m2 / 2 / (CUT_TODAY['widest'] / 1e4), both_over_cut_hi=m2 / 2 / (min(CUT_TODAY['cm2']) / 1e4), slip_over_cut_lo=m2 / 4 / (CUT_TODAY['widest'] / 1e4), slip_over_cut_hi=m2 / 4 / (min(CUT_TODAY['cm2']) / 1e4))\n"
 "print('   (a caution, not a check) a single-stemmed cut sunflower of today, %.0f to %.0f cm high with a stem %.1f to %.1f mm thick, carries %.2f and %.2f m2 of leaf at two sites (%.2f at the widest spacing): Hales\\'s %.2f m2 by both faces is %.1f to %.1f times that, his %.2f by the slip %.1f to %.1f times; his stem (a square inch in its cut) was %.0f mm thick' % (X['cut_h_lo'], X['cut_h_hi'], X['cut_stem_lo'], X['cut_stem_hi'], X['cut_lo'], X['cut_hi'], X['cut_widest'], m2 / 2, X['both_over_cut_lo'], X['both_over_cut_hi'], m2 / 4, X['slip_over_cut_lo'], X['slip_over_cut_hi'], hales_stem_mm))\n"
 "apple_d = [2.5, 3.0, 3.5]\nprint('   (c) his own words"),
# the man: where the difference comes from
("food = F(22, 3 * OZ_LB) / F(69, 160 * OZ_LB)\n",
 "skin_factor = 25 * G_OZ / SKIN; surf_factor = dubois / man_m2\n"
 "print('   where the difference lies: today\\'s skin and lungs together are %.0f grams, %.1f ounces, against Keill\\'s 31; Hales\\'s share for the skin (25 ounces) is %.2f times today\\'s, and today\\'s man has %.2f times his surface: %.2f times together' % (SKIN + LUNGS, (SKIN + LUNGS) / G_OZ, skin_factor, surf_factor, skin_factor * surf_factor))\n"
 "food = F(22, 3 * OZ_LB) / F(69, 160 * OZ_LB)\n"),
("X.update(man_m2=man_m2, dubois=dubois,", "X.update(skin_factor=skin_factor, surf_factor=surf_factor, today_both_oz=(SKIN + LUNGS) / G_OZ, man_m2=man_m2, dubois=dubois,"),
]
for a, b in REPS: assert s.count(a) == 1, a[:90]
for a, b in REPS: s = s.replace(a, b)
open(P, 'w', encoding='utf-8').write(s); print('reckon.py: %d changes' % len(REPS))
