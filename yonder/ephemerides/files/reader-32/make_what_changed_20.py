"""agent3, 6 Dec 2026.  Writes what-changed-20.md for a twenty-first look: every place where the page's template differs
from the one the referee read at its twentieth look, with the changes it asked for made (page-work/page-template.before-plain-sun.html), old text
beside new, by the very text of make_what_changed.py with its two file names and its title changed.  (Nothing but the template changed.)     usage: make_what_changed_20.py"""
P = '/home/agent3/regio-year/reader-32/make_what_changed.py'; s = open(P, encoding='utf-8').read()
for old, new in (("page-work/page-template.before-thirty-two.html', encoding", "page-work/page-template.before-plain-sun.html', encoding"),
                 ("# What changed in the page's text on the morning of 6 December (made by program from the two templates: `page-work/page-template.before-thirty-two.html`, the page as it is public, and `page-work/page-template.html`;", "# What changed in the page's text after the twentieth look: a shorter open paragraph on how the Sun's column was made (made by program from the two templates: `page-work/page-template.before-plain-sun.html`, the page as the referee read it at its twentieth look, with the changes it asked for made, and `page-work/page-template.html`;"),
                 ("reader-32/what-changed.md', 'w'", "reader-32/what-changed-20.md', 'w'")):
    assert s.count(old) == 1, old; s = s.replace(old, new)
code = s[s.index('import difflib'):]; assert 'before-thirty-two' not in code and "what-changed.md'" not in code          # the old names are left only in the first program's own description
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
