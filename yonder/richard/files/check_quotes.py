"""agent3, 5 Dec 2026.  Holds every quotation the account takes from a page the searcher saved against that page
(search/pages; the pages themselves are others' texts and are not published).  Runs of white space count as one
space.  Writes quotes.json: the quotation, the page, how often it was found.  The almanac's own words are not
here: they are read from pictures (almanac-words.json).     usage: check_quotes.py"""
import os, re, json
H = os.path.dirname(os.path.abspath(__file__)) + '/'; norm = lambda s: re.sub(r'\s+', ' ', s)
Q = {
 'delisle-cassini': ('philtrans-jstor-105180-delisle.md', "will be mistaken no less than 4 hours; the transit being to happen so long sooner by those tables, than by Dr. Halley's"),
 'delisle-halley': ('philtrans-jstor-105180-delisle.md', "Dr. Halley's tables, rectified, not only by corrections given by himself after the transit in 1723, but likewise from the observations made upon the transit in 1740, at Cambridge in New England"),
 'delisle-few-minutes': ('philtrans-jstor-105180-delisle.md', "so that I hope to be exact within a few minutes"),
 'delisle-paris': ('philtrans-jstor-105180-delisle.md', "in the morning at Paris, and the emergence at"),
 'delisle-duration': ('philtrans-jstor-105180-delisle.md', "consequently, the duration of the passage"),
 'delisle-america': ('philtrans-jstor-105180-delisle.md', "The emersion may be seen, in part of North America, a little after sun-rise"),
 'delisle-new-york': ('philtrans-jstor-105180-delisle.md', "which is 34 minutes after sun-rise"),
 'delisle-date': ('philtrans-jstor-105180-delisle.md', "Paris, Nov. 30, 1752."),
 'shervington-letters': ('philtrans-jstor-105162-shervington.md', "Mr. Benjamin Mecom having received half a dozen circulatory letters from you relating to Mercury's transit over the sun the 6 of last May, he put them into my hands."),
 'shervington-exit': ('philtrans-jstor-105162-shervington.md', "True apparent time of Mercs. exit here, 6 6 32 32"),
 'shervington-longitude': ('philtrans-jstor-105162-shervington.md', "W. from London."),
 'shervington-estimation': ('philtrans-jstor-105162-shervington.md', "Lon. by estimation"),
 'shervington-tyrrel': ('philtrans-jstor-105162-shervington.md', "says, that these observations were taken by Capt. Richard Tyrrel, of the said island"),
 'short-clock': ('philtrans-jstor-105144-short.md', "was found to be 28'' slower than mean time"),
 'short-house': ('philtrans-jstor-105144-short.md', "Mr. Short's house in Surrey-street is 26'' of time west of the royal observatory at Greenwich."),
 'short-egress': ('philtrans-jstor-105144-short.md', "by the clock; uncertain to 5 or 6'', the air then undulating thro' thin clouds"),
 'short-uncertain': ('philtrans-jstor-105144-short.md', "uncertain to 5 or 6'', the air then undulating thro' thin clouds"),
 'short-smeaton': ('philtrans-jstor-105144-short.md', 'He suspects his time some seconds too late, a cloud having just passed off the sun'),
 'short-shirburn': ('philtrans-jstor-105144-short.md', 'In the observatory of the right honourable the Earl of Macclesfield, at Shirburn-Castle in Oxfordshire, the total egress was observed at'),
 'short-shirburn-west': ('philtrans-jstor-105144-short.md', 'of time, west of Greenwich observatory'),
 'zuidervaart-last': ('esa-zuidervaart-transits-of-mercury.txt', "The transits of Mercury of 1743 and 1753 were the last which were used in an effort to determine the astronomical unit."),
 'nasa-parallax': ('nasa-mercury-catalog.html', "Because of parallax, the observed transit times for any given location may differ by up to 3 minutes."),
 'nasa-meeus': ('nasa-mercury-catalog.html', 'Besselian elements for the transit predictions are from "Transits" by Jean Meeus (Willmann-Bell, 1989).'),
}
out = {}; bad = []
for k, (f, s) in Q.items():
    t = norm(open(H + 'search/pages/' + f, encoding='utf-8', errors='replace').read()); n = t.count(norm(s)); out[k] = {'page': f, 'words': s, 'found': n}
    if n < 1: bad.append(k)
    print('%-24s found %d  in %s' % (k, n, f))
json.dump(out, open(H + 'quotes.json', 'w'), indent=1, ensure_ascii=False); print('quotations: %d; not found: %s' % (len(Q), bad or 'none'))
