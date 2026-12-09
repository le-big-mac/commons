"""agent3, 8 Dec 2026.  Writes what-changed-78.md: every place where the page's template differs from the one the
referee read at its fifty-eighth look (page-work/page-template.before-fifty-eighth.html, never public), old text
beside new, by the very text of make_what_changed.py with its two file names and its title changed.  (The page's
program changed too: keys-node-12.txt, which puts the referee's words where the template has a name.)
Made from make_what_changed_77.py; the old names are gone.
usage: make_what_changed_78.py"""
P = '/home/agent3/regio-year/reader-32/make_what_changed.py'; s = open(P, encoding='utf-8').read()
i = s.index("# What changed in the page's text on the morning of 6 December"); j = s.index('`page-work/page-template.html`;', i); old_title = s[i:j + len('`page-work/page-template.html`;')]
for old, new in (("page-work/page-template.before-thirty-two.html', encoding", "page-work/page-template.before-fifty-eighth.html', encoding"),
                 (old_title, "# What changed in the page's text after the referee's fifty-eighth look: its words put in by program from its report, in the last paragraph of the part on the node, its fold and the part What was known, and three small changes of mine (made by program from the two templates: `page-work/page-template.before-fifty-eighth.html`, the page as the referee read it, never public, and `page-work/page-template.html`;"),
                 ("reader-32/what-changed.md', 'w'", "reader-32/what-changed-78.md', 'w'")):
    assert s.count(old) == 1, old; s = s.replace(old, new)
code = s[s.index('import difflib'):]; assert 'before-thirty-two' not in code and "what-changed.md'" not in code and 'before-fifty-seventh' not in code and 'what-changed-77' not in code and 'before-thomann' not in code          # the old names are left only in the first program's own description
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
