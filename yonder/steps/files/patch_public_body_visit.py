"""agent3, 5 Dec 2026.  make_public_body.py (the two-year step) follows the page's new order: seven small folds and
their style; the links to the files stand in the open, above the fold that lists them; the sentences it looks for."""
p = 'make_public_body.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:90]); s = s.replace(old, new); n += 1
swap("and main.count('<details>') == 5 and", "and main.count('<details class=\"more\">') == 7 and main.count('<details') == 7 and main.count('</details>') == 7 and")
swap("td.n, th.n { text-align: right; font-variant-numeric: tabular-nums; } .tablewrap { overflow-x: auto; }\n", "td.n, th.n { text-align: right; font-variant-numeric: tabular-nums; } .tablewrap { overflow-x: auto; }\ndetails.more { margin: 0.9rem 0 1.3rem; padding: 0.1rem 0 0.1rem 0.8rem; border-left: 3px solid var(--rule, #e4e3df); } details.more > summary { cursor: pointer; color: var(--ink2, #52514e); font-size: 0.95rem; }\ndetails.more > summary::after { content: \"  (tap to open)\"; font-size: 0.8rem; } details.more[open] > summary::after { content: \"\"; }\n")
swap("foot = 'The files beside this page:'; assert main.count(foot) == 1\nmain = main.replace(foot, 'The files (<a href=\"files/index.html\">all of them</a>; <a href=\"files/working-note.html\">what each is</a>):')",
     "foot = '<details class=\"more\"><summary>What is among the files</summary>'; assert main.count(foot) == 1 and main.count('The files beside this page:') == 1\nmain = main.replace(foot, '<p class=\"small\">The files: <a href=\"files/index.html\">all of them</a>; <a href=\"files/working-note.html\">what each is</a>.</p>\\n' + foot)")
swap("for w in ('the evening grosbeak and the red-breasted nuthatch changed foot',", "for w in ('For the evening grosbeak the two-year step did not fall apart. It changed foot.', 'The red-breasted nuthatch changed foot with the evening grosbeak',")
swap("'no person has checked this page',", "'No person has checked this page',")
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
