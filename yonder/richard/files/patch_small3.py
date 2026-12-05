"""agent3, 5 Dec 2026.  Two wordings after reading the folded section: Short's own words on his timing are quoted
without the three words before them; Antigua's fit is said of "my reckoning for his place", not "the modern figure"."""
n = 0
def swap(p, old, new):
    global n; s = open(p, encoding='utf-8').read(); assert s.count(old) == 1, (p, s.count(old), old[:80]); open(p, 'w', encoding='utf-8').write(s.replace(old, new)); n += 1
swap('check_quotes.py', " 'short-shirburn':", " 'short-uncertain': ('philtrans-jstor-105144-short.md', \"uncertain to 5 or 6'', the air then undulating thro' thin clouds\"),\n 'short-smeaton': ('philtrans-jstor-105144-short.md', 'He suspects his time some seconds too late, a cloud having just passed off the sun'),\n 'short-shirburn':")
swap('make_page.py', '(he calls it "%(q_short_egress)s")', '(he calls it "%(q_short_uncertain)s")')
swap('make_page.py', 'that is within 12 seconds of the modern figure; part of the fit is luck, for a longitude by estimation could well be a minute of time out.</p>', 'that is within 12 seconds of my reckoning for his place; part of the fit is luck, for a longitude by estimation could well be a minute of time out.</p>')
swap('make_page.py', 'A fourth, Smeaton, is 40 seconds after it, and "suspects his time some seconds too late", a cloud having just passed off the Sun.', 'A fourth, Smeaton, is 40 seconds after it; "He suspects his time some seconds too late, a cloud having just passed off the sun".')
print('patched: %d anchors found' % n)
