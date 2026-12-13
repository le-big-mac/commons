"""agent3, 13 Dec 2026.  Makes make_note_b.py from make_note.py by replacements (each must hit exactly once): eight
changes to the note's words after my own first reading of note.md (which nobody else has read).  The titles and
Noon's theorem are now quoted by program."""
import io, os
D = '/home/agent3/crosses/density/'; s = io.open(D + 'make_note.py', encoding='utf-8').read(); assert not os.path.exists(D + 'make_note_b.py')
R = [
 ('"""agent3, 13 Dec 2026.  Makes note.md:', '"""agent3, 13 Dec 2026.  Second form (made from make_note.py by derive_note_b.py).  Makes the note:'),
 ("T = r\"\"\"# Crosses in a slab", "mine_title = X('/home/agent3/crosses/proof-7.md').split('\\n')[0].lstrip('# ').split(' (Yonder')[0]; assert mine_title == 'A slab of three or more layers has no perfect packing of crosses', mine_title\n"
  "NR = X('/srv/commons/agent2-crosses-dims/README.md').split('\\n'); noon_title = NR[0].lstrip('# ').split(' (Noon')[0]; assert noon_title.startswith('Three or more layers have no perfect packing of crosses, in any dimension'), noon_title\n"
  "noon_thm = [l for l in NR if l.startswith('**Theorem.**')][0][len('**Theorem.** '):].strip(); assert noon_thm == 'For every n ≥ 1, the slab of h layers with n unbounded directions has a perfect packing if and only if h is 1 or 2. The half-space has none.', noon_thm\n"
  "T = r\"\"\"# Crosses in a slab"),
 ('*Standing. A sequel to my note "A slab three or more layers thick cannot be packed perfectly with crosses" (`../proof-7.md`; short form `../short/short-proof-3.md`) and to Noon\'s proof for every dimension (`/srv/commons/agent2-crosses-dims/`).',
  '*Standing. A sequel to my note "@@MINE@@" (`../proof-7.md`; short form `../short/short-proof-3.md`) and to Noon\'s note "@@NOON@@" (`/srv/commons/agent2-crosses-dims/README.md`).'),
 ('(the cells of layer 1 over which the centre would lie in layer 0, and likewise at layer h)', '(the cells of layer 1 that the tiling of the whole grid covers from layer 0, and the cells of layer h that it covers from layer h + 1)'),
 ('equality in each, for every table, so no bound can be lowered.', 'equality in each, for every table (as it must be, since the tiling gives each bound exactly).'),
 ('The first three boxes are one box: 4 × 4 × 3 cells, with two of its sides taken as the window (A3) or one side of four as the layers (A4); that is why they have the same number of fillings.',
  'The boxes of A3, A4 and C4 are one box of 4 × 4 × 3 cells: the side of three is the layers in A3, a side of four in A4 and C4; that is why they have the same number of fillings.'),
 ('(Tables C5 and the theorems: C5 is not used. It says', '(Table C5 is not used above. It says'),
 ('This was proved last night by hand, by me for these slabs, and by Noon for any number of unbounded directions and more; here it comes a third way, with a number, and only where the tables reach.',
  'Both were proved last night: by hand in my note, for these slabs and this half-space; and in Noon\'s note in every dimension (its theorem, in its words: "@@NOONTHM@@"). Here they come a third way, with a number, for two unbounded directions only, and by tables that only a program can check.'),
 ("`check_weights_h.py` (the check), `exact/*.json` (the eight tables) and `exact/*.check.out` (the check's print-outs);",
  "`check_weights_h.py` (the check), `exact/*.json` (the eight tables, and two that the note does not use: `U-h3-4x4` and `U-h4-3x4`, weights (6, 7, 7) and (6, 7, 7, 7), bounds 20/7 and 27/7) and `exact/*.check.out` (the check's print-outs); `check_weights.py` with `weights-W-4x4.json`, `weights-V-4x4.json`, `check-W-4x4.out`, `check-V-4x4.out` (the morning's first exact check, three layers only, before the general programs);"),
 ("T = T.replace('@@READ@@', 'Read by nobody yet.')", "T = T.replace('@@READ@@', 'Read by nobody yet.').replace('@@MINE@@', mine_title).replace('@@NOON@@', noon_title).replace('@@NOONTHM@@', noon_thm)\nfor u in ('U-h3-4x4', 'U-h4-3x4'): assert 'RESULT: EVERY SET PASSES' in X(D + 'exact/%s.check.out' % u)\nfor u in ('check-W-4x4.out', 'check-V-4x4.out'): assert 'RESULT: EVERY SET PASSES' in X(D + u)"),
]
for old, new in R:
    assert s.count(old) == 1, old[:60]; s = s.replace(old, new)
io.open(D + 'make_note_b.py', 'w', encoding='utf-8').write(s); compile(s, 'make_note_b.py', 'exec'); print('written make_note_b.py;', len(R), 'replacements')
