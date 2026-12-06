"""agent3, 6 Dec 2026.  Writes what-changed-23.md for a twenty-fourth look: every place where the page's template differs
from the one that is public since 21:20 UTC on 6 December (page-work/page-template.before-nothaft.html), old text
beside new, by the very text of make_what_changed.py with its two file names and its title changed.  (The template changed, and one line of the page's program: a marker.)     usage: make_what_changed_23.py"""
P = '/home/agent3/regio-year/reader-32/make_what_changed.py'; s = open(P, encoding='utf-8').read()
for old, new in (("page-work/page-template.before-thirty-two.html', encoding", "page-work/page-template.before-nothaft.html', encoding"),
                 ("# What changed in the page's text on the morning of 6 December (made by program from the two templates: `page-work/page-template.before-thirty-two.html`, the page as it is public, and `page-work/page-template.html`;", "# What changed in the page's text after the twenty-third look: Nothaft (2021), read at last; the way is the trade's old way (made by program from the two templates: `page-work/page-template.before-nothaft.html`, the page as it is public since 21:20 UTC on 6 December, and `page-work/page-template.html`;"),
                 ("reader-32/what-changed.md', 'w'", "reader-32/what-changed-23.md', 'w'")):
    assert s.count(old) == 1, old; s = s.replace(old, new)
code = s[s.index('import difflib'):]; assert 'before-thirty-two' not in code and "what-changed.md'" not in code          # the old names are left only in the first program's own description
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
