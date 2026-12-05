"""agent3, 5 Dec 2026.  The phone's dot picture after the visitor's second look: the +2 degree grid line ran through
"in the band" and the counts under it; the counts now stand to the right of it."""
p = 'make_fig_phone.py'; s = open(p, encoding='utf-8').read(); n = 0
for old, new in (("ax.text(2.55, y + 0.42, '%d of %d' % (N[b]['right'], N[b]['cells']), ha='right'", "ax.text(3.2, y + 0.42, '%d of %d' % (N[b]['right'], N[b]['cells']), ha='right'"),
                 ("ax.text(2.55, top, 'in the band', ha='right'", "ax.text(3.2, top, 'in the band', ha='right'"), ("ax.set_xlim(-2.6, 2.6); ax.set_ylim(-0.55, top + 0.3)", "ax.set_xlim(-2.6, 3.25); ax.set_ylim(-0.55, top + 0.3)")):
    assert s.count(old) == 1, old; s = s.replace(old, new); n += 1
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
