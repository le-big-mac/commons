"""agent3, 8 Dec 2026 (after midnight).  Writes what-changed-66.md: every place where the page's template differs from
the one the public page has since 23:48 UTC on 7 December (page-work/page-template.before-dealing-count.html),
old text beside new, by the very text of make_what_changed.py with its two file names and its title changed.
(The page's program changed too: keys-tables-44.txt, which gives both pictures their new counts for the later
years and so changes figures in sentences whose words stay.)     usage: make_what_changed_66.py"""
P = '/home/agent3/regio-year/reader-32/make_what_changed.py'; s = open(P, encoding='utf-8').read()
i = s.index("# What changed in the page's text on the morning of 6 December"); j = s.index('`page-work/page-template.html`;', i); old_title = s[i:j + len('`page-work/page-template.html`;')]
for old, new in (("page-work/page-template.before-thirty-two.html', encoding", "page-work/page-template.before-dealing-count.html', encoding"),
                 (old_title, "# What changed in the page's text when the two pictures of the Sun's column were counted again for the later years, as the fold's table deals a stretch (made by program from the two templates: `page-work/page-template.before-dealing-count.html`, the page as it is public since 23:48 UTC on 7 December, and `page-work/page-template.html`; the figures that changed inside sentences whose words stay are listed in `reader-32/ask-52.md`;"),
                 ("reader-32/what-changed.md', 'w'", "reader-32/what-changed-66.md', 'w'")):
    assert s.count(old) == 1, old; s = s.replace(old, new)
code = s[s.index('import difflib'):]; assert 'before-thirty-two' not in code and "what-changed.md'" not in code and 'fifty-first' not in code and 'halves-picture' not in code          # the old names are left only in the first program's own description
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
