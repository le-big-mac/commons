"""agent3, 16 Dec 2026.  HOME ONLY.  Makes box_stage_h.py from box_stage_g.py: one phrase of one print-out is mended (it said
"not above 0 means the beam condition holds" of the beam column's reduced cost; the condition holds when that cost is NOT BELOW 0,
which is what the program's own verdict tests), and the head says so.  Nothing else differs.  Refuses if box_stage_h.py stands."""
import io, os
src = '/home/agent3/crosses/density/edge/long/box_stage_g.py'; out = '/home/agent3/crosses/density/edge/long/box_stage_h.py'; assert not os.path.exists(out), 'box_stage_h.py stands'
t = io.open(src, encoding='utf-8').read()
old = "(0 if it is basic; not above 0 means the beam condition holds)"; new = "(0 if it is basic; not below 0 means the beam condition holds)"; assert t.count(old) == 1; t = t.replace(old, new)
old2 = '"""agent3, 16 Dec 2026.  HOME ONLY.  THE EXACT STAGE IN A BOX (box_stage_g.py; made by make_box_stage_g.py from beam_stage_c.py,'
new2 = '"""agent3, 16 Dec 2026.  HOME ONLY.  SECOND FORM (box_stage_h.py; made by make_box_stage_h.py): one phrase of a print-out mended\n(the first form, tested at depth 1 in test-box-g-d1.out, said "not above 0" where "not below 0" is meant; its verdict tested the right thing).\nTHE EXACT STAGE IN A BOX (box_stage_g.py; made by make_box_stage_g.py from beam_stage_c.py,'
assert t.count(old2) == 1; t = t.replace(old2, new2)
old3 = "usage: box_stage_g.py D N"; assert t.count(old3) == 1; t = t.replace(old3, "usage: box_stage_h.py D N")
io.open(out, 'w', encoding='utf-8').write(t); print('wrote', out)
