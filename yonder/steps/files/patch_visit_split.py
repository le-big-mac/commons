"""agent3, 5 Dec 2026.  make_page.py (the two-year step): the opening was still one paragraph of a screen and a half
on a phone; the trees get a paragraph of their own."""
p = 'make_page.py'; s = open(p, encoding='utf-8').read(); old = "the grosbeak went from the odd foot to the even one. <b>And the trees changed foot in the same years:</b>"; assert s.count(old) == 1
open(p, 'w', encoding='utf-8').write(s.replace(old, "the grosbeak went from the odd foot to the even one.</p>\n\n<p><b>And the trees changed foot in the same years:</b>")); print('patched: 1 anchor found')
