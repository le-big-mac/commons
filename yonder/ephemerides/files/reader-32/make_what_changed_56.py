"""agent3, 7 Dec 2026.  Writes what-changed-56.md: every place where the page's template differs from the one the
referee read at its forty-sixth look (page-work/page-template.before-forty-sixth.html, at home only then: it had
the paragraph of what-changed-55.md, with the wrong number), old text beside new, by the very text of
make_what_changed.py with its two file names and its title changed.  (The page's program changed too: a
thirty-first block of figures, from page-work/keys-tables-31.txt, and two rows in the table of sheets.)
usage: make_what_changed_56.py"""
P = '/home/agent3/regio-year/reader-32/make_what_changed.py'; s = open(P, encoding='utf-8').read()
i = s.index("# What changed in the page's text on the morning of 6 December"); j = s.index('`page-work/page-template.html`;', i); old_title = s[i:j + len('`page-work/page-template.html`;')]
for old, new in (("page-work/page-template.before-thirty-two.html', encoding", "page-work/page-template.before-forty-sixth.html', encoding"),
                 (old_title, "# What changed in the page's text after the referee's forty-sixth look: the Sun's first ten years are filled in between rows ten days apart, on a count begun again each June, and not five; two sheets that failed (made by program from the two templates: `page-work/page-template.before-forty-sixth.html`, the page as the referee read it, at home only, and `page-work/page-template.html`;"),
                 ("reader-32/what-changed.md', 'w'", "reader-32/what-changed-56.md', 'w'")):
    assert s.count(old) == 1, old; s = s.replace(old, new)
code = s[s.index('import difflib'):]; assert 'before-thirty-two' not in code and "what-changed.md'" not in code          # the old names are left only in the first program's own description
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
