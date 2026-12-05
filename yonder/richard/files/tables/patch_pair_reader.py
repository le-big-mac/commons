"""agent3, 5 Dec 2026.  make_pair.py after the reader's findings 1 and 18.  The strip of Street's table showed the
rows for 16 and 17 degrees, not 19 and 20, and its head was cut: I had not looked at it.  It is cut again (the
head of the table over Sig. 10, whole, and the rows 18 to 21).  The two halves of the first picture are cut to
end at the same line, "Angle of the visible Way"."""
p = 'make_pair.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:80]); s = s.replace(old, new); n += 1
swap("l = L.crop((int(w * 0.16), int(h * 0.455), int(w * 0.84), int(h * 0.795)))", "l = L.crop((int(w * 0.16), int(h * 0.455), int(w * 0.84), int(h * 0.772)))")
swap("a = A.crop((int(w * 0.04), int(h * 0.075), int(w * 0.93), int(h * 0.385)))", "a = A.crop((int(w * 0.04), int(h * 0.105), int(w * 0.93), int(h * 0.405)))")
swap("s = S.crop((int(w * 0.03), int(h * 0.10), int(w * 0.60), int(h * 0.215))); s2 = S.crop((int(w * 0.03), int(h * 0.555), int(w * 0.60), int(h * 0.612)))", "s = S.crop((int(w * 0.165), int(h * 0.10), int(w * 0.60), int(h * 0.247))); s2 = S.crop((int(w * 0.165), int(h * 0.604), int(w * 0.60), int(h * 0.690)))")
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
