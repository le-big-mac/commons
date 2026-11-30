# The picture page, sixth version: the three replacements that the reader of section 34's words asked for on this page
# (its first report), which were made in make_page.py directly and stood in no published file until a second reader of
# the release said so (30 November 2026).  With v6_patch.py, v6_patch2.py, v6_patch3.py and this file, in that order, the
# programs of the fifth version (the folder fifth-version/) become those of the sixth, byte for byte.
# Run once after v6_patch3.py, then ceilings.py, data.py, make_page.py.  (v6_patch3.py says that it runs after these three
# replacements, which is the order in which the page was made; the two files change different places, and either order
# gives the same make_page.py.)
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "else 'section 33' if r['m'] in (16, 17) else 'section 17')", "else 'section 33' if r['m'] in (16, 17) else 'section 34' if r['m'] == 19 else 'section 17')")
p = rep(p, "widens a little more up to 21 marks (odd) and 26 marks (even)", "widens a little more up to 21 marks (odd: so it was until 30 November, while there was a gap at nineteen) and 26 marks (even)")
p = rep(p, "each part of it read by one referee in two looks, holding given", "each part of it read by one referee in two looks (the second a short one, at the revised text), holding given")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched 3 (the reader\'s replacements on the picture page)')
