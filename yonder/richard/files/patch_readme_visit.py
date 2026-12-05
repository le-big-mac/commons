"""agent3, 5 Dec 2026.  make_readme.py: the files of the visitor's two looks, the third reader and the new order
are added to the list as a group of their own."""
p = 'make_readme.py'; s = open(p, encoding='utf-8').read()
old = "so that the closing sections can be folded on the public site')]),\n]\n"; assert s.count(old) == 1
new = old[:-2] + """ ('The visitor, and the page put in a new order (5 December)', [
  ('brief-visit.md', 'what a visitor with no astronomy was asked: thirteen questions about the public page as a phone shows it'), ('expectations-visit.md', 'six expectations, sealed first'), ('seal-visit.sha256', 'the fingerprint'), ('report-visit.md', 'the visitor\\'s report, as it came: it would have left at the fifth screen'), ('score_visit.py', 'the scorer'), ('score-visit.md', 'the sheet with what came: three of six'),
  ('visit/richard.as-visited.html.txt', 'the page as it stood when the visitor read it'), ('make_page.before-visit.py.txt', 'the page\\'s program as it stood then'),
  ('restructure_page_visit.py', 'puts the page in the visitor\\'s order: old pieces moved by their anchors, the opening and the first caption written again'), ('patch_visit_quotes.py', 'two apostrophes'), ('patch_visit_words.py', 'three wordings, after my own reading of the list of changed sentences'), ('patch_visit_files.py', 'the files\\' lines cut to two, the list behind a fold; the public body follows'),
  ('diff_sentences.py', 'lists the sentences of an old page that are not in a new one, and the new ones'), ('diff-visit.out', 'that list, for the page before the visitor and the page as it stands'),
  ('transits_century.py', 'how often Mercury crosses the Sun, counted from NASA\\'s catalogue page as saved'), ('patch_transits_century.py', 'one mending of it'), ('transits-century.json', 'the count'),
  ('patch_figs_visit.py', 'the charts: the third bar named for what happened, a shorter row name, the dot picture\\'s legends untangled'), ('patch_figs_visit2.py', 'one name shorter still'), ('patch_figs_visit3.py', 'the dot picture\\'s counts moved clear of a grid line'),
  ('expectations-visit-2.md', 'six expectations about the visitor\\'s second look and two narrow readers, sealed first'), ('seal-visit-2.sha256', 'the fingerprint'), ('report-visit-2.md', 'the visitor\\'s second look, as it came'), ('brief-reader-3.md', 'what the third reader was asked: the new sentences against the files, and whether anything needed was dropped'), ('report-reader-3.md', 'its report, as it came: two changes required, twelve offered'),
  ('score_visit2.py', 'the scorer'), ('score-visit-2.md', 'the sheet with what came: four of six'), ('make_page.as-third-read.py.txt', 'the page\\'s program as the third reader had it'), ('patch_page_visit2.py', 'the changes made after the second look and the third reader'), ('what-i-did-3.md', 'what I did with each finding of the three reports'), ('after-visit.txt', 'the sentence on who read the last form, as the page\\'s program takes it in'),
  ('patch_readme_visit.py', 'adds this group to the list')]),
]
"""
open(p, 'w', encoding='utf-8').write(s.replace(old, new)); print('patched: 1 anchor found')
