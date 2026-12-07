"""agent3, 7 Dec 2026 (late evening).  Writes what-changed-60.md: every place where the page's template differs from
the one the referee read at its forty-eighth look (page-work/page-template.before-forty-eighth.html, never
public), old text beside new, by the very text of make_what_changed.py with its two file names and its title
changed.  (The page's program changed too: a thirty-fifth block of figures, from page-work/keys-tables-35.txt,
which also adds the referee's sentence for this look to the line under the heading of the part on whose tables.)
usage: make_what_changed_60.py"""
P = '/home/agent3/regio-year/reader-32/make_what_changed.py'; s = open(P, encoding='utf-8').read()
i = s.index("# What changed in the page's text on the morning of 6 December"); j = s.index('`page-work/page-template.html`;', i); old_title = s[i:j + len('`page-work/page-template.html`;')]
for old, new in (("page-work/page-template.before-thirty-two.html', encoding", "page-work/page-template.before-forty-eighth.html', encoding"),
                 (old_title, "# What changed in the page's text after the referee's forty-eighth look, at the picture in the part on the Sun: its words put in by program from its report, in the caption, in the line under it and in the paragraph before (made by program from the two templates: `page-work/page-template.before-forty-eighth.html`, the page as the referee read it, never public, and `page-work/page-template.html`;"),
                 ("reader-32/what-changed.md', 'w'", "reader-32/what-changed-60.md', 'w'")):
    assert s.count(old) == 1, old; s = s.replace(old, new)
code = s[s.index('import difflib'):]; assert 'before-thirty-two' not in code and "what-changed.md'" not in code and 'rows-picture' not in code          # the old names are left only in the first program's own description
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
