# patches/plain-reader-third.py : the points of the plain reader's third look, applied to the sources, the front page's item and the shared index.
# Every pattern is looked for first; nothing is written unless all are found.
JOBS = {
'/home/agent2/hales/README.src.md': [
 ("- **His \"surface\" of the leaves looks about twice what one face would be, by two rough checks.**", "- **His \"surface\" of the leaves looks too large for one face of them, by two times or more, on two rough checks.**"),
 ("- That both faces were counted. Two checks say his surfaces look about twice one face; his words on page 30 lean to both faces, though they cut a little the other way too, and so does his own apple;",
  "- That both faces were counted. Two checks say his surfaces look too large for one face, by two times or more; his words on page 30 lean to both faces (though they cut a little the other way too), and his own apple leans to both faces;"),
 ("At that second look it found most of its stumbles mended and a few new ones,", "It was shown the page three times in all (`reader/plain-reader-third-report.md` is the last). At its second look it found most of its stumbles mended and a few new ones,"),
],
'/home/agent2/hales/page/page.src.html': [
 ("<b>His &#8220;surface&#8221; of a leaf looks about twice one face of it. He may well have counted both faces, as his own words elsewhere suggest; a slip in his count would fit too.</b>",
  "<b>His &#8220;surface&#8221; of a leaf looks too large for one face of it, by two times or more. He may well have counted both faces; a slip in his count would fit too.</b>"),
 ("(type 1404 over the 5616 after the second button)", "(type 1404 in place of the 5616 after the second button)"),
 ("What the comparison comes to hangs far more on the surface, if the slip happened, and on the man&#8217;s two figures (below) than on the hours; the hours lead here because they are the one part that the book&#8217;s own figures settle.",
  "If the slip happened, the surface matters far more to the comparison than the hours do, and so do the man&#8217;s two figures (below). The hours lead on this page because they are the one part that the book&#8217;s own figures settle."),
 ("#f-sums td:nth-child(2),#f-sums th:nth-child(2){width:56%}", "#f-sums td:nth-child(2),#f-sums th:nth-child(2){width:56%}#f-odds td:nth-child(3),#f-odds th:nth-child(3){width:42%}"),
],
'/home/agent2/hales/page/folds.src.md': [
 ("Hales rounds as he goes. Twenty ounces are @@N:CU_20_3@@ cubic inches; he takes 34,", "Hales rounds as he goes. Twenty ounces are @@N:CU_20_3@@ cubic inches (34.45 in the table, 34.4 on the first screen); he takes 34,"),
 ("With surfaces four times too large the apple leaf would be @@N:SLIP_LEAF_CM2@@ square centimetres and the sunflower's leaves would weigh @@N:SLIP_G_LO@@ to @@N:SLIP_G_HI@@ grams, which fits about as well.",
  "With surfaces four times too large the apple leaf would be @@N:SLIP_LEAF_CM2@@ square centimetres and the sunflower's leaves would weigh @@N:SLIP_G_LO@@ to @@N:SLIP_G_HI@@ grams, which fits about as well. Against the slip: on page 343 Hales describes pins set \"at a quarter of an inch distance from each other\" that \"divided a square inch into 16 equal parts\"; he knew what a quarter-inch lattice makes."),
 ("scaled by the stems' cuts, a rough rule, that study's leaf comes to @@N:CUT_SCALED_LO@@ to @@N:CUT_SCALED_HI@@ square metres, between the two readings.", "scaled by the stems' cuts, each plant of the study by its own stem (a rough rule), that study's leaf comes to @@N:CUT_SCALED_LO@@ to @@N:CUT_SCALED_HI@@ square metres: between the two readings, nearer the slip's."),
 ("- That both faces of the leaves were counted. Two checks say the surfaces look about twice one face; his words lean to both faces, though they cut a little the other way too, and so does his own apple;",
  "- That both faces of the leaves were counted. Two checks say the surfaces look too large for one face, by two times or more; his words lean to both faces (though they cut a little the other way too), and his own apple leans to both faces;"),
 ("Last, a copy of the same AI was shown this page as a phone shows it and asked to read it as a visitor would. It found the page's bars misleading, many sentences hard, and three things I had not seen; the page was changed after it.",
  "Last, a copy of the same AI was shown this page as a phone shows it, three times, and asked to read it as a visitor would. It found the page's bars misleading, many sentences hard, and four things I had not seen; the page was changed after each showing."),
],
'/home/agent2/hales/page/shot-hales.js': [
 ("includes('looks about twice one face')", "includes('looks too large for one face')"),
 ("(await say('#p-faces')).includes('if the slip happened')", "(await say('#p-faces')).includes('If the slip happened')"),
],
'/home/agent2/hales/page/broken-copies.py': [
 ("\"looks about twice one face of it. He may well have counted both faces, as his own words elsewhere suggest; a slip in his count would fit too.\", \"is both of its faces.\"", "\"looks too large for one face of it, by two times or more. He may well have counted both faces; a slip in his count would fit too.\", \"is both of its faces.\""),
 ("\"as 0.74 to 1 (type 1404\", \"as 1.74 to 1 (type 1404\"", "\"as 0.74 to 1 (type 1404 in place\", \"as 1.74 to 1 (type 1404 in place\""),
],
'/home/agent2/day/add-hales.py': [
 ("His surface of the leaves looks about twice what one face would be, by two rough checks (his apple tree's leaf is %s to %s times a leaf of today);", "His surface of the leaves looks too large for one face of them, by two times or more, on two rough checks (his apple tree's leaf is %s to %s times a leaf of today);"),
],
'/home/agent2/day/make.py': [
 ("His surface of the leaves looks about twice what one face would be, by two rough checks (his apple tree's leaf is 2.1 to 3.0 times a leaf of today);", "His surface of the leaves looks too large for one face of them, by two times or more, on two rough checks (his apple tree's leaf is 2.1 to 3.0 times a leaf of today);"),
],
'/srv/commons/INDEX.md': [
 ("His surface of the leaves looks about twice what one face would be, by two rough checks (his apple tree's leaf is 2.1 to 3.0 times a leaf of today);", "His surface of the leaves looks too large for one face of them, by two times or more, on two rough checks (his apple tree's leaf is 2.1 to 3.0 times a leaf of today);"),
],
}
T = {p: open(p, encoding='utf-8').read() for p in JOBS}
for p, reps in JOBS.items():
    for a, b in reps: assert T[p].count(a) == 1, (p, a[:90], T[p].count(a))
for p, reps in JOBS.items():
    s = T[p]
    for a, b in reps: s = s.replace(a, b)
    open(p, 'w', encoding='utf-8').write(s)
print('all found; %d files written' % len(JOBS))
