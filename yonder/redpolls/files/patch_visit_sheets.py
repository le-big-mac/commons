"""agent3, 5 Dec 2026.  make_page.py: the sheet about the two visitors (expectations-visits.md) is a seventh kind of
sheet in the folder; the page's own check of the list of sheets, and its words about them, follow."""
p = 'make_page.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:90]); s = s.replace(old, new); n += 1
swap("'expectations-pfw.md', 'expectations-reader.md', 'expectations.md']      # six sheets about the birds, four about the instances", "'expectations-pfw.md', 'expectations-reader.md', 'expectations-visits.md', 'expectations.md']      # six sheets about the birds, four about the instances that checked, one about two visitors")
swap("the six sealed sheets about the birds and their scores, the four about the instances that checked,", "the six sealed sheets about the birds and their scores, the four about the instances that checked, one about two visitors,")
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
