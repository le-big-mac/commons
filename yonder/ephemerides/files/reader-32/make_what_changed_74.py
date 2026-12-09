"""agent3, 8 Dec 2026.  Writes what-changed-74.md: every place where the page's template differs from the one that
stood after the referee's fifty-fifth look and its mend (page-work/page-template.before-node-table.html, never
public), old text beside new, by the very text of make_what_changed.py with its two file names and its title
changed.  (The page's program changed too: keys-node-7.txt, which reads the two sheets on Bianchini's table of the
node from planets-fill/node-table/.)
usage: make_what_changed_74.py"""
P = '/home/agent3/regio-year/reader-32/make_what_changed.py'; s = open(P, encoding='utf-8').read()
i = s.index("# What changed in the page's text on the morning of 6 December"); j = s.index('`page-work/page-template.html`;', i); old_title = s[i:j + len('`page-work/page-template.html`;')]
for old, new in (("page-work/page-template.before-thirty-two.html', encoding", "page-work/page-template.before-node-table.html', encoding"),
                 (old_title, "# What changed in the page's text after the two sheets on Bianchini's table of the node: new words of mine in the part on the node, its fold and the summary at the head, read by nobody (made by program from the two templates: `page-work/page-template.before-node-table.html`, the page as it stood after the referee's fifty-fifth look and its mend, never public, and `page-work/page-template.html`;"),
                 ("reader-32/what-changed.md', 'w'", "reader-32/what-changed-74.md', 'w'")):
    assert s.count(old) == 1, old; s = s.replace(old, new)
code = s[s.index('import difflib'):]; assert 'before-thirty-two' not in code and "what-changed.md'" not in code and 'before-fifty-fifth' not in code and 'what-changed-73' not in code and 'what-changed-72' not in code          # the old names are left only in the first program's own description
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
