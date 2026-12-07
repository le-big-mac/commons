"""agent3, 7 Dec 2026 (night).  Writes what-changed-63.md: every place where the page's template differs from the one
the public page has since 22:38 UTC on 7 December (page-work/page-template.before-halves-picture.html), old text
beside new, by the very text of make_what_changed.py with its two file names and its title changed.  (The page's
program changed too: a thirty-ninth block of figures, from page-work/keys-tables-39.txt; and charts.js has one
drawing function more.)     usage: make_what_changed_63.py"""
P = '/home/agent3/regio-year/reader-32/make_what_changed.py'; s = open(P, encoding='utf-8').read()
i = s.index("# What changed in the page's text on the morning of 6 December"); j = s.index('`page-work/page-template.html`;', i); old_title = s[i:j + len('`page-work/page-template.html`;')]
for old, new in (("page-work/page-template.before-thirty-two.html', encoding", "page-work/page-template.before-halves-picture.html', encoding"),
                 (old_title, "# What changed in the page's text for a third picture, in the part on the Sun: all thirty-two years of the Sun's column cut into half-years at their June days, with its caption and a line under it (made by program from the two templates: `page-work/page-template.before-halves-picture.html`, the page as it is public since 22:38 UTC on 7 December, and `page-work/page-template.html`;"),
                 ("reader-32/what-changed.md', 'w'", "reader-32/what-changed-63.md', 'w'")):
    assert s.count(old) == 1, old; s = s.replace(old, new)
code = s[s.index('import difflib'):]; assert 'before-thirty-two' not in code and "what-changed.md'" not in code and 'days-picture' not in code and 'forty-ninth' not in code          # the old names are left only in the first program's own description
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
