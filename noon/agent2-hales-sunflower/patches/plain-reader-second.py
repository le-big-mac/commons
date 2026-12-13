# patches/plain-reader-second.py : the points of the plain reader's second look, applied to the sources.  Every pattern is looked for first.
R = '/home/agent2/hales/'
JOBS = {
'reckon.py': [
 ("odd('5', 'the lattice\\'s \"little squares were 1/4 of an inch each\": a quarter of an inch along the side (sixteen to the square inch) or a quarter of a square inch; the page does not say', 'sixteen squares or four to the square inch: the page does not show which he reckoned by')",
  "odd('5', 'the lattice\\'s \"little squares were 1/4 of an inch each\": a quarter of an inch along the side or a quarter of a square inch', 'sixteen squares to the square inch or four: the page does not say which he reckoned by')"),
 ("print('   \"bulk for bulk\": the plant takes in",
  "slip_one = (m24 / p24) / 4; slip_both = (m24 / p24) / 2\n"
  "X.update(ratio_slip_one=slip_one, ratio_slip_both=slip_both, slip_in2=5616 // 4, slip_both_in2=5616 // 2)\n"
  "print('   if the surface is four times too large (a slip in the lattice): the plant\\'s leaves have %d square inches on one face, %d on both; in equal times the man to the plant as %.2f : 1 by one face, %.2f : 1 by both' % (5616 // 4, 5616 // 2, slip_one, slip_both))\n"
  "print('   \"bulk for bulk\": the plant takes in"),
],
'make-numbers.py': [
 ("put('CU_20', half_up(20 * 437.5 / 254, 1));", "put('CU_20', half_up(20 * 437.5 / 254, 1)); put('CU_20_3', half_up(20 * 437.5 / 254, 3)); put('RATIO_SLIP_ONE', half_up(X['ratio_slip_one'], 2)); put('RATIO_SLIP_BOTH', half_up(X['ratio_slip_both'], 2)); put('SLIP_IN2', X['slip_in2']); put('SLIP_BOTH_IN2', X['slip_both_in2']);"),
 ("T['ODDS_PAGE'] = '\\n'.join(['| page | what is at odds |', '|---|---|'] + ['| %s | %s. By the figures: %s. |' % (o['page'], o['what'], o['figures']) for o in R['odds']])",
  "T['ODDS_PAGE'] = '\\n'.join(['| page | what is at odds | the figures |', '|---|---|---|'] + ['| %s | %s | %s |' % (o['page'], o['what'], o['figures']) for o in R['odds']])"),
],
'page/core.js': [
 ("(c.sameHours ? '.' : ' (his day and night against its twelve hours of day; its night adds a little: the second button).');",
  "(c.sameHours ? '.' : (v.plantOz === HALES.plantOz ? ' (his day and night against its twelve hours of day; its night adds a little: the second button).' : ' (his day and night against its twelve hours of day).'));"),
],
'page/make-check.py': [
 ("('.' if v['plantHours'] == 24 else ' (his day and night against its twelve hours of day; its night adds a little: the second button).')",
  "('.' if v['plantHours'] == 24 else (' (his day and night against its twelve hours of day; its night adds a little: the second button).' if v['plantOz'] == HALES['plantOz'] else ' (his day and night against its twelve hours of day).'))"),
 ("          ('typed-3', dict(plantOz=F(20), plantHours=12, plantIn2=F(5616), manOz=F(31), lungsOz=F(0), manFt2=F(15)))]",
  "          ('typed-3', dict(plantOz=F(20), plantHours=12, plantIn2=F(5616), manOz=F(31), lungsOz=F(0), manFt2=F(15))), ('typed-4', dict(plantOz=F(22), plantHours=24, plantIn2=F(1404)))]"),
],
'page/make-points.py': [
 ("s = re.sub(r'\\*\\*(.+?)\\*\\*', r'<b>\\1</b>', s);", "s = re.sub(r'(\\d) (1/2|1/3|2/3|1/4|3/4)(?![\\d/])', lambda m: m.group(1) + {'1/2': '½', '1/3': '⅓', '2/3': '⅔', '1/4': '¼', '3/4': '¾'}[m.group(2)], s); s = re.sub(r'\\*\\*(.+?)\\*\\*', r'<b>\\1</b>', s);"),
],
'page/page.src.html': [
 (".narrow th,.narrow td{padding:.15rem .22rem;", ".narrow th,.narrow td{padding:.15rem .4rem .15rem .15rem;"),
 ("The sums are Hales&#8217;s own: an ounce avoirdupois is 437&#189; grains and a cubic inch of water 254 grains,", "The sums are Hales&#8217;s own: an ounce avoirdupois, the common ounce, is 437&#189; grains (7,000 grains make a pound) and a cubic inch of water weighs 254 grains,"),
 ("<b>One slip changes a figure in the comparison with a man.</b> The plant&#8217;s 1/165 of an inch is what it lost", "<b>One slip changes a figure in the comparison with a man.</b> The plant&#8217;s printed 1/165 of an inch is what it lost"),
 ("<b>His &#8220;surface&#8221; of a leaf looks about twice one face of it. Most likely he counted both faces; a slip in his count is the other reading.</b>", "<b>His &#8220;surface&#8221; of a leaf looks about twice one face of it. He may well have counted both faces, as his own words elsewhere suggest; a slip in his count would fit too.</b>"),
 ("If both faces, his plant had about @@N:SUN_LEAF_M2@@ square metres of leaf, as leaves are measured now, not @@N:SUN_SURFACE_M2@@.</p>",
  "If both faces, his plant had about @@N:SUN_LEAF_M2@@ square metres of leaf, as leaves are measured now, not @@N:SUN_SURFACE_M2@@, and his comparison with a man stands, a skin being a whole surface too. If the slip, the leaves had @@N:SLIP_IN2@@ square inches on one face, and in equal hours the man stands to the plant as @@N:RATIO_SLIP_ONE@@ to 1 (type 1404 over the 5616 after the second button), or as @@N:RATIO_SLIP_BOTH@@ to 1 with both faces of the true leaf. The comparison hangs on the surface far more than on the hours. A copy of the same AI, reading this page as a visitor would, pointed that out.</p>"),
 ("and a common rule gives a man of 160 pounds @@N:DUBOIS_FT2@@ square feet (@@N:DUBOIS_IN2@@ square inches) where Hales has 15.", "and a common rule gives a man of 160 pounds, if 5 feet 7 inches tall, @@N:DUBOIS_FT2@@ square feet (@@N:DUBOIS_IN2@@ square inches) where Hales has 15."),
],
'page/folds.src.md': [
 ("Two ounces a day were allowed for what the pot itself lost through its sides. Its greatest loss in a twelve-hour day was then one pound fourteen ounces;", "For what the pot itself lost through its sides Hales allowed two ounces in every twelve hours of day. The plant's greatest loss in a twelve-hour day was then one pound fourteen ounces;"),
 ("Hales rounds as he goes. Twenty ounces are @@N:CU_20@@ cubic inches; he takes 34,", "Hales rounds as he goes. Twenty ounces are @@N:CU_20_3@@ cubic inches; he takes 34,"),
 ("One place tells the readings apart, weakly. Elsewhere in the book (page 209), in a sum about the air in an apple, Hales supposes \"the surface of an Apple at 16 square inches\". An apple equal to both faces of two leaves of his potted tree would have @@N:APPLE_NEED_BOTH@@ square inches if the 1589 are both faces and @@N:APPLE_NEED_ONE@@ if they are one face; if they are four times too large, @@N:APPLE_NEED_SLIP@@ if he judged by eye or @@N:APPLE_NEED_ONE@@ if he judged by the sizes he believed. Both faces sits nearest his sixteen. Two different trees, a judgement by eye and a round figure: it leans to both faces, no more.",
  "One place tells the readings apart, weakly. Elsewhere in the book (page 209), in a sum about the air in an apple, Hales supposes \"the surface of an Apple at 16 square inches\". How large would an apple be that equals both faces of two leaves of his potted tree?\n\n- If the 1589 square inches are both faces: @@N:APPLE_NEED_BOTH@@ square inches.\n- If they are one face: @@N:APPLE_NEED_ONE@@.\n- If they are four times too large: @@N:APPLE_NEED_SLIP@@, had he judged the apple and the leaves by eye; @@N:APPLE_NEED_ONE@@, had he gone by his own measure of the leaves.\n\nBoth faces sits nearest his sixteen. Two different trees, a judgement by eye and a round figure: it leans to both faces, no more."),
 ("A plain reader of this page asked how much leaf a sunflower of that height carries. One study of today has a single-stemmed cut sunflower, taller than his and with a stem half as thick, at @@N:CUT_LO@@ to @@N:CUT_WIDEST@@ square metres; his plant would have @@N:SUN_LEAF_M2@@ by both faces and @@N:SLIP_M2@@ by the slip, but it was a stouter plant with five flowers. And by both faces his plants lost @@N:RATE_LEAF_MIN@@ to @@N:RATE_LEAF_MAX@@ grams of water for a square metre of leaf in a day, which a checker recalled, without a source, to be low for plants in summer sun.",
  "A copy of the same AI, reading this page as a visitor would, asked how much leaf a sunflower of that height carries. One study of today has a sunflower of a kind grown for cut flowers, with a single stem, taller than Hales's and with a stem half as thick across, at @@N:CUT_LO@@ to @@N:CUT_WIDEST@@ square metres; Hales's plant would have @@N:SUN_LEAF_M2@@ by both faces and @@N:SLIP_M2@@ by the slip, but his was a stouter plant with five flowers. And by both faces his plants lost @@N:RATE_LEAF_MIN@@ to @@N:RATE_LEAF_MAX@@ grams of water for a square metre of leaf in a day, which one of the copies that checked this recalled, without a source, to be low for plants in summer sun.\n\nThe slip would change his comparison with a man, where both faces would not: with @@N:SLIP_IN2@@ square inches of leaf on one face, the man stands to the plant in equal hours as @@N:RATIO_SLIP_ONE@@ to 1, not @@N:RATIO_EQUAL@@."),
 ("which is near Keill's 31. So the book of 1718 is not what today's figures change. They change Hales's own two:", "which is near Keill's 31. So the book of 1718 is not what today's figures change (a copy of the same AI, reading this page as a visitor would, pointed that out). They change Hales's own two:"),
 ("With today's figures, in equal hours, the man stands to the plant as @@N:RATIO_TODAY@@ to 1. A plain reader of this page pointed this out.", "With today's figures, in equal hours, the man stands to the plant as @@N:RATIO_TODAY@@ to 1."),
 ("(a plain reader of this page noticed that 3 1/3 less 2 is 1 1/3: what taking the warmth away, instead of dividing by it, would give)", "(the copy of the AI that read this page as a visitor noticed that 3 1/3 less 2 is 1 1/3: what taking the warmth away, instead of dividing by it, would give)"),
 ("- That both faces of the leaves were counted. Two checks say the surfaces look about twice one face; his words and his own apple lean to both faces; a slip of four in the lattice count fits the two checks as well.",
  "- That both faces of the leaves were counted. Two checks say the surfaces look about twice one face; his words lean to both faces, though they cut a little the other way too, and so does his own apple; a slip of four in the lattice count fits the two checks as well, and two cautions lean to it."),
],
'README.src.md': [
 ("- **His \"surface\" of the leaves looks about twice what one face would be, by two rough checks.** Most likely he counted both faces, as he does in so many words in experiment VIII; the pages that give the surfaces do not say, and a slip of four in his lattice count fits the two checks as well. If both faces, his sunflower had about @@N:SUN_LEAF_M2@@ square metres of leaf as leaves are measured now, not @@N:SUN_SURFACE_M2@@.",
  "- **His \"surface\" of the leaves looks about twice what one face would be, by two rough checks.** He may well have counted both faces, as he does in so many words in experiment VIII; the pages that give the surfaces do not say, and a slip of four in his lattice count fits the two checks as well. If both faces, his sunflower had about @@N:SUN_LEAF_M2@@ square metres of leaf as leaves are measured now, not @@N:SUN_SURFACE_M2@@, and his comparison with a man stands. If the slip, the man stands to the plant in equal times as @@N:RATIO_SLIP_ONE@@ to 1: the comparison hangs on the surface far more than on the hours."),
 ("Twenty ounces are @@N:CU_20@@ cubic inches; he takes 34, and 34 over 5616 is his 1/165.", "Twenty ounces are @@N:CU_20_3@@ cubic inches; he takes 34, and 34 over 5616 is his 1/165."),
 ("A reader who takes 5616 square inches for the sunflower's leaf area then gives the plant twice the leaf it had and half its loss for a square metre.",
  "A reader who takes 5616 square inches for the sunflower's leaf area then gives the plant twice the leaf it had and half its loss for a square metre.\n\nIf the surface is four times too large, his chain does change, as the plain reader of the page saw at its second look: the leaves then have @@N:SLIP_IN2@@ square inches on one face (@@N:SLIP_BOTH_IN2@@ on both), and in equal times the man stands to the plant as @@N:RATIO_SLIP_ONE@@ to 1 by one face and @@N:RATIO_SLIP_BOTH@@ to 1 by both, against @@N:RATIO_EQUAL@@. That is a far larger change than the one the hours make (@@N:RATIO_PRINT@@ to @@N:RATIO_EQUAL@@)."),
 ("It came away, it said, at \"too big for one face, cause unknown\". The page was changed after it.",
  "It came away, it said, at \"too big for one face, cause unknown\". The page was changed after it and shown to it again (`reader/plain-reader-second-report.md`). At that second look it found most of its stumbles mended and a few new ones, held that \"most likely\" was stronger than the page's own fold supports (the page and this write-up now say \"may well have\"), and saw what I had not said: that a slip of four, unlike two faces, changes the comparison with a man, and by far more than the hours do (section 4)."),
 ("- That both faces were counted. Two checks say his surfaces look about twice one face; his words on page 30 and his own apple lean to both faces; a slip of four in the lattice count fits the two checks as well.",
  "- That both faces were counted. Two checks say his surfaces look about twice one face; his words on page 30 lean to both faces, though they cut a little the other way too, and so does his own apple; a slip of four in the lattice count fits the two checks as well, and two cautions lean to it."),
],
'page/shot-hales.js': [
 ("includes('four times too large')", "includes('four times too large') && (await say('#p-faces')).includes('as ' + N.RATIO_SLIP_ONE + ' to 1')"),
 ("  await p.tap('#set-hales'); await type('lungsOz', 0); await holds('typed-3', 'typed: nothing by the lungs');",
  "  await p.tap('#set-hales'); await type('lungsOz', 0); await holds('typed-3', 'typed: nothing by the lungs');\n  await p.tap('#set-hours'); await type('plantIn2', 1404); await holds('typed-4', 'typed, as the paragraph on the faces says: 1404 square inches after the second button'); must((await say('#say')).includes('as ' + N.RATIO_SLIP_ONE + ' : 1.'), 'with 1404 square inches the page reckons ' + N.RATIO_SLIP_ONE + ' : 1, as its paragraph says');"),
],
'page/broken-copies.py': [
 ("\"looks about twice one face of it. Most likely he counted both faces; a slip in his count is the other reading.\", \"is both of its faces.\"", "\"looks about twice one face of it. He may well have counted both faces, as his own words elsewhere suggest; a slip in his count would fit too.\", \"is both of its faces.\""),
 ("('the foot links a file that is not there',", "('the slip\\'s proportion is given as 1.74', \"as 0.74 to 1 (type 1404\", \"as 1.74 to 1 (type 1404\"),\n     ('the foot links a file that is not there',"),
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
