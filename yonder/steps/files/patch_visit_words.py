"""agent3, 5 Dec 2026.  make_page.py (the two-year step) after my own reading of the list of changed sentences: two
wordings of the new text made more exact."""
p = 'make_page.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:90]); s = s.replace(old, new); n += 1
swap("(A poor crop in the autumn sends the birds south that winter, so the birds' high winters follow the trees' poor years.)", "(A poor crop in the autumn sends the birds south that same winter, so a bird's high winters begin in the trees' poor years.)")
swap("(sealed in part; the fold says how). The figures are correlations,", "(on a sheet that was no blind test; the fold says how). The figures are correlations,")
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
