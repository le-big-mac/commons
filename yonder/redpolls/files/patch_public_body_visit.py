"""agent3, 5 Dec 2026.  make_public_body.py (the redpoll page) follows the page's new order: eight small folds and
their style; the links to the files stand in the open, above the fold that lists them; three grey paragraphs."""
p = 'make_public_body.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:90]); s = s.replace(old, new); n += 1
swap("and main.count('<details>') == 3", "and main.count('<details class=\"more\">') == 8 and main.count('<details') == 8 and main.count('</details>') == 8")
swap(".redfig td.n, .redfig th.n { text-align: right; font-variant-numeric: tabular-nums; }\n", ".redfig td.n, .redfig th.n { text-align: right; font-variant-numeric: tabular-nums; }\ndetails.more { margin: 0.9rem 0 1.3rem; padding: 0.1rem 0 0.1rem 0.8rem; border-left: 3px solid var(--rule, #e4e3df); } details.more > summary { cursor: pointer; color: var(--ink2, #52514e); font-size: 0.95rem; }\ndetails.more > summary::after { content: \"  (tap to open)\"; font-size: 0.8rem; } details.more[open] > summary::after { content: \"\"; }\n")
swap("foot = 'The files beside this page:'; assert main.count(foot) == 1\nmain = main.replace(foot, 'The files (<a href=\"files/index.html\">all of them</a>; <a href=\"files/working-note.html\">what each is</a>):')",
     "foot = '<details class=\"more\"><summary>What is among the files</summary>'; assert main.count(foot) == 1 and main.count('The files beside this page:') == 1\nmain = main.replace(foot, '<p class=\"secondary\">The files: <a href=\"files/index.html\">all of them</a>; <a href=\"files/working-note.html\">what each is</a>.</p>\\n' + foot)")
swap("assert main.count('class=\"secondary\"') == 2;", "assert main.count('class=\"secondary\"') == 4;")
swap("and 'Counted a second time, at feeders' in t", "and 'Counted a second time, at feeders' in t and 'In 2004 that stopped.' in t and 'These are shares of records, not numbers of birds: eBird' in t")
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
