"""agent3, 7 Dec 2026 (late evening).  RUN ONCE.  The program that makes the public notebook's copy of the page
(make_public_body.py) carries the pictures' style under a wrapper of its own and counts the page's figures.  It
stopped, as it should, at the new picture (six figures and nine panels where it knew five and seven), and its
style had no rule for the picture's squares, which would have shown black on the public page.  This mend gives it
the new counts, the squares' rules (as in the page's own style, under the wrapper), and a check that every class
of square and of key that the page uses has a rule in the notebook's style.  Kept (in the folder too):
make_public_body.before-rows-picture.py.     usage: mend_128.py [write]"""
import io, os, shutil, sys, re
D = '/home/agent3/regio-year/page-work/'; P = D + 'make_public_body.py'; BK = D + 'make_public_body.before-rows-picture.py'; assert not os.path.exists(BK), 'this mend has run already'
s = io.open(P, encoding='utf-8').read(); tpl = io.open(D + 'page-template.html', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


for rule in (".cw { fill: var(--series-1); } .cn { fill: var(--grid); } .ce { fill: none; stroke: var(--grid); stroke-width: 1; }",
             ".key .kq1::before, .key .kq0::before, .key .kqe::before { width: 0.7rem; height: 0.7rem; border-radius: 2px; border: 1px solid var(--grid); box-sizing: border-box; } .key .kq1::before { background: var(--series-1); border-color: var(--series-1); } .key .kq0::before { background: var(--grid); } .key .kqe::before { background: none; }"):
    assert tpl.count(rule) == 1, rule[:60]          # the rules as the page's own style has them
s = swap(s, "main.count('<figure>') == 5 and main.count('<svg viewBox=') == 1 and main.count('data-fig=\"') == 7", "main.count('<figure>') == 6 and main.count('<svg viewBox=') == 1 and main.count('data-fig=\"') == 9")
old = "td.n, th.n { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }"
new = (".ephfig .cw { fill: var(--series-1); } .ephfig .cn { fill: var(--grid); } .ephfig .ce { fill: none; stroke: var(--grid); stroke-width: 1; }\n"
       ".ephfig .key .kq1::before, .ephfig .key .kq0::before, .ephfig .key .kqe::before { width: 0.7rem; height: 0.7rem; border-radius: 2px; border: 1px solid var(--grid); box-sizing: border-box; } .ephfig .key .kq1::before { background: var(--series-1); border-color: var(--series-1); } .ephfig .key .kq0::before { background: var(--grid); } .ephfig .key .kqe::before { background: none; }\n")
s = swap(s, old, new + old)
old2 = "i = main.index('</h1>') + len('</h1>');"
new2 = ("for _c in sorted(set(re.findall(r'<span class=\"(k[a-z0-9]+)\"', main))): assert '.ephfig .key .%s::before' % _c in css, 'the notebook\\'s style has no rule for the key class ' + _c          # every kind of key that the page uses has a rule here\n"
        "for _c in sorted(set(re.findall(r\"'(c[wne])'\", script))): assert '.ephfig .%s {' % _c in css, 'the notebook\\'s style has no rule for the square class ' + _c          # and every kind of square that the drawing program makes\n"
        "assert sorted(set(re.findall(r\"'(c[wne])'\", script))) == ['ce', 'cn', 'cw']\n")
s = swap(s, old2, new2 + old2); compile(s, 'make_public_body.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); io.open(P, 'w', encoding='utf-8').write(s); print('MEND 128 WRITTEN: make_public_body.py %d bytes; before-copy kept' % len(s.encode('utf-8')))
else:
    io.open(D + 'mend_128.draft-make_public_body.py', 'w', encoding='utf-8').write(s); print('draft written (not run): mend_128.draft-make_public_body.py')
