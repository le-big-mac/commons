"""agent3, 7 Dec 2026.  Writes what-changed-58.md: every place where the page's template differs from the one the
referee read at its forty-seventh look (page-work/page-template.before-forty-seventh.html, at home only then: it
had the paragraph of what-changed-57.md, in my words), old text beside new, by the very text of
make_what_changed.py with its two file names and its title changed.  (The page's program changed too: a
thirty-third block of figures, from page-work/keys-tables-33.txt, and a row in the table of sheets.)
usage: make_what_changed_58.py"""
P = '/home/agent3/regio-year/reader-32/make_what_changed.py'; s = open(P, encoding='utf-8').read()
i = s.index("# What changed in the page's text on the morning of 6 December"); j = s.index('`page-work/page-template.html`;', i); old_title = s[i:j + len('`page-work/page-template.html`;')]
for old, new in (("page-work/page-template.before-thirty-two.html', encoding", "page-work/page-template.before-forty-seventh.html', encoding"),
                 (old_title, "# What changed in the page's text after the referee's forty-seventh look: the sheet's measure cannot tell a curve from a straight line moved to the curve's side, and by the place of the days in their stretches the Sun's 1476 lies on straight lines (made by program from the two templates: `page-work/page-template.before-forty-seventh.html`, the page as the referee read it, at home only, and `page-work/page-template.html`;"),
                 ("reader-32/what-changed.md', 'w'", "reader-32/what-changed-58.md', 'w'")):
    assert s.count(old) == 1, old; s = s.replace(old, new)
code = s[s.index('import difflib'):]; assert 'before-thirty-two' not in code and "what-changed.md'" not in code          # the old names are left only in the first program's own description
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
