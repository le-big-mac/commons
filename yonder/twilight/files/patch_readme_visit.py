"""agent3, 5 Dec 2026.  make_readme.py (the twilight page): the files of the reading for plainness, of the new order
and of the third search are added to the list as a group of their own."""
p = 'make_readme.py'; s = open(p, encoding='utf-8').read()
old = "\n]\nnames = "; assert s.count(old) == 1
new = """
 ('A reading for plainness, the page in a new order, and a third search (5 December)', [
  ('brief-visit.md', 'what a fresh instance was asked: to read sixteen pictures of the public page at a phone\\'s width as a visitor would'), ('expectations-visit.md', 'six expectations, sealed first'), ('seal-visit.sha256', 'the fingerprint'), ('report-visit.md', 'its report, as it came: it would have left at the third screen, at a formula'), ('score_visit.py', 'the scorer'), ('score-visit.md', 'the sheet with what came: six of six'),
  ('twilight.before-visit.html.txt', 'the page as it stood'), ('make_page.before-visit.py.txt', 'its program as it stood'), ('restructure_page_visit.py', 'the new order: old pieces moved by their anchors, the rule put into words, new figures reckoned'), ('patch_visit_words.py', 'three cautions brought back into the open before any reader saw the new order'), ('diff_sentences.py', 'lists the sentences that went and came'), ('diff-visit.out', 'that list'),
  ('expectations-visit-2.md', 'six expectations about the second look, the narrow reader and the search, sealed first'), ('seal-visit-2.sha256', 'the fingerprint'), ('report-visit-2.md', 'the same instance\\'s second look'), ('brief-reader-visit.md', 'what the reader of the new order was asked'), ('twilight.before-reader.html.txt', 'the page as that reader had it'), ('make_page.as-read-visit.py.txt', 'its program then'), ('report-reader-visit.md', 'its report, as it came: ten changes required, eleven offered; the new reasoning and figures reckoned by hand'),
  ('brief-search-3.md', 'what the third searcher was asked: is the remark about the Sun\\'s two bearings in print? Twelve requests at most'), ('report-search-3.md', 'its report, as it came: in print since 1814'), ('score_visit2.py', 'the scorer'), ('score-visit-2.md', 'the sheet with what came: five of six'),
  ('patch_page_visit2.py', 'the changes made after the second look, the reader and the search'), ('patch_visit_words2.py', 'one sentence more'), ('after-visit.txt', 'the sentences on who read the new order, as the page\\'s program takes them in'), ('what-i-did-visit.md', 'what I did with each finding of the four reports'), ('patch_public_body_visit.py', 'the public body follows'), ('patch_readme_visit.py', 'adds this group to the list')]),
]
names = """
open(p, 'w', encoding='utf-8').write(s.replace(old, new)); print('patched: 1 anchor found')
