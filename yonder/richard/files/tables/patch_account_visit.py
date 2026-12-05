"""agent3, 5 Dec 2026.  make_account.py after the visitor of the first page looked at the sequel's first screen: the
title "is a London book's of 1731" needed two readings; the opening line is shorter, so that "In plain words"
comes sooner (and the first page no longer has the sentence it quoted in its open text).  The picture of the two
pages now carries a line of lettering over each part; its description says so."""
p = 'make_account.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:90]); s = s.replace(old, new); n += 1
swap("# Whose reckoning was it? Poor Richard's Mercury is a London book's of 1731, from tables of 1661", "# Whose reckoning was it? Poor Richard's Mercury calculation came from a London book of 1731 and tables of 1661")
swap("which found the almanac's worked reckoning of Mercury's passage across the Sun about 2 hours 20 minutes late and said of it: \"I do not know who made it.\"", "which found the almanac's worked calculation of Mercury's passage across the Sun about 2 hours 20 minutes late and could not then say who had made it.")
swap("![Two printed pages, one above the other. Above, lines from Leadbetter's Treatise of Eclipses, 1731:", "![Two printed pages, one above the other, each under a line of lettering: \"London, 1731: Leadbetter\" and \"Philadelphia, 1753: Poor Richard\". Above, lines from Leadbetter's Treatise of Eclipses, 1731:")
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
