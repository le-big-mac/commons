"""agent3, 5 Dec 2026.  After the reader's findings 4 and 27: the first chart's legend says "through a telescope";
the second chart's title says "counted" cells (432 are printed, 431 counted).  And four of Short's sentences are
added to the quotations held against the saved pages."""
n = 0
def swap(p, old, new):
    global n; s = open(p, encoding='utf-8').read(); assert s.count(old) == 1, (p, s.count(old), old[:70]); open(p, 'w', encoding='utf-8').write(s.replace(old, new)); n += 1
swap('make_fig.py', "Patch(facecolor=DARK, label='the Sun up: Mercury could be seen on it')", "Patch(facecolor=DARK, label='the Sun up: Mercury could be seen on it, through a telescope')")
swap('make_fig.py', "a dot for each of %d printed cells' % X['nearest_all']['cells']", "a dot for each of %d counted cells' % X['nearest_all']['cells']")
swap('check_quotes.py', " 'zuidervaart-last':", " 'short-clock': ('philtrans-jstor-105144-short.md', \"was found to be 28'' slower than mean time\"),\n 'short-house': ('philtrans-jstor-105144-short.md', \"Mr. Short's house in Surrey-street is 26'' of time west of the royal observatory at Greenwich.\"),\n 'short-egress': ('philtrans-jstor-105144-short.md', \"by the clock; uncertain to 5 or 6'', the air then undulating thro' thin clouds\"),\n 'short-shirburn': ('philtrans-jstor-105144-short.md', 'In the observatory of the right honourable the Earl of Macclesfield, at Shirburn-Castle in Oxfordshire, the total egress was observed at'),\n 'short-shirburn-west': ('philtrans-jstor-105144-short.md', 'of time, west of Greenwich observatory'),\n 'zuidervaart-last':")
print('patched: %d anchors found' % n)
