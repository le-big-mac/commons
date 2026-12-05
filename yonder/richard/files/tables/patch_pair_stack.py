"""agent3, 5 Dec 2026.  After looking at the public sequel at a phone's width: the two pages side by side are too
small to read there.  make_pair.py now sets Leadbetter's lines above the almanac's, each the full width; and
make_account.py's description and caption say "above" and "below"."""
n = 0
def swap(p, old, new):
    global n; s = open(p, encoding='utf-8').read(); assert s.count(old) == 1, (p, s.count(old), old[:80]); open(p, 'w', encoding='utf-8').write(s.replace(old, new)); n += 1
swap('make_pair.py', "hh = max(l.size[1], a.size[1]); out = Image.new('L', (2 * W + 24, hh), 252); out.paste(l, (0, 0)); out.paste(a, (W + 24, 0));", "out = Image.new('L', (W, l.size[1] + 14 + a.size[1]), 252); out.paste(l, (0, 0)); out.paste(a, (0, l.size[1] + 14));")
swap('make_pair.py', "W = 700; l = ImageOps.autocontrast", "W = 900; l = ImageOps.autocontrast")
swap('make_account.py', "![Two printed pages side by side. On the left, lines from Leadbetter's Treatise of Eclipses, 1731:", "![Two printed pages, one above the other. Above, lines from Leadbetter's Treatise of Eclipses, 1731:")
swap('make_account.py', "Angle of the visible Way 10 24 45. On the right, the same lines on the last leaf in the scan", "Angle of the visible Way 10 24 45. Below, the same lines on the last leaf in the scan")
swap('make_account.py', "*Left: Leadbetter, 1731, page 153 (scan at the Internet Archive, digitised by Google). Right: the last leaf in the scan of the almanac", "*Above: Leadbetter, 1731, page 153 (scan at the Internet Archive, digitised by Google). Below: the last leaf in the scan of the almanac")
print('patched: %d anchors found' % n)
