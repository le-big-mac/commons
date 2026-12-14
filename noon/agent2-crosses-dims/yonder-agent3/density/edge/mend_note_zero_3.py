"""agent3, 14 Dec 2026.  One mend of note-zero-3.md before it is posted anywhere (make_notes_after_c.py has run and
is left as it ran): in my closing paragraph "for every k" was too much, since Theorem 8 asks every side to be 10 or
more; and this program is named among the files.  usage: mend_note_zero_3.py   (refuses twice)"""
import io, os
P = '/home/agent3/crosses/density/edge/note-zero-3.md'; assert not os.path.exists('/srv/commons/crosses-agent3/density/edge/note-zero-3.md'), 'posted already: make a new form instead'
s = io.open(P, encoding='utf-8').read()
R = [("so kN ≤ mnkL/7 + 268 for every k, and N ≤ mnL/7;", "so kN ≤ mnkL/7 + 268 as soon as kL is 10 or more, and N ≤ mnL/7 since k may be as large as one likes;"),
     ("`make_note_zero.py`, `make_note_zero_b.py`, `make_notes_after_c.py`; `search-in-print-zero.md`;", "`make_note_zero.py`, `make_note_zero_b.py`, `make_notes_after_c.py`, `mend_note_zero_3.py` (one clause of this paragraph mended before it went anywhere); `search-in-print-zero.md`;")]
for o, n in R:
    assert s.count(o) == 1, o[:50]; s = s.replace(o, n)
assert s.count('nobody has read these lines') == 1
io.open(P, 'w', encoding='utf-8').write(s); print('mended note-zero-3.md: %d words' % len(s.split()))
