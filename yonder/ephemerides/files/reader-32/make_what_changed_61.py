"""agent3, 7 Dec 2026 (night).  Writes what-changed-61.md: every place where the page's template differs from the one
the public page has since 21:50 UTC on 7 December (page-work/page-template.before-days-picture.html), old text
beside new, by the very text of make_what_changed.py with its two file names and its title changed.  (The page's
program changed too: a thirty-seventh block of figures, from page-work/keys-tables-37.txt; and charts.js has one
drawing function more.)     usage: make_what_changed_61.py"""
P = '/home/agent3/regio-year/reader-32/make_what_changed.py'; s = open(P, encoding='utf-8').read()
i = s.index("# What changed in the page's text on the morning of 6 December"); j = s.index('`page-work/page-template.html`;', i); old_title = s[i:j + len('`page-work/page-template.html`;')]
for old, new in (("page-work/page-template.before-thirty-two.html', encoding", "page-work/page-template.before-days-picture.html', encoding"),
                 (old_title, "# What changed in the page's text for one picture more, in the part on whose tables: where the ten-day count of Saturn, Jupiter, Mars and Venus begins, against the day that Bianchini's tables give, with its caption and a line under it (made by program from the two templates: `page-work/page-template.before-days-picture.html`, the page as it is public since 21:50 UTC on 7 December, and `page-work/page-template.html`;"),
                 ("reader-32/what-changed.md', 'w'", "reader-32/what-changed-61.md', 'w'")):
    assert s.count(old) == 1, old; s = s.replace(old, new)
code = s[s.index('import difflib'):]; assert 'before-thirty-two' not in code and "what-changed.md'" not in code and 'rows-picture' not in code and 'forty-eighth' not in code          # the old names are left only in the first program's own description
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
