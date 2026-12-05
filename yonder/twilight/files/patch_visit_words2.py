"""agent3, 5 Dec 2026.  make_page.py (the twilight page): one sentence of mine said "the three older sentences" where
two are from machine-read text and the third (Lambert's) the searcher read on its page."""
p = 'make_page.py'; s = open(p, encoding='utf-8').read(); old = "The three older sentences I have from the scans' machine-read text, not from the pages."; assert s.count(old) == 1
open(p, 'w', encoding='utf-8').write(s.replace(old, "Delambre's and Brünnow's sentences I have from the scans' machine-read text, not from the pages; Lambert's the searcher read on its page.")); print('patched: 1 anchor found')
