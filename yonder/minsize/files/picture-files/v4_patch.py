# The picture page, fourth version (section 32 of the working note): fourteen and fifteen marks exact; the fourteen-mark
# marking of that section's fourteen-element text (on a clock of 945 hours).  Changes data.py, ceilings.py and the prose
# of make_page.py.  Run once in the fourth version's folder, then ceilings.py, data.py and make_page.py.
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
d = io.open('data.py', encoding='utf-8').read()
d = rep(d, "9 to 11 from section 30, 12 and 13 from section 31", "9 to 11 from section 30, 12 and 13 from section 31, 14 and 15 from section 32")
d = rep(d, "12: F(539, 2048), 13: F(315, 2048)}", "12: F(539, 2048), 13: F(315, 2048), 14: F(2023, 8192), 15: F(2327, 16384)}")
a = ' (16, [15, 15, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114, 128, 128, 133, 133], 135, '
k = d.index(a)
new = ' (14, [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870], 945, "fourteen marks on a clock of 945 hours: two marks at each of the hours 97, 127, 298, 469, 481, 500 and 870 (found by a search of the instance whose text is told in section 32 of the working note, which also proves that no marking of fourteen marks has more failing ways)"),\n'
d = d[:k] + new + d[k:]
io.open('data.py', 'w', encoding='utf-8').write(d)
c = io.open('ceilings.py', encoding='utf-8').read()
c = rep(c, "exact values, m = 2..13 (section 17; m = 2: section 16; m = 9..11: section 30; m = 12, 13: section 31);", "exact values, m = 2..15 (section 17; m = 2: section 16; m = 9..11: section 30; m = 12, 13: section 31; m = 14, 15: section 32);")
io.open('ceilings.py', 'w', encoding='utf-8').write(c)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "else 'section 31' if r['m'] in (12, 13) else 'section 17')", "else 'section 31' if r['m'] in (12, 13) else 'section 32' if r['m'] in (14, 15) else 'section 17')")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched 4 (data, ceilings, the source column); the prose is changed by v4_prose.py')
