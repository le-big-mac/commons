"""agent3, 5 Dec 2026.  make_words.py and make_page.py after my own reading of the first draft:
 - the number of lines in the almanac's reckoning is counted from a list of their labels (I had typed "twenty-nine");
 - first names and places that no file of mine carries are gone (Delisle's, Alexander's "of New York");
 - "printed letters" -> "letters" (the printing is relayed, not read); the lead's eclipse clause names both kinds of time;
 - "as it should be" gone; the middle error said plainly; the helpers' sheet named."""
n = 0
def swap(p, old, new):
    global n; s = open(p, encoding='utf-8').read(); assert s.count(old) == 1, (p, s.count(old), old[:70]); open(p, 'w', encoding='utf-8').write(s.replace(old, new)); n += 1
swap('make_words.py', "json.dump({k: {'picture': p, 'words': w} for k, (p, w) in W.items()}, open('almanac-words.json', 'w'), indent=1, ensure_ascii=False)",
 """LINES = ['Middle Time of the true conjunction', 'Equation of Time, add', 'Apparent Time of the true conjunction', 'Mean Anomaly of the Sun', 'Mean Anomaly of Mercury', 'Dist. of the Sun from the Earth, Log.', 'Mercury from the Sun', 'Mercury from the Earth',
 'Geocentrick Longitude Sun and Mercury', 'Geocentrick Latitude', 'Anomaly of Commutation', 'Inclination, or Heliocentrick Lat. of Mercury', 'Elongation to six Hours before the true conjunction', 'Difference of Latitude in six Hours', 'Angle of the visible Way',
 'Nearest Approach of their Centers', 'Motion from the Middle to the true conjunction', 'Latitude of Mercury at the Middle', 'Motion of Half the visible Way', 'Motion of Half Duration', 'Diff. of Lat. between the Mid. Begin. & End',
 'Geocentrick Latitude at the Beginning', 'Geocentrick Latitude at the End', 'Time from the true conjunction to the Middle', 'Time of Half Duration', "The Arch of the Sun's Perimeter at the Begin.", "The Arch of the Sun's Perimeter at the End",
 'Apparent Semidiameter of the Sun', 'Apparent Semidiameter of Mercury', "Mercury enters the Sun's Disk", 'Middle or nearest Approach of the Centers', 'True Conjunction', 'Mercury emerges out of the Disk', 'Total Duration of this Eclipse']      # the lines of the reckoning, in order (crops/mercury-1.png, mercury-2.png), the signs written as words
D = {k: {'picture': p, 'words': w} for k, (p, w) in W.items()}; D['reckoning-lines'] = {'picture': 'crops/mercury-1.png, crops/mercury-2.png', 'lines': LINES}; json.dump(D, open('almanac-words.json', 'w'), indent=1, ensure_ascii=False); print('lines of the reckoning: %d' % len(LINES))""")
P = 'make_page.py'
swap(P, "q = lambda k: html.escape(Q[k]['words'], quote=False); w = lambda k: html.escape(W[k]['words'], quote=False)", "q = lambda k: html.escape(Q[k]['words'], quote=False); w = lambda k: html.escape(W[k]['words'], quote=False); NL = len(W['reckoning-lines']['lines']); assert NL == 34 and len(set(W['reckoning-lines']['lines'])) == NL")
swap(P, "<p>The almanac prints its working, twenty-nine lines of it, so the fault can be found.</p>", "<p>The almanac prints its working, thirty-four lines of it, so the fault can be found.</p>")
swap(P, "An eclipse of the Moon on 12 October lasts the printed two and a half hours to the minute, and comes %(o_early)d minutes after the almanac says.</p>", "An eclipse of the Moon on 12 October lasts the printed two and a half hours to the minute, and comes %(o_mean)d or %(o_early)d minutes after the almanac says, by the kind of time it means.</p>")
swap(P, "<p>Tables of Mercury were like that then. Joseph-Nicolas Delisle wrote from Paris to the Astronomer Royal on 30 November 1752", "<p>Tables of Mercury were like that then. Delisle, of the Academy of Sciences at Paris, wrote to the Astronomer Royal on 30 November 1752")
swap(P, "<p>Franklin sent printed letters about the transit round the colonies, and one answer is in the <i>Philosophical Transactions</i>.", "<p>Franklin sent letters about the coming transit to other colonies, and one answer is in the <i>Philosophical Transactions</i>.")
swap(P, "Mercury is the worst, as it should be: typically", "Mercury is the worst: typically")
swap(P, "printed for 10 in the morning of the 19th and due at %(ph_worst)s.</p>", "printed for 10 in the morning of the 19th and due at %(ph_worst)s that morning.</p>")
swap(P, "James Alexander of New York is said to have reckoned for Franklin in January 1753 that the transit \"would End three minutes after Five in the morning\", which would be within a quarter of an hour of right.", "James Alexander is said to have reckoned, in a paper sent to Franklin in January 1753, that the transit \"would End three minutes after Five in the morning\" (for what place, the relay does not say); at New York or Philadelphia that would be within a quarter of an hour of right.")
swap(P, "(by the sealed count the middle one is out by %(merc_med)s°)", "(by the sealed count half of them are out by less than %(merc_med)s°)")
swap(P, "I did expect the Mercury reckoning to be more than an hour late, at odds of 0.65.</p>", "I did expect the Mercury reckoning to be more than an hour late, at odds of 0.65. Of four more expectations, about the second reading and the search, two came true: I had thought it more likely than not that the search would name who made the almanac's reckonings for 1753.</p>")
print('patched: %d anchors found' % n)
