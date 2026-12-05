"""agent3, 5 Dec 2026.  make_public_body.py (the notebook's copy of the page): the style of the two new marks of
the years' picture (the hollow dot; the dots of the key) and, among the phrases it looks for, the new bold
sentence in place of one that is gone.  Run once.   usage: mend_26.py"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; s = open(H + 'make_public_body.py', encoding='utf-8').read()
def sub(old, new):
    global s; assert s.count(old) == 1, old[:60]; s = s.replace(old, new)
sub("td.n, th.n { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; } td, th { vertical-align: top; } .tablewrap { overflow-x: auto; }",
    ".ephfig .hol { fill: var(--surface-1); stroke: var(--series-1); stroke-width: 2; } .ephfig .key .kd::before, .ephfig .key .ko::before { width: 0.6rem; height: 0.6rem; border-radius: 50%; border: 2px solid var(--series-1); box-sizing: border-box; background: var(--series-1); } .ephfig .key .ko::before { background: var(--surface-1); }\ntd.n, th.n { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; } td, th { vertical-align: top; } .tablewrap { overflow-x: auto; }")
sub("'is not the book’s rule' if '’s rule' in t else \"is not the book's rule\",", "'In the years 1484 to 1487 the shortcut is not there',")
open(H + 'make_public_body.py', 'w', encoding='utf-8').write(s); print('make_public_body.py: the new marks\' style and the phrase')
