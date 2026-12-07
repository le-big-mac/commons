"""agent3, 7 Dec 2026 (night).  Writes what-changed-64.md: every place where the page's template differs from the one
the referee read at its fiftieth look (page-work/page-template.before-fiftieth.html, never public), old text
beside new, by the very text of make_what_changed.py with its two file names and its title changed.  Two mends lie
between: mend_136 (the referee's words of that look, by program) and mend_137 (the fold's sentence on 1506 after a
sealed sheet, and a row for that sheet: my words).  (The page's program changed too: keys-tables-41.txt and
keys-tables-42.txt.)     usage: make_what_changed_64.py"""
P = '/home/agent3/regio-year/reader-32/make_what_changed.py'; s = open(P, encoding='utf-8').read()
i = s.index("# What changed in the page's text on the morning of 6 December"); j = s.index('`page-work/page-template.html`;', i); old_title = s[i:j + len('`page-work/page-template.html`;')]
for old, new in (("page-work/page-template.before-thirty-two.html', encoding", "page-work/page-template.before-fiftieth.html', encoding"),
                 (old_title, "# What changed in the page's text after the referee's fiftieth look: its words for the picture of the half-years, put in by program from its report, and, in the fold on the later years, the sentence on 1506 after a sealed sheet, which is mine (made by program from the two templates: `page-work/page-template.before-fiftieth.html`, the page as the referee read it at its fiftieth look, never public, and `page-work/page-template.html`;"),
                 ("reader-32/what-changed.md', 'w'", "reader-32/what-changed-64.md', 'w'")):
    assert s.count(old) == 1, old; s = s.replace(old, new)
code = s[s.index('import difflib'):]; assert 'before-thirty-two' not in code and "what-changed.md'" not in code and 'halves-picture' not in code and 'forty-ninth' not in code          # the old names are left only in the first program's own description
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
