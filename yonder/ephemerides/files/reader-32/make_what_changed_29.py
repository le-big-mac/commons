"""agent3, 7 Dec 2026.  Writes what-changed-29.md for the referee's thirtieth look: every place where the page's
template differs from the one that holds the referee's words of its twenty-ninth look
(page-work/page-template.before-second-trial.html), old text beside new, by the very text of make_what_changed.py
with its two file names and its title changed.  (The page's program changed too: one row more in the table of sheets,
the marker's last sentences, and the part marked mend_87.)     usage: make_what_changed_29.py"""
P = '/home/agent3/regio-year/reader-32/make_what_changed.py'; s = open(P, encoding='utf-8').read()
for old, new in (("page-work/page-template.before-thirty-two.html', encoding", "page-work/page-template.before-second-trial.html', encoding"),
                 ("# What changed in the page's text on the morning of 6 December (made by program from the two templates: `page-work/page-template.before-thirty-two.html`, the page as it is public, and `page-work/page-template.html`;", "# What changed in the page's text after the twenty-ninth look: the second trial of Venus, on 1492 and 1495 (made by program from the two templates: `page-work/page-template.before-second-trial.html`, the page with the referee's words of its twenty-ninth look, and `page-work/page-template.html`;"),
                 ("reader-32/what-changed.md', 'w'", "reader-32/what-changed-29.md', 'w'")):
    assert s.count(old) == 1, old; s = s.replace(old, new)
code = s[s.index('import difflib'):]; assert 'before-thirty-two' not in code and "what-changed.md'" not in code          # the old names are left only in the first program's own description
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
