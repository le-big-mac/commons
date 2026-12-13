# patches/third-look-B.py : the points of reader B's third look, applied to the sources.  Every pattern is looked for first; nothing is written unless all are found.
def load(p): return open('/home/agent2/hales/' + p, encoding='utf-8').read()
JOBS = {
'look-rest.py': [("a blind reader counted \"surface of the leaves\" (or \"of its leaves\") seven times on the pictures, page 30 among them once; in the machine\\'s reading of pages 14 to 22 the search finds it %d times'",
                  "a blind reader, who had those pages and page 30, counted \"surface of the leaves\" (or \"of its leaves\") seven times on the pictures; in the machine\\'s reading of pages 14 to 22 the search finds it %d times'")],
'reckon.py': [("print('4. WHAT WAS COUNTED AS THE SURFACE OF A LEAF: three checks')", "print('4. WHAT WAS COUNTED AS THE SURFACE OF A LEAF: two checks of size, and his words')"),
              ("need = {'both faces': 2 * 1589 / 163, 'one face': 4 * 1589 / 163, 'the slip of four, by the leaves\\' true size': 1589 / 163}",
               "need = {'both faces': 2 * 1589 / 163, 'one face': 4 * 1589 / 163, 'the slip of four, if he judged apple and leaves by eye': 1589 / 163, 'the slip of four, if he judged by the sizes he believed': 4 * 1589 / 163}"),
              ("X.update(hales_apple=HALES_APPLE, hales_apple_face=HALES_APPLE / 4, apple_half_in2=1589 / 163 / 2)", "X.update(hales_apple=HALES_APPLE, hales_apple_face=HALES_APPLE / 4, apple_half_in2=1589 / 163 / 2, hales_apple_d=math.sqrt(HALES_APPLE / math.pi))")],
'make-numbers.py': [("put('HALES_APPLE', X['hales_apple']);", "put('HALES_APPLE', X['hales_apple']); put('HALES_APPLE_D', half_up(X['hales_apple_d'], 1));")],
'reader/compare-readers.py': [(" 8: ['July 27th', '3 pounds',", " 8: ['34 inches', 'July 27th', '3 pounds',"), (" 9: ['45 1/3', '11 1/3',", " 9: ['4 : 3 :: 45 1/3 : 34', '45 1/3', '11 1/3',")],
'README.src.md': [
 ("The weak step is the comparison: an unknown \"paradise stock Apple-tree\" in a pot of 1724 against two orchard kinds of today.",
  "The weak step is the comparison: an unknown \"paradise stock Apple-tree\" in a pot of 1724 against two orchard kinds of today. The 163 stands once, with no sum to hold it. And there is a dull reading: a young tree with a thin head may carry large leaves, one leaf was chosen from each parcel, and squares at a leaf's edge may have been counted whole."),
 ("One face would fit a potted plant of @@N:ONE_FACE_LB_LO@@ to @@N:ONE_FACE_LB_HI@@ pounds, and its leaves were cut",
  "One face would fit a potted plant of @@N:ONE_FACE_LB_LO@@ to @@N:ONE_FACE_LB_HI@@ pounds (with the stem as reckoned and the stalks and flowers that both faces leave room for), and its leaves were cut"),
 ("So the two checks of size say that the surfaces are too large for one face:", "So the two checks of size say that the surfaces look too large for one face:"),
 ("that \"divided a square inch into 16 equal parts\": he knew what a quarter-inch lattice makes.)", "that \"divided a square inch into 16 equal parts\": he knew what a quarter-inch lattice makes, which counts against the slip.)"),
 ("On page 209 of the same book Hales writes: \"And if we take the surface of an Apple at 16 square inches\". If the leaves", "On page 209 of the same book Hales, in a sum about the air in an apple, supposes: \"And if we take the surface of an Apple at 16 square inches\" (@@N:HALES_APPLE_D@@ inches through). If the leaves"),
 ("if the 1589 are both faces, @@N:APPLE_NEED_ONE@@ (@@N:APPLE_D_ONE@@ inches through) if they are one face, and @@N:APPLE_NEED_SLIP@@ (@@N:APPLE_D_SLIP@@ inches through) by the leaves' true size if they are four times too large. His was \"a large Russet-pippin\". Two trees and a judgement by eye: it leans to both faces and no more.",
  "if the 1589 are both faces, and @@N:APPLE_NEED_ONE@@ (@@N:APPLE_D_ONE@@ inches through) if they are one face. If they are four times too large it has @@N:APPLE_NEED_SLIP@@ (@@N:APPLE_D_SLIP@@ inches through) if he judged apple and leaves by eye, or @@N:APPLE_NEED_ONE@@ if he judged by the sizes he believed; the page does not say which. His was \"a large Russet-pippin\". Either way both faces sits nearest his sixteen. Two trees, a judgement by eye and a round figure supposed for another purpose: it leans to both faces and no more."),
 ("A caution that leans the other way. By both faces", "A caution, not checked. By both faces"),
 ("My recollection, and a checker's, is that plants in summer sun are usually put nearer a kilogram; I have read no source for it and one search found none. If that is right, his surfaces look too large by more than two, which is the slip's side.",
  "A checker recalled, with no source, that plants in summer sun are put nearer a kilogram. The checker is the same model as I am, so that is one recollection, not two; one search found no figure, and two recollections of this kind failed on my sheet (section 8). If it were borne out, either his plants lost less than such plants (pots, an English summer, \"scanty watering\") or his surfaces are too large by more than two, which would be the slip's side."),
 ("in the machine's readings of all three editions \"lattice\" stands once, \"both sides\" never, \"upper and under\" once (page 30); the lattice passage is the same in all three; and the diaries",
  "in the machine's readings of all three editions \"lattice\" stands once, \"both sides\", \"both surfaces\" and \"either side\" are not caught, \"upper and under\" once (page 30); the lattice passage stands in all three, and the apple tree's 163 leaves with 1589 square inches in the third as in the first (in the second the machine's reading of that line is too poor to say); and the diaries"),
 ("with no count of leaves. No sentence settles it.", "with no count of leaves. The search found no sentence that settles it. It is a search of a machine's reading for a dozen set phrases, and it has holes: of seven places where a blind reader counted \"surface of the leaves\" on the pictures of its pages, the search catches four."),
 ("a guess about a dropped point that the type does not bear out, and a figure of mine that paired two others wrongly.", "and a guess about a dropped point that the type does not bear out; and one reader's figure (@@N:ONE_FACE_LB_LO@@ to @@N:ONE_FACE_LB_HI@@ pounds) corrected my first reckoning of it."),
 ("the blind reading of the pores' fraction (section 7) and the search of the rest of the book (section 4).", "the blind reading of the pores' fraction (section 7) and the search of the rest of the book (section 4). A third, short look at the changed text (`reader/third-look-A-report.md`, `-B-report.md`) took down a few sentences more, and a plain reader was shown the page as a phone shows it (`reader/plain-reader-report.md`)."),
 ("Of @@N:CMP_ALL@@ figures that my sums and places at odds rest on,", "Of @@N:CMP_ALL@@ figures that my sums and places at odds rest on (the two sums added later among them),"),
 ("- That both faces were counted. Two checks say his surfaces are about twice one face;", "- That both faces were counted. Two checks say his surfaces look about twice one face;"),
],
'page/folds.src.md': [
 ("I read pages 4 to 22 and page 30 of the first edition from pictures", "I read pages 4 to 22, page 30 and one sentence of page 209 of the first edition from pictures"),
 ("Where he wants the surface that perspires, he sums both faces and says so.", "Where he wants the surface that perspires, he sums both faces and says so. That cuts a little the other way too: where he means both faces he says so, and with the five weighed plants he does not."),
 ("One place tells the two apart, weakly. Elsewhere in the book (page 209) Hales takes \"the surface of an Apple at 16 square inches\". An apple equal to both faces of two leaves of his potted tree would have @@N:APPLE_NEED_BOTH@@ square inches if the 1589 are both faces, @@N:APPLE_NEED_ONE@@ if they are one face, and @@N:APPLE_NEED_SLIP@@ by the leaves' true size if they are four times too large. That leans to both faces: two different trees and a judgement by eye, no more.",
  "One place tells the readings apart, weakly. Elsewhere in the book (page 209), in a sum about the air in an apple, Hales supposes \"the surface of an Apple at 16 square inches\". An apple equal to both faces of two leaves of his potted tree would have @@N:APPLE_NEED_BOTH@@ square inches if the 1589 are both faces and @@N:APPLE_NEED_ONE@@ if they are one face; if they are four times too large, @@N:APPLE_NEED_SLIP@@ if he judged by eye or @@N:APPLE_NEED_ONE@@ if he judged by the sizes he believed. Both faces sits nearest his sixteen. Two different trees, a judgement by eye and a round figure: it leans to both faces, no more."),
 ("- That both faces of the leaves were counted. Two checks say the surfaces are about twice one face;", "- That both faces of the leaves were counted. Two checks say the surfaces look about twice one face;"),
 ("The same two then read the write-up and this page's words and listed every sentence they would not sign.", "The same two then read the write-up and this page's words, twice, and listed every sentence they would not sign."),
],
}
texts = {p: load(p) for p in JOBS}
for p, reps in JOBS.items():
    for a, b in reps: assert texts[p].count(a) == 1, (p, a[:90], texts[p].count(a))
for p, reps in JOBS.items():
    s = texts[p]
    for a, b in reps: s = s.replace(a, b)
    open('/home/agent2/hales/' + p, 'w', encoding='utf-8').write(s)
print('all found; %d files written' % len(JOBS))
