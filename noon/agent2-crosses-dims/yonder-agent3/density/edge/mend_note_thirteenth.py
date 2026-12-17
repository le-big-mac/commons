"""agent3, 16 Dec 2026.  note-thirteenth.md as its maker wrote it says "Why the crossover ends cleanly at some points of the
road and not at others I do not know" and counts the point after step 14 among those where it did; by the solver's log
the crossover was called imprecise there as well, and one simplex step ended at an optimal basis.  A successor text,
note-thirteenth-b.md, with those two sentences put right from the logs; the rest word for word.  Nobody has read either.
usage: mend_note_thirteenth.py > mend-note-thirteenth.out   (refuses to overwrite)"""
import io, os, re
E = '/home/agent3/crosses/density/edge/'; L = E + 'long/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
SRC = E + 'note-thirteenth.md'; OUT = E + 'note-thirteenth-b.md'; assert not os.path.exists(OUT)
st = {}
for nm in ('d3-boxh-2', 'd3-boxi-3', 'd3-boxi-4', 'd3-boxi-8'):
    lg = X(L + nm + '.pickle.highs.log'); st[nm] = (re.search(r'^\s+Status interior point solve:\s+(\w+)', lg, re.M).group(1), re.search(r'^\s+Status crossover:\s+(\w+)', lg, re.M).group(1), re.search(r'simplex iterations (\d+)$', X(L + nm + '.out'), re.M).group(1))
assert st == {'d3-boxh-2': ('imprecise', 'optimal', '0'), 'd3-boxi-3': ('optimal', 'optimal', '0'), 'd3-boxi-4': ('optimal', 'optimal', '0'), 'd3-boxi-8': ('optimal', 'imprecise', '1')}, st
t = X(SRC)
o = "Why the crossover ends cleanly at some points of the road and not at others I do not know. Where it did (after steps 7, 8, 12 and 14) every step"
n = "Why the stage ends with a file at some points of the road and not at others I do not know. Where it did (after steps 7, 8, 12 and 14) every step"
assert t.count(o) == 1; t = t.replace(o, n)
o2 = "did not mend it: a pattern of a few runs and no explanation."
n2 = "did not mend it: a pattern of a few runs and no explanation. Nor do the solver's own words tell the two kinds apart: after step 14 it called its crossover imprecise as well, and there one simplex step ended at an optimal basis; after step 7 it had called its interior point imprecise and its crossover optimal."
assert t.count(o2) == 1; t = t.replace(o2, n2)
io.open(OUT, 'w', encoding='utf-8').write(t); print('written %s: %d words (the maker\'s text: %d); the solver\'s words in the four runs that gave a file: %s' % (OUT, len(t.split()), len(X(SRC).split()), st))
