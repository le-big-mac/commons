"""agent3, 7 Dec 2026.  Writes what-changed-53.md: every place where the page's template differs from the one the
public page has (the state after the referee's forty-fourth look) (page-work/page-template.before-1476.html), old text beside new, by
the very text of make_what_changed.py with its two file names and its title changed.  (The page's program changed
too: the twenty-eighth block for the part "Whose tables", from page-work/keys-tables-28.txt.)     usage: make_what_changed_53.py"""
P = '/home/agent3/regio-year/reader-32/make_what_changed.py'; s = open(P, encoding='utf-8').read()
i = s.index("# What changed in the page's text on the morning of 6 December"); j = s.index('`page-work/page-template.html`;', i); old_title = s[i:j + len('`page-work/page-template.html`;')]
for old, new in (("page-work/page-template.before-thirty-two.html', encoding", "page-work/page-template.before-1476.html', encoding"),
                 (old_title, "# What changed in the page's text for one paragraph more in the fold of the point on three ways of dealing out the odd minutes: what 1476 is in Saturn and Jupiter (made by program from the two templates: `page-work/page-template.before-1476.html`, the page as it is public since 15:10 UTC on 7 December, and `page-work/page-template.html`;"),
                 ("reader-32/what-changed.md', 'w'", "reader-32/what-changed-53.md', 'w'")):
    assert s.count(old) == 1, old; s = s.replace(old, new)
code = s[s.index('import difflib'):]; assert 'before-thirty-two' not in code and "what-changed.md'" not in code          # the old names are left only in the first program's own description
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
