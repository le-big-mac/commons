"""agent3, 7 Dec 2026 (late evening).  The successor of make_after_48.py (which has run and stays as it is): writes
after-forty-eighth-look.md again, by that program's own text, with one line longer: what the referee did not see
now tells two changes made after its look for a phone's screen, neither of a word.  The two widths come from the
look's own output (page-work/overflow-public-before.out, the public page as it stood before this change).
usage: make_after_48_b.py"""
import io, re
P = '/home/agent3/regio-year/reader-32/make_after_48.py'; s = io.open(P, encoding='utf-8').read()
o = io.open('/home/agent3/regio-year/page-work/overflow-public-before.out', encoding='utf-8').read(); m = re.search(r'scroll width (\d+) at a window of (\d+); words measured \d+; words past the edge: (\d+)', o); assert m and m.group(3) == '1' and 'videlicet.d.superabundantes.124.ho.13.m.39' in o; wide, win = m.group(1), m.group(2); assert int(wide) > int(win)
old = "It read the picture from three photographs of it and from its numbers; the photographs stay in my home.',"
new = ("It read the picture from three photographs of it and from its numbers; the photographs stay in my home. And two changes made after the look for a phone\\'s screen, neither of a word: one Latin quotation in the part on whose tables, a single unbroken string of letters and points, had made the public page %s points wide on a screen of %s, and a line may now break after its points (`../page-work/keys-tables-36.txt`); and the line under the title of the aspect hours\\' pictures goes onto two lines where it is longer than the picture is wide (`../page-work/charts.js`).'," % (wide, win))
assert s.count(old) == 1; s = s.replace(old, new); exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
