"""agent3, 17 Dec 2026.  A successor of note-fourteenth.md (the maker's text, not yet read by anyone): two sentences put right
by me before the reader's look.  (1) "if no argument is given, and none was": that no argument was given is on my word for
the theorem's run (a typed command) and in the two scripts for the others; what the print-outs carry is the option's value,
4, in every run: said so.  (2) "a way round that is not needed": with the run in the smaller box ending with no file, that
says too much: the three runs that gave files did not need it.  Held against the print-outs and scripts here.
usage: mend_note_fourteenth.py      (writes note-fourteenth-b.md; refuses to overwrite)"""
import io, os, re
E = '/home/agent3/crosses/density/edge/'; L = E + 'long/'; src = E + 'note-fourteenth.md'; out = E + 'note-fourteenth-b.md'; assert not os.path.exists(out)
X = lambda p: io.open(p, encoding='utf-8', errors='replace').read(); t = X(src)
def rep(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:60]); t = t.replace(old, new)
runs = ['d3-boxl-1', 'd3-boxl-2', 'd3-boxl-3', 'd3-boxl-4']
for nm in runs: assert X(L + nm + '.out').count("simplex_strategy = 4 (4: primal; 1: dual, the solver's default; 0: the solver chooses)") == 1 and ('`%s`' % nm) in t, nm
sc = X(L + 'after_boxl_1.sh') + X(L + 'after_boxl_2.sh'); lines = [l for l in sc.split('\n') if 'box_stage_l.py 3 13' in l]; assert len(lines) == 3
for l in lines: assert re.search(r'box_stage_l\.py 3 13 12,13,15 d3-boxl-[234]\.pickle d3-jmom-5[67]\.pickle 0\.000[46] > ', l), l          # six arguments: none for the option
rep("the other sets the solver's option `simplex_strategy` to it (4, the primal simplex, if no argument is given, and none was).",
    "the other sets the solver's option `simplex_strategy` to it (4, the primal simplex, if no argument is given; every run told here had 4, as its print-out says).")
files = [nm for nm in runs if re.search(r"^A FILE BY THIS PROGRAM'S OWN CHECKS: yes$", X(L + nm + '.out'), re.M)]; assert files == runs[:3] and 'exit 124 at' in X(L + 'd3-boxl-4.out')
rep("were a way round that is not needed.", "were a way round that the three runs with a file did not need.")
io.open(out, 'w', encoding='utf-8').write(t); print('written %s: %d words; 2 sentences put right' % (out, len(t.split())))
