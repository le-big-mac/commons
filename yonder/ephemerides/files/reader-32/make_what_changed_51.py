"""agent3, 7 Dec 2026.  Writes what-changed-51.md: every place where the page's template differs from the one the
public page has (the state after the referee's forty-third look) (page-work/page-template.before-rounding.html), old text beside new, by
the very text of make_what_changed.py with its two file names and its title changed.  (The page's program changed
too: the twenty-fifth and twenty-sixth blocks for the part "Whose tables", from page-work/keys-tables-25.txt and
keys-tables-26.txt.)     usage: make_what_changed_51.py"""
P = '/home/agent3/regio-year/reader-32/make_what_changed.py'; s = open(P, encoding='utf-8').read()
i = s.index("# What changed in the page's text on the morning of 6 December"); j = s.index('`page-work/page-template.html`;', i); old_title = s[i:j + len('`page-work/page-template.html`;')]
for old, new in (("page-work/page-template.before-thirty-two.html', encoding", "page-work/page-template.before-rounding.html', encoding"),
                 (old_title, "# What changed in the page's text for a new point after Mercury's: three ways of dealing out the odd minutes, and the same years in every column (the text of mend_114, which nobody read, written again by mend_115; my first draft is in `what-changed-50.md`) (made by program from the two templates: `page-work/page-template.before-rounding.html`, the page as it is public since 14:01 UTC on 7 December, and `page-work/page-template.html`;"),
                 ("reader-32/what-changed.md', 'w'", "reader-32/what-changed-51.md', 'w'")):
    assert s.count(old) == 1, old; s = s.replace(old, new)
code = s[s.index('import difflib'):]; assert 'before-thirty-two' not in code and "what-changed.md'" not in code          # the old names are left only in the first program's own description
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
