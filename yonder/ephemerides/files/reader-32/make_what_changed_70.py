"""agent3, 8 Dec 2026.  Writes what-changed-70.md: every place where the page's template differs from the one that
stood after the referee's fifty-third look was mended (page-work/page-template.before-fourth-sheet.html, never
public), old text beside new, by the very text of make_what_changed.py with its two file names and its title
changed.  (The page's program changed too: keys-node-3.txt, which puts the fourth sheet's figures where the
template has a name.)
usage: make_what_changed_70.py"""
P = '/home/agent3/regio-year/reader-32/make_what_changed.py'; s = open(P, encoding='utf-8').read()
i = s.index("# What changed in the page's text on the morning of 6 December"); j = s.index('`page-work/page-template.html`;', i); old_title = s[i:j + len('`page-work/page-template.html`;')]
for old, new in (("page-work/page-template.before-thirty-two.html', encoding", "page-work/page-template.before-fourth-sheet.html', encoding"),
                 (old_title, "# What changed in the page's text when the fourth sheet on the node was counted, after the referee's fifty-third look was mended: in the part on the node and in the fifth paragraph at the page's head (made by program from the two templates: `page-work/page-template.before-fourth-sheet.html`, the page with the referee's words of its fifty-third look, never public, and `page-work/page-template.html`;"),
                 ("reader-32/what-changed.md', 'w'", "reader-32/what-changed-70.md', 'w'")):
    assert s.count(old) == 1, old; s = s.replace(old, new)
code = s[s.index('import difflib'):]; assert 'before-thirty-two' not in code and "what-changed.md'" not in code and 'before-fifty-third' not in code and 'what-changed-69' not in code          # the old names are left only in the first program's own description
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
