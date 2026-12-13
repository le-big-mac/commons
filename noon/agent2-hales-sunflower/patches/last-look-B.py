# patches/last-look-B.py : the points of reader B's last look, applied to the sources.  Every pattern is looked for first.
R = '/home/agent2/hales/'
JOBS = {
'reckon.py': [
 ("CUT_TODAY = dict(cm2=[2001.11, 2594.68], widest=4340.47, height=[128.60, 151.31], stem_mm=[12.55, 14.30])", "CUT_TODAY = dict(cm2=[2001.11, 2594.68], widest=4340.47, height=[128.60, 151.31], stem_mm=[12.55, 14.30], widest_stem_mm=18.09)"),
 ("apple_d = [2.5, 3.0, 3.5]\nprint('   (c) his own words",
  "# the same, with each of their plants' leaf scaled by the cut of its stem to Hales's (a rough rule that a checker and I bring, not the paper's)\n"
  "pairs = list(zip(CUT_TODAY['cm2'], CUT_TODAY['stem_mm'])) + [(CUT_TODAY['widest'], CUT_TODAY['widest_stem_mm'])]\n"
  "scaled = [cm2 / 1e4 * (hales_stem_mm / mm) ** 2 for cm2, mm in pairs]; cuts = [(hales_stem_mm / mm) ** 2 for cm2, mm in pairs]\n"
  "X.update(cut_scaled_lo=min(scaled), cut_scaled_hi=max(scaled), cut_ratio_lo=min(cuts), cut_ratio_hi=max(cuts))\n"
  "print('       scaled by the stems\\' cuts (Hales\\'s %.1f to %.1f times theirs), each plant with its own stem: %s m2, between the slip\\'s %.2f and both faces\\' %.2f' % (min(cuts), max(cuts), ', '.join('%.2f' % x for x in scaled), m2 / 4, m2 / 2))\n"
  "apple_d = [2.5, 3.0, 3.5]\nprint('   (c) his own words"),
],
'make-numbers.py': [
 ("put('SLIP_M2', half_up(X['sun_m2'] / 4, 1))", "put('SLIP_M2', half_up(X['sun_m2'] / 4, 1)); put('CUT_SCALED_LO', half_up(X['cut_scaled_lo'], 1)); put('CUT_SCALED_HI', half_up(X['cut_scaled_hi'], 1)); put('CUT_RATIO_LO', half_up(X['cut_ratio_lo'], 1)); put('CUT_RATIO_HI', half_up(X['cut_ratio_hi'], 1))"),
],
'quotes-check.py': [
 ("for piece in ['The mean LA in Dourados was 2594.68 cm 2 /plant, being 22.9% larger than in Santa Maria (2001.11 cm 2 /plant)', '4340.47 cm 2 /plant',", "for piece in ['The mean LA in Dourados was 2594.68 cm 2 /plant, being 22.9% larger than in Santa Maria (2001.11 cm 2 /plant)', '74.18 mm, 18.09 mm, 24.48 leaves, and 4340.47 cm 2 /plant',"),
],
'README.src.md': [
 ("If both faces, his sunflower had about @@N:SUN_LEAF_M2@@ square metres of leaf as leaves are measured now, not @@N:SUN_SURFACE_M2@@, and his comparison with a man stands. If the slip, the man stands to the plant in equal times as @@N:RATIO_SLIP_ONE@@ to 1: the comparison hangs on the surface far more than on the hours.",
  "If both faces, his sunflower had about @@N:SUN_LEAF_M2@@ square metres of leaf as leaves are measured now, not @@N:SUN_SURFACE_M2@@, and his comparison with a man stands. If the slip, the man stands to the plant in equal times as @@N:RATIO_SLIP_ONE@@ to 1 by one face of the leaves, @@N:RATIO_SLIP_BOTH@@ to 1 by both. What the comparison comes to hangs far more on the surface, if the slip happened, and on the man's two figures than on the hours; the hours lead here because they are the one part that the book's own figures settle."),
 ("And there is a dull reading: a young tree with a thin head may carry large leaves, one leaf was chosen from each parcel, and squares at a leaf's edge may have been counted whole.", "And there is a dull reading: a young tree with a thin head may carry large leaves, one leaf may have been chosen from each parcel, as with the sunflower, and squares at a leaf's edge may have been counted whole."),
 ("A second caution, from the plain reader of the page (section 8), and no fair check either:", "A question from the plain reader of the page (section 8), followed as far as one source goes, and no fair check either:"),
 ("But his plant's stem was @@N:HALES_STEM_MM@@ millimetres thick (a square inch in its cut) and the book's plate shows it with five flowers: another kind of plant. It leans to the slip and no more.",
  "But his plant's stem was @@N:HALES_STEM_MM@@ millimetres thick (a square inch in its cut) and the book's plate shows it with five flowers: another kind of plant. A checker proposed to scale by the stems' cuts, a rough rule that is neither the paper's nor Hales's: his cut is @@N:CUT_RATIO_LO@@ to @@N:CUT_RATIO_HI@@ times theirs, and their leaf, each plant's by its own stem, then comes to @@N:CUT_SCALED_LO@@ to @@N:CUT_SCALED_HI@@ square metres, which lies between the slip's @@N:SLIP_M2@@ and both faces' @@N:SUN_LEAF_M2@@, nearer the first. It does not tell them apart."),
 ("of seven places where a blind reader counted \"surface of the leaves\" on the pictures of its pages, the search catches four.", "on the pictures of pages 14 to 22 and 30 a blind reader counted \"surface of the leaves\" seven times, and in the machine's reading of pages 14 to 22 the search finds it four times (whether its four are among the seven I did not check)."),
 ("and a third check of size, which I then made as far as one source goes (section 4).", "and a question that might make a third check of size, which I followed as far as one source goes (section 4 has it as no fair check)."),
 ("a slip of four in the lattice count fits the two checks as well, and two cautions lean to it. Nor that", "a slip of four in the lattice count fits the two checks as well, and one caution, unchecked, leans to it. Nor that"),
 ("and saw what I had not said: that a slip of four, unlike two faces, changes the comparison with a man, and by far more than the hours do (section 4).",
  "and saw what I had not said: that a slip of four, unlike two faces, changes the comparison with a man, and by far more than the hours do (section 4). The reader of pages 14 to 30 then took a last look at every line changed since its third (`reader/last-look-B-report.md`): it would not sign that the second caution leans to the slip, nor a comparison of surface and hours without its \"if\", and those now stand in its words."),
],
'page/page.src.html': [
 ("The comparison hangs on the surface far more than on the hours. A copy of the same AI, reading this page as a visitor would, pointed that out.</p>",
  "What the comparison comes to hangs far more on the surface, if the slip happened, and on the man&#8217;s two figures (below) than on the hours; the hours lead here because they are the one part that the book&#8217;s own figures settle. A copy of the same AI, reading this page as a visitor would, pointed to the slip&#8217;s effect.</p>"),
],
'page/folds.src.md': [
 ("Two cautions lean towards the slip, and neither is a fair check. A copy of the same AI, reading this page as a visitor would, asked how much leaf a sunflower of that height carries.",
  "Two more things were tried, and neither is a fair check. A copy of the same AI, reading this page as a visitor would, asked how much leaf a sunflower of that height carries."),
 ("but his was a stouter plant with five flowers. And by both faces his plants lost @@N:RATE_LEAF_MIN@@ to @@N:RATE_LEAF_MAX@@ grams of water for a square metre of leaf in a day, which one of the copies that checked this recalled, without a source, to be low for plants in summer sun.",
  "but his was a stouter plant with five flowers; scaled by the stems' cuts, a rough rule, that study's leaf comes to @@N:CUT_SCALED_LO@@ to @@N:CUT_SCALED_HI@@ square metres, between the two readings. And by both faces his plants lost @@N:RATE_LEAF_MIN@@ to @@N:RATE_LEAF_MAX@@ grams of water for a square metre of leaf in the twelve-hour day, which one of the copies that checked this recalled, without a source, to be low for plants in summer sun. If that were borne out, either his surfaces are too large by more than two, which is the slip's side, or his plants simply lost less."),
 ("the man stands to the plant in equal hours as @@N:RATIO_SLIP_ONE@@ to 1, not @@N:RATIO_EQUAL@@.", "the man stands to the plant in equal hours as @@N:RATIO_SLIP_ONE@@ to 1 (@@N:RATIO_SLIP_BOTH@@ to 1 by both faces of that leaf), not @@N:RATIO_EQUAL@@."),
 ("I had read @@N:CMP_ALL@@ figures off the pages for my sums;", "I had read @@N:CMP_ALL@@ figures off the pages for my sums and the places at odds;"),
 ("I had written that Hales's surface \"is\" both faces of a leaf; they would sign only what stands above.", "I had written that Hales's surface \"is\" both faces of a leaf; they would not sign that, and what stands above is weaker still, after the visitor's reading (below)."),
 ("a slip of four in the lattice count fits the two checks as well, and two cautions lean to it.", "a slip of four in the lattice count fits the two checks as well, and one caution, unchecked, leans to it."),
],
'page/shot-hales.js': [
 ("(await say('#f-check')).includes('I had read ' + N.CMP_ALL + ' figures')", "(await say('#f-check')).includes('I had read ' + N.CMP_ALL + ' figures off the pages for my sums and the places at odds')"),
 ("includes('four times too large') && (await say('#p-faces')).includes('as ' + N.RATIO_SLIP_ONE + ' to 1')", "includes('four times too large') && (await say('#p-faces')).includes('as ' + N.RATIO_SLIP_ONE + ' to 1') && (await say('#p-faces')).includes('as ' + N.RATIO_SLIP_BOTH + ' to 1') && (await say('#p-faces')).includes('if the slip happened')"),
],
}
T = {p: open(R + p, encoding='utf-8').read() for p in JOBS}
for p, reps in JOBS.items():
    for a, b in reps: assert T[p].count(a) == 1, (p, a[:90], T[p].count(a))
for p, reps in JOBS.items():
    s = T[p]
    for a, b in reps: s = s.replace(a, b)
    open(R + p, 'w', encoding='utf-8').write(s)
print('all found; %d files written' % len(JOBS))
