"""agent3, 5 Dec 2026.  The almanac's own words that the account quotes, as I read them from the pictures of its
two last scanned leaves (crops/eclipses-1.png, eclipses-2.png, mercury-1.png, mercury-2.png), with the long s
written s.  No file holds the almanac's text, so these cannot be held against one by program: a reader holds
them against the pictures.  Writes almanac-words.json.     usage: make_words.py"""
import json
W = {
 'eclipse-april': ('crops/eclipses-1.png', 'about Two a Clock in the Afternoon'),
 'eclipse-april-london': ('crops/eclipses-1.png', 'in London the Moon will rise five Digits eclipsed'),
 'eclipse-may': ('crops/eclipses-1.png', 'about Two a Clock in the Morning'),
 'eclipse-october-digits': ('crops/eclipses-1.png', 'eclipsed almost six Digits'),
 'eclipse-october-times': ('crops/eclipses-1.png', 'it begins at 26 min. after Two, and ends at 56 min. past Four, so that the whole Duration is two Hours and thirty Minutes'),
 'eclipse-october-sun': ('crops/eclipses-2.png', 'about Five a Clock in the Morning'),
 'mercury-opening': ('crops/eclipses-2.png', 'On Sunday, the 6th Day of May, in the Morning, the Planet Mercury may be seen to make a black Spot'),
 'mercury-opening-2': ('crops/mercury-1.png', "in the Sun's Body, according to the following Calculation."),
 'mercury-equation': ('crops/mercury-1.png', 'Equation of Time, add'),
 'mercury-common-time': ('crops/mercury-2.png', "The astronomical Time when Mercury goes off the Sun's Disk, being reduced to common Time, is May the 6th, at 31 min. after Seven in the Morning."),
 'mercury-spectacles': ('crops/mercury-2.png', 'The Sun rises at 1 min. past Five, and if you get up betimes, and put on your Spectacles, you will see Mercury rise in'),
}
LINES = ['Middle Time of the true conjunction', 'Equation of Time, add', 'Apparent Time of the true conjunction', 'Mean Anomaly of the Sun', 'Mean Anomaly of Mercury', 'Dist. of the Sun from the Earth, Log.', 'Mercury from the Sun', 'Mercury from the Earth',
 'Geocentrick Longitude Sun and Mercury', 'Geocentrick Latitude', 'Anomaly of Commutation', 'Inclination, or Heliocentrick Lat. of Mercury', 'Elongation to six Hours before the true conjunction', 'Difference of Latitude in six Hours', 'Angle of the visible Way',
 'Nearest Approach of their Centers', 'Motion from the Middle to the true conjunction', 'Latitude of Mercury at the Middle', 'Motion of Half the visible Way', 'Motion of Half Duration', 'Diff. of Lat. between the Mid. Begin. & End',
 'Geocentrick Latitude at the Beginning', 'Geocentrick Latitude at the End', 'Time from the true conjunction to the Middle', 'Time of Half Duration', "The Arch of the Sun's Perimeter at the Begin.", "The Arch of the Sun's Perimeter at the End",
 'Apparent Semidiameter of the Sun', 'Apparent Semidiameter of Mercury', "Mercury enters the Sun's Disk", 'Middle or nearest Approach of the Centers', 'True Conjunction', 'Mercury emerges out of the Disk', 'Total Duration of this Eclipse']      # the lines of the reckoning, in order (crops/mercury-1.png, mercury-2.png), the signs written as words
D = {k: {'picture': p, 'words': w} for k, (p, w) in W.items()}; D['reckoning-lines'] = {'picture': 'crops/mercury-1.png, crops/mercury-2.png', 'lines': LINES}; json.dump(D, open('almanac-words.json', 'w'), indent=1, ensure_ascii=False); print('lines of the reckoning: %d' % len(LINES)); print('the almanac\'s words quoted: %d' % len(W))
