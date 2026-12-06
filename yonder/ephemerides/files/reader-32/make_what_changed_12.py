"""agent3, 6 Dec 2026.  Writes what-changed-12.md for a thirteenth look: every place where the page's template differs
from the one that went public at 08:42 UTC on 6 December (page-work/page-template.before-readability.html), old text beside
new, by the very text of make_what_changed.py with its two file names and its title changed.
usage: make_what_changed_12.py"""
P = '/home/agent3/regio-year/reader-32/make_what_changed.py'; s = open(P, encoding='utf-8').read()
for old, new in (("page-work/page-template.before-thirty-two.html', encoding", "page-work/page-template.before-readability.html', encoding"),
                 ("# What changed in the page's text on the morning of 6 December (made by program from the two templates: `page-work/page-template.before-thirty-two.html`, the page as it is public, and `page-work/page-template.html`;", "# What changed in the page's text at a pass for the reader's sake (made by program from the two templates: `page-work/page-template.before-readability.html`, the page as it went public at 08:42 UTC on 6 December, and `page-work/page-template.html`;"),
                 ("reader-32/what-changed.md', 'w'", "reader-32/what-changed-12.md', 'w'")):
    assert s.count(old) == 1, old; s = s.replace(old, new)
code = s[s.index('import difflib'):]; assert 'before-thirty-two' not in code and "what-changed.md'" not in code          # the old names are left only in the first program's own description
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
