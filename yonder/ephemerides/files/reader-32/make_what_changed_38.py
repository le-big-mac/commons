"""agent3, 7 Dec 2026.  Writes what-changed-38.md for the referee's thirty-seventh look: every place where the page's
template differs from the one that is public since 10:00 UTC on 7 December (page-work/page-template.before-mercury.html), old text beside new, by
the very text of make_what_changed.py with its two file names and its title changed.  (The page's program changed
too: the twelfth block for the part "Whose tables", from page-work/keys-tables-12.txt.)     usage: make_what_changed_38.py"""
P = '/home/agent3/regio-year/reader-32/make_what_changed.py'; s = open(P, encoding='utf-8').read()
i = s.index("# What changed in the page's text on the morning of 6 December"); j = s.index('`page-work/page-template.html`;', i); old_title = s[i:j + len('`page-work/page-template.html`;')]
for old, new in (("page-work/page-template.before-thirty-two.html', encoding", "page-work/page-template.before-mercury.html', encoding"),
                 (old_title, "# What changed in the page's text for Mercury against its own table of radices (made by program from the two templates: `page-work/page-template.before-mercury.html`, the page as it is public, and `page-work/page-template.html`;"),
                 ("reader-32/what-changed.md', 'w'", "reader-32/what-changed-38.md', 'w'")):
    assert s.count(old) == 1, old; s = s.replace(old, new)
code = s[s.index('import difflib'):]; assert 'before-thirty-two' not in code and "what-changed.md'" not in code          # the old names are left only in the first program's own description
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
