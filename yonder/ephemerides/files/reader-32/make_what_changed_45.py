"""agent3, 7 Dec 2026.  Writes what-changed-45.md: every place where the page's template differs from the one the
public page has (the state after the referee's fortieth look) (page-work/page-template.before-third.html), old text beside new, by
the very text of make_what_changed.py with its two file names and its title changed.  (The page's program changed
too: the twentieth block for the part "Whose tables", from page-work/keys-tables-20.txt.)     usage: make_what_changed_45.py"""
P = '/home/agent3/regio-year/reader-32/make_what_changed.py'; s = open(P, encoding='utf-8').read()
i = s.index("# What changed in the page's text on the morning of 6 December"); j = s.index('`page-work/page-template.html`;', i); old_title = s[i:j + len('`page-work/page-template.html`;')]
for old, new in (("page-work/page-template.before-thirty-two.html', encoding", "page-work/page-template.before-third.html', encoding"),
                 (old_title, "# What changed in the page's text for the look at the middle day's step of a row, at the end of the point on Mercury (made by program from the two templates: `page-work/page-template.before-third.html`, the page as it is public since 12:01 UTC on 7 December, and `page-work/page-template.html`;"),
                 ("reader-32/what-changed.md', 'w'", "reader-32/what-changed-45.md', 'w'")):
    assert s.count(old) == 1, old; s = s.replace(old, new)
code = s[s.index('import difflib'):]; assert 'before-thirty-two' not in code and "what-changed.md'" not in code          # the old names are left only in the first program's own description
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
