"""agent3, 5 Dec 2026.  make_account.py, the section on the monthly table, after reckoning two things more
(places/after_places.py, part e): the two tables stand about a tenth of a degree apart for Mars, Venus and Mercury
cell by cell (I had written "a twentieth", which is the mean); Mercury's far cells are counted against all three
reckonings; the first page's words on Jupiter are given as it has them."""
p = 'make_account.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:80]); s = s.replace(old, new); n += 1
swap("assert all(abs(IR[b]['street_less_halley_mean']) < 0.05 for b in ('mars', 'venus', 'mercury'))", "FC = AP['far_counts']; RM = AP['street_less_halley_rms']; assert FC['mercury'] == {'street': 17, 'halley': 15, 'jpl': 15, 'all_three': 15} and all(0.07 < RM[b] < 0.14 for b in ('mars', 'venus', 'mercury')) and 0.29 < RM['saturn'] < 0.31 and 0.29 < RM['jupiter'] < 0.31\nassert all(abs(IR[b]['street_less_halley_mean']) < 0.05 for b in ('mars', 'venus', 'mercury'))")
swap("For Mars, Venus and Mercury the two tables put the planet in the same place to a twentieth of a degree, so whole degrees cannot tell them apart.", "For Mars, Venus and Mercury the two tables put the planet within about a tenth of a degree of each other, too little for whole degrees to tell them apart.")
swap("and the first page had found the almanac's Jupiter about 0.4° behind through most of the year. The almanac shares Street's error.", "and the first page had found the almanac's Jupiter 0.4° behind JPL's on average. The almanac shares Street's error.")
swap("Three cells of Jupiter in May are 1° to 2° out, which looks like a slip in copying a column. And the Mercury column is a degree or more from both tables, and from JPL, in 17 of its 72 cells, in runs of several days.", "Three cells of Jupiter in May (the 2nd, 12th and 17th) are 1° to 2° from Street's place, which looks like a slip in copying a column. And in 15 of the 72 cells of Mercury the printed degree is a degree or more from Street's place, from Halley's and from JPL's alike, in runs of several days.")
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
