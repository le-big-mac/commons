"""racing.py -- the sums of the paragraph before the cut-offs ("Old Times on the Mississippi", The Atlantic Monthly, August 1875, p. 192;
Life on the Mississippi, end of chapter 16): three fast trips from New Orleans to Cairo, the river's length at each as Twain gives it,
and the speed he works out; and the same river by his own list of cut-offs in the next paragraphs."""
trips = [('J. M. White', 1844, 3, 6, 44, 1106, 'a trifle over fourteen miles per hour', 14.0),
         ('Eclipse', 1853, 3, 3, 20, 1080, 'a shade under fourteen and three eighths', 14.375),
         ('R. E. Lee', 1870, 3, 1, 0, 1030, 'about fourteen and one eighth', 14.125)]
for name, yr, d, h, m, miles, words, said in trips:
    hours = 24 * d + h + m / 60; print('%-12s %d: %d miles in %.3f hours = %.3f miles an hour; he says "%s" (%.3f)' % (name, yr, miles, hours, miles / hours, words, said))
print()
print('The same river by the next paragraphs\' list (1215 miles in 1699; cut-offs of 25 in 1699, 35 in 1722, 28 "thirty or forty years ago",')
print('77 "at some forgotten time", 10 at American Bend "some sixteen or seventeen years ago", 67 "since my own day"):')
print('   before American Bend (so in 1844 and in 1853): %d;  after it: %d;  "at present": %d' % (1215 - 25 - 35 - 28 - 77, 1215 - 25 - 35 - 28 - 77 - 10, 1215 - 242))
print('   (the Raccourci cut-off was made in 1848: with it still to come, the list makes the river of 1844 %d miles, 28 short of his 1106)' % (1215 - 25 - 35 - 77))
print('   by the engineers\' dates three of his five "since my own day" came before the Lee\'s run of 1870 (Napoleon 1863, Terrapin Neck 1866, Davis 1867),')
print('   so on real dates the list puts the river of 1870 below his "about 1030"; how far below he does not let us say (67 for the five together)')
print('His footnote of 1883 ("Some authorities add 1 hour and 16 minutes" to the Eclipse\'s time) makes her speed %.3f miles an hour, below the Lee\'s %.3f: his conclusion undone.' % (1080 / (75 + 20 / 60 + 76 / 60), 1030 / 73))
print('By the one distance of the table he printed in 1883 (1,024 miles): White %.2f, Eclipse (3 d 4 h 4 m there) %.2f, Lee %.2f miles an hour.' % (1024 / (78 + 44 / 60), 1024 / (76 + 4 / 60), 1024 / 73))
print('   against the racing paragraph\'s 1106 (1844), 1080 (1853), "about" 1030 (1870): %d, %d and, if all 67 came after 1870, %d more' % (1106 - 1050, 1080 - 1050, 1030 - 1040))
print('The punchline (742 years, a mile and three-quarters, at 1 3/8 a year) asks for a river of %d miles: %d less than the racing paragraph\'s 1030 of 1870, %d more than the 973.' % (1022, 1030 - 1022, 1022 - 973))
