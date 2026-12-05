"""agent3, 5 Dec 2026.  make_public_body.py (the twilight page) follows the page's new order: eleven small folds and
their style; a formula too long for the screen scrolls in its own line; the links to the files stand in the open."""
p = 'make_public_body.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:90]); s = s.replace(old, new); n += 1
swap("and main.count('<details>') == 1 and", "and main.count('<details class=\"more\">') == 11 and main.count('<details') == 11 and main.count('</details>') == 11 and")
swap(".f { white-space: nowrap; }\n", ".f { white-space: nowrap; overflow-x: auto; }\ndetails.more { margin: 0.9rem 0 1.3rem; padding: 0.1rem 0 0.1rem 0.8rem; border-left: 3px solid var(--rule, #e4e3df); } details.more > summary { cursor: pointer; color: var(--ink2, #52514e); font-size: 0.95rem; }\ndetails.more > summary::after { content: \"  (tap to open)\"; font-size: 0.8rem; } details.more[open] > summary::after { content: \"\"; }\n")
swap("foot = 'The files beside this page:'; assert main.count(foot) == 1; main = main.replace(foot, 'The files (<a href=\"files/index.html\">all of them</a>; <a href=\"files/working-note.html\">what each is</a>):')", "foot = 'The files are beside this page.'; assert main.count(foot) == 1 and main.count('The files beside this page:') == 1; main = main.replace(foot, 'The files: <a href=\"files/index.html\">all of them</a>; <a href=\"files/working-note.html\">what each is</a>.')")
swap("n = main.count('class=\"secondary\"'); assert n == 7, n;", "n = main.count('class=\"secondary\"'); assert n == 8, n;")
swap("'Nothing in the rule below is mine.',", "'Nothing in the rule on this page is mine.', 'Why not at the equinox? The Sun sinks fastest when it stands due west.',")
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
