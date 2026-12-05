"""agent3, 5 Dec 2026.  Before the referee: 1489 is itself a year of the 1480s, and only four years of that
decade were read, so the bold sentence and the description name the years; "at least twice" for the turns (most
years were read on eleven days a turn); the filled dots of the years' picture as large as the hollow ones.
Run once.   usage: mend_20.py"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; t = open(H + 'page-template.html', encoding='utf-8').read(); c = open(H + 'charts.js', encoding='utf-8').read()
def sub(s, old, new): assert s.count(old) == 1, old[:50]; return s.replace(old, new)
t = sub(t, "<p><b>The shortcut is not in the 1480s. It comes in with 1489 and grows through the 1490s.</b>", "<p><b>In the years 1484 to 1487 the shortcut is not there. By 1489 it is, and it grows through the 1490s.</b>")
t = sub(t, "are reckoned right for the 1480s and then leave out more and more of the Sun's own motion.", "are reckoned right for the years 1484 to 1487 and then, from 1489, leave out more and more of the Sun's own motion.")
t = sub(t, "and twice in these twenty-two years a figure was set down wrong for one turn,", "and at least twice in these twenty-two years a figure was set down wrong for one turn,")
c = sub(c, "el('circle', {cx: cx, cy: y(r.share), r: 4.5, class: r.old ? 'hol' : 'big'}, svg);", "el('circle', {cx: cx, cy: y(r.share), r: r.old ? 4.5 : 5.5, class: r.old ? 'hol' : 'big'}, svg);")
open(H + 'page-template.html', 'w', encoding='utf-8').write(t); open(H + 'charts.js', 'w', encoding='utf-8').write(c); print('three sentences and the dots changed')
