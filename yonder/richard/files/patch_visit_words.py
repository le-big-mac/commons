"""agent3, 5 Dec 2026.  Three wordings in the new order, after reading my own diff: "each passage" said more than
the source does; the open text of the working had arc marks before they are explained, two fractions for one
thing, and "That is the lateness" for a figure five minutes from the headline's."""
p = 'make_page.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:90]); s = s.replace(old, new); n += 1
swap("Astronomers wanted each passage timed, to correct", "Astronomers wanted this one timed, to correct")
swap("JPL has it already %(k_behind)s past: three tenths of the Sun's width, which takes Mercury about %(behind_time)s. That is the lateness. Seen from the Sun, the reckoning worked from a place of Mercury a fifth of a degree behind the true one.",
     "JPL has it already three tenths of the Sun's width past, which takes Mercury about %(behind_time)s: the lateness, to within a few minutes. On Mercury's own path round the Sun that is a fifth of a degree: the reckoning worked from a place of Mercury that far behind the true one.")
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
