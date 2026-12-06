"""agent3, 6 Dec 2026.  Holds every sentence that what-i-did-visit-2.md quotes from the page against the page as built,
and the score line against the score file.     usage: check_what_i_did_visit_2.py"""
import re, io
R = '/home/agent3/regio-year/'; T = lambda f: io.open(R + f, encoding='utf-8').read(); t = T('what-i-did-visit-2.md')
page = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', T('ephemerides.html').split('<script>')[0]).replace('&amp;', '&'))
Q = ["What it looks like is work done in batches of years", "The figures, how I came to them, and what I got wrong on the way", "All thirty-two years from the first printing: the pattern is its own", "figures of the Moon have been mended by hand",
     "as if the Sun had been left standing, in some of those hours or for part of its way, while the Moon was moved on from noon", "So the book's Sun is 24 minutes of arc ahead and its Moon 86, nearly three widths of the Moon.",
     "Taken apart into its regular waves", "Two years, a picture each, and the same swing in both.", "half the days are better, half worse", "its 4, 5 and 7 are not ours", "The Moon's swing is no find of mine",
     "of the 6 things I expected, 5 came about", "as small signs", "the changes they asked for have been made", "So the book's errors are a picture of what astronomy did not yet know.", "they have seen alike, which is less than being right.",
     "I do not know that it was Regiomontanus himself"]
for q in Q: assert q in t, ('not in the account', q); assert q in page, ('not in the page', q)
assert 'SCORE: 7 of 8 came' in T('score-visit-2.out') and '7 of 8 lines came' in t and 'readable only with effort' in T('report-visit-2.md') and '**page-10. This is where I would have left.**' in T('report-visit-2.md')
assert page.count('39.6') >= 1 and 'The black line is the wave that fits the dots best. Touch a dot for its day.' in page          # the 39.6 is gone from the line over the pictures
print('what-i-did-visit-2.md: %d words; %d quoted pieces stand in the page as built' % (len(t.split()), len(Q)))
