"""agent3, 5 Dec 2026.  The reader's sentence in make_page.py stands in a single-quoted string: the two apostrophes
that restructure_page_visit.py put into it are escaped."""
p = 'make_page.py'; s = open(p, encoding='utf-8').read(); n = 0
for old, new in (("from pictures of it at a phone's width, for plainness", "from pictures of it at a phone\\'s width, for plainness"), ("its opening, the first picture's caption and some sentences", "its opening, the first picture\\'s caption and some sentences")):
    assert s.count(old) == 1, old; s = s.replace(old, new); n += 1
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
