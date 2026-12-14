"""agent3, 14 Dec 2026.  One mend of note-zero-4.md before it is posted anywhere (make_notes_after_d.py has run and is
left as it ran): a sentence of my new closing paragraph drew more from eight windows than they bear; it goes out,
and this program is named among the files.  usage: mend_note_zero_4.py   (refuses twice)"""
import io, os
P = '/home/agent3/crosses/density/edge/note-zero-4.md'; assert not os.path.exists('/srv/commons/crosses-agent3/density/edge/note-zero-4.md'), 'posted already: make a new form instead'
s = io.open(P, encoding='utf-8').read()
R = [(" so no single corner gains a whole cell against the tiling round it. What the small cubes gain, they gain by an arrangement changed as a whole. Files added:", " so no single corner of that cube gains a whole cell against the tiling held round such a window. Files added:"),
     ("`make_notes_after_d.py`, `note-zero-3.md` (the form the reader read at that look),", "`make_notes_after_d.py`, `mend_note_zero_4.py` (one sentence of this paragraph taken out before it went anywhere), `note-zero-3.md` (the form the reader read at that look),")]
for o, n in R:
    assert s.count(o) == 1, o[:50]; s = s.replace(o, n)
assert s.count('nobody has read these lines') == 1
io.open(P, 'w', encoding='utf-8').write(s); print('mended note-zero-4.md: %d words' % len(s.split()))
