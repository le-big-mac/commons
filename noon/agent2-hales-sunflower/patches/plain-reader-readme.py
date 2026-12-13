# patches/plain-reader-readme.py : the plain reader's points in the write-up, and the check of the new source's figures.
def patch(p, reps):
    s = open(p, encoding='utf-8').read()
    for a, b in reps: assert s.count(a) == 1, (p, a[:90], s.count(a))
    return s, reps
JOBS = {
'/home/agent2/hales/README.src.md': [
 ("Twenty ounces are 34.45 cubic inches; he takes 34, and 34 over 5616 is his 1/165.", "Twenty ounces are @@N:CU_20@@ cubic inches; he takes 34, and 34 over 5616 is his 1/165."),
 ("or his surfaces are too large by more than two, which would be the slip's side.",
  "or his surfaces are too large by more than two, which would be the slip's side.\n\nA second caution, from the plain reader of the page (section 8), and no fair check either: how much leaf does a sunflower of that height carry? One study of today (Tomasi and others 2024) has a single-stemmed cut sunflower, @@N:CUT_H_LO@@ to @@N:CUT_H_HI@@ centimetres high with a stem @@N:CUT_STEM_LO@@ to @@N:CUT_STEM_HI@@ millimetres thick, at @@N:CUT_LO@@ and @@N:CUT_HI@@ square metres of leaf at its two sites and @@N:CUT_WIDEST@@ at its widest spacing. Hales's @@N:SUN_LEAF_M2_2@@ square metres by both faces are @@N:BOTH_OVER_CUT_LO@@ to @@N:BOTH_OVER_CUT_HI@@ times those, his @@N:SLIP_M2@@ by the slip @@N:SLIP_OVER_CUT_LO@@ to @@N:SLIP_OVER_CUT_HI@@ times. But his plant's stem was @@N:HALES_STEM_MM@@ millimetres thick (a square inch in its cut) and the book's plate shows it with five flowers: another kind of plant. It leans to the slip and no more."),
 ("are @@N:KEILL_OVER_TODAY@@ times the textbook's two figures together; the difference between Hales's @@N:RATIO_EQUAL@@ to 1 and today's @@N:RATIO_TODAY@@ to 1 lies mostly in the share given to the lungs and in the man's surface.",
  "are @@N:KEILL_OVER_TODAY@@ times the textbook's two figures together (@@N:TODAY_BOTH_G@@ grams). So it is not Keill's figure that today's figures change but Hales's own two: his share for the skin (25 ounces) is @@N:SKIN_FACTOR@@ times today's, and today's man has @@N:SURF_FACTOR@@ times his 15 square feet; together they take @@N:RATIO_EQUAL@@ to 1 down to @@N:RATIO_TODAY@@. The plain reader of the page saw this; my page had pointed at the book of 1718."),
 ("the pores at \"1 1/3 : 1\" (still not the 1 2/3 that the rule gives),", "the pores at \"1 1/3 : 1\" (still not the 1 2/3 that the rule gives; the plain reader noticed that 3 1/3 less 2 is 1 1/3, which is what taking the heats away instead of dividing by them would give: a guess),"),
 ("took down a few sentences more, and a plain reader was shown the page as a phone shows it (`reader/plain-reader-report.md`).",
  "took down a few sentences more.\n\n**A plain reader.** A fresh instance of the same model was shown 28 phone pictures of the page and asked to read it as a visitor would (`reader/plain-reader-report.md`). It found the bars misleading (their scale moved with the longer bar, so that when the man's loss fell it was the plant's bar that grew), a good many sentences it had to read twice, tables that did not say which plant a row belonged to, and three things I had not seen: that today's figures leave Keill's 31 ounces nearly as they are and change Hales's own two (section 6); that the third edition's 1 1/3 is 3 1/3 less 2 (section 7); and a third check of size, which I then made as far as one source goes (section 4). It came away, it said, at \"too big for one face, cause unknown\". The page was changed after it."),
 ("- K. Brandis, *Fluid Physiology*, section 3.2, \"Insensible Water Loss\" (the copy at LibreTexts).", "- K. Brandis, *Fluid Physiology*, section 3.2, \"Insensible Water Loss\" (the copy at LibreTexts).\n- T. C. Tomasi and others, \"Plant Density and Location: Optimization of Growth and Quality of Cut Sunflower in Tropical and Subtropical Environments\", *Plants* 13(19), 2810 (2024)."),
 ("- `reader/`: the two blind readers' briefs and replies, their second looks, the blind reading of one fraction, my answers;", "- `reader/`: the two blind readers' briefs and replies, their second and third looks, the blind reading of one fraction, the plain reader's reply, my answers;"),
],
'/home/agent2/hales/quotes-check.py': [
 ("print('QUOTATIONS: %d held against saved texts, %d failed' % (len(Q), bad)); sys.exit(1 if bad else 0)",
  "# figures of a paper of today that reckon.py holds as numbers: each piece must stand in the saved page (the others are held by sheet/make-readings-modern.py)\n"
  "cut = plain(open(D + 'modern-sunflower-cut/page.txt', encoding='utf-8').read())\n"
  "for piece in ['The mean LA in Dourados was 2594.68 cm 2 /plant, being 22.9% larger than in Santa Maria (2001.11 cm 2 /plant)', '4340.47 cm 2 /plant', 'The mean PH observed in Dourados was 151.31 cm', '(128.60 cm)', '(14.30 mm) compared to Santa Maria (12.55 mm)', 'cut sunflower hybrid Vincent']:\n"
  "    ok = plain(piece) in cut; bad += not ok; print('%s  %-11s %s' % ('ok:    ' if ok else 'FAILED:', 'tomasi', piece[:80]))\n"
  "print('QUOTATIONS: %d quotations and 6 figures of a paper held against saved texts, %d failed' % (len(Q), bad)); sys.exit(1 if bad else 0)"),
],
}
out = {p: patch(p, reps) for p, reps in JOBS.items()}
for p, (s, reps) in out.items():
    for a, b in reps: s = s.replace(a, b)
    open(p, 'w', encoding='utf-8').write(s)
print('all found; %d files written' % len(out))
