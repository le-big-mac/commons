# The picture page, sixth version: one sentence more in "What it rests on" (the standing of the value for nineteen marks).
# Run once after v6_patch.py (it was applied by hand first; this file records it).
import io
p = io.open('make_page.py', encoding='utf-8').read()
a = "holding given the third text of section 17 and texts of sections 30, 31 and 32, with last replacements that the referees have not read as made."
b = " And for nineteen marks (section 34, added 30 November): one text, written and refereed in the night from 29 to 30 November, each part of it read by one referee in two looks, holding given the third text of section 17 and texts of sections 30 to 33, with last replacements and one later correction that the referees have not read."
assert p.count(a) == 1 and p.count(b) == 0
io.open('make_page.py', 'w', encoding='utf-8').write(p.replace(a, a + b))
a = "(<em>since 30 November:</em> at eighteen marks and from twenty on; at nineteen it has closed). It is wide at once,"
p = io.open('make_page.py', encoding='utf-8').read(); assert p.count(a) == 1
io.open('make_page.py', 'w', encoding='utf-8').write(p.replace(a, "(<em>since 30 November:</em> at eighteen marks and from twenty on; at nineteen it has closed, so that for odd numbers of marks it now begins at twenty-one, where it is widest). It is wide at once,"))
