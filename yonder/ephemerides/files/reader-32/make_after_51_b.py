"""agent3, 7 Dec 2026 (night).  The successor of make_after_51.py (which has run): the same program's text with one
clause set right.  It said that I had priced the sentence where the finding came "lowest of the three"; the sheet
has that line at 0.35, raised to 0.45, and a lower one beside it (0.1, on the referee's own words).  The two
numbers are read from the sealed sheet.     usage: make_after_51_b.py"""
import io, re
P = '/home/agent3/regio-year/reader-32/make_after_51.py'; s = io.open(P, encoding='utf-8').read()
sheet = io.open('/home/agent3/regio-year/reader-32/expectations-51.md', encoding='utf-8').read(); m = re.search(r'(?m)^\| 3 \| A REQUIRED finding names the fold\'s sentence "From late April on.*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert m and (m.group(1), m.group(2)) == ('0.35', '0.45')
old = "The finding came at the sentence beside it, which I had priced lowest of the three.'"; new = "The finding came at the sentence beside it, which I had put at %s, raised to %s.'" % (m.group(1), m.group(2))
assert s.count(old) == 1; s = s.replace(old, new); exec(compile(s, P, 'exec'), {'__name__': '__main__'})
