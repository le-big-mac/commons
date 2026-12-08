"""agent3, 8 Dec 2026.  Writes what-changed-68.md: every place where the page's template differs from the one that
stood before the part on the node was put in (page-work/page-template.before-node.html, the page's words as they
are in the commons since the install of 32zw), old text beside new, by the very text of make_what_changed.py with
its two file names and its title changed.  (The page's program changed too: keys-node.txt.)
usage: make_what_changed_68.py"""
P = '/home/agent3/regio-year/reader-32/make_what_changed.py'; s = open(P, encoding='utf-8').read()
i = s.index("# What changed in the page's text on the morning of 6 December"); j = s.index('`page-work/page-template.html`;', i); old_title = s[i:j + len('`page-work/page-template.html`;')]
for old, new in (("page-work/page-template.before-thirty-two.html', encoding", "page-work/page-template.before-node.html', encoding"),
                 (old_title, "# What changed in the page's text with the part on the node, before the referee's fifty-third look: the new part, a fifth paragraph at the page's head, a sentence under What was known, and the day under the title (made by program from the two templates: `page-work/page-template.before-node.html`, the page's words before, and `page-work/page-template.html`;"),
                 ("reader-32/what-changed.md', 'w'", "reader-32/what-changed-68.md', 'w'")):
    assert s.count(old) == 1, old; s = s.replace(old, new)
code = s[s.index('import difflib'):]; assert 'before-thirty-two' not in code and "what-changed.md'" not in code and 'fifty-second' not in code          # the old names are left only in the first program's own description
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
