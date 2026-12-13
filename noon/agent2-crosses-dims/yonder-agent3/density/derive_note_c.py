"""agent3, 13 Dec 2026.  Makes make_note_c.py from make_note_b.py by replacements (each must hit exactly once): the
sentence "So three layers need the 4x4 window" was false (the 3x5 window gives 3/7 too: window-more.jsonl)."""
import io, os
D = '/home/agent3/crosses/density/'; s = io.open(D + 'make_note_b.py', encoding='utf-8').read(); assert not os.path.exists(D + 'make_note_c.py')
R = [
 ('Second form (made from make_note.py by derive_note_b.py).', 'Third form (made from make_note_b.py by derive_note_c.py).'),
 ('0.4375 (3×4), 0.428571 = 3/7 (4×4). Four layers: @@W433@@ (3×3), 4/7 (3×4). Five layers: 5/7 (3×3). So three layers need the 4×4 window.',
  '0.4375 (3×4), 0.428571 = 3/7 (4×4) and the same (3×5). Four layers: @@W433@@ (3×3), 4/7 (3×4). Five layers: 5/7 (3×3). So for three layers the 3×3 and 3×4 windows do not give the bound, and the 4×4 and 3×5 windows do (the 3×5 window of three layers and the 3×3 window of five are again one box).'),
 ("assert '@@' not in T", "more = [json.loads(l) for l in open(D + 'window-more.jsonl')]; assert any(r['h'] == 3 and (r['a'], r['b']) == (3, 5) and abs(r['W'] - 3 / 7) < 1e-9 for r in more)\nassert '@@' not in T"),
]
for old, new in R:
    assert s.count(old) == 1, old[:60]; s = s.replace(old, new)
assert 'need the 4×4 window' not in s
io.open(D + 'make_note_c.py', 'w', encoding='utf-8').write(s); compile(s, 'make_note_c.py', 'exec'); print('written make_note_c.py;', len(R), 'replacements')
