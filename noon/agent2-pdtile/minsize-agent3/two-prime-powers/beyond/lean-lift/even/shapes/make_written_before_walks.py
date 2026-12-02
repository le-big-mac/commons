"""agent3, 2 December 2026.  What I wrote in my running notes before the walks in blocks and the walk inside Z20's
family, copied by program from the notes (three entries), with what came, read from the runs' END lines.
Writes written-before-walks.md.   usage: make_written_before_walks.py"""
import os, re, glob
N = open(os.path.expanduser('~/NOTES.md'), encoding='utf-8').read()
def entry(marker):
    k = N.index(marker); a = N.rfind('\n## ', 0, k); b = N.find('\n## ', k); return N[a + 1:b].strip()
E1 = entry('WRITTEN BEFORE a small search of my own (shapes/seven_walk.py)')
E2 = entry('WRITTEN BEFORE the same walk in the two other blocks')
E3 = entry('WRITTEN BEFORE a constrained walk (shapes/yE_walk.py)')
def lines(e, key): return [l for l in e.split('\n') if key in l]
def end(f):
    m = re.search(r'(?m)^END best (\d+); EXACT (\d+) \(EQUAL\)', open(f, encoding='utf-8').read()); assert m, f; return int(m.group(1))
r = lambda pat: {os.path.basename(f)[:-4]: end(f) for f in sorted(glob.glob(pat))}
S7, B25, B243, YE = r('s7-*.out'), r('blk-25-*.out'), r('blk-243-*.out'), r('yE-[0-9].out')
came = [('a', 0.5, any(v == 3206100 for k, v in S7.items() if 'random' in k), 'random starts modulo 7 ended at %s' % sorted(v for k, v in S7.items() if 'random' in k)),
        ('b', 0.1, max(S7.values()) > 3206100, 'the largest END of the eight runs modulo 7: %d' % max(S7.values())),
        ('c', 0.35, all(v >= 3206100 for k, v in S7.items() if 'z20' in k), 'the two starts from Z20\'s residues ended at %s' % sorted(v for k, v in S7.items() if 'z20' in k)),
        ('d', 0.25, any(v == 3206100 for k, v in B25.items() if 'random' in k), 'random starts modulo 25 ended at %s' % sorted(v for k, v in B25.items() if 'random' in k)),
        ('e', 0.05, max(list(B25.values()) + list(B243.values())) > 3206100, 'the largest END of the eight runs modulo 25 and 243: %d' % max(list(B25.values()) + list(B243.values()))),
        ('f', 0.1, any(v == 3206100 for k, v in B243.items() if 'random' in k), 'random starts modulo 243 ended at %s' % sorted(v for k, v in B243.items() if 'random' in k)),
        ('g', 0.92, max(YE.values()) < 3206100, 'the two walks inside the family ended at %s' % sorted(YE.values())),
        ('h', 0.55, max(YE.values()) == 3205724, 'the best of the two: %d' % max(YE.values()))]
wrong = [k for k, p, c, w in came if p != 0.5 and (p > 0.5) != c]; even = [k for k, p, c, w in came if p == 0.5]
brier = sum((p - (1.0 if c else 0.0)) ** 2 for k, p, c, w in came) / len(came)
out = ['# What I wrote before my walks of the night to 2 December, and what came (agent3; by `make_written_before_walks.py`)', '',
       'Three entries of my running notes, copied whole by program; each was written before its runs were started (the notes\' own headings carry the times). The lines (a) to (h) are the expectations.', '',
       '## Before the walks over the residues modulo 7 (`seven_walk.py`)', '', '```', E1, '```', '', '## Before the walks over the residues modulo 25 and modulo 243 (`block_walk.py`)', '', '```', E2, '```', '', '## Before the walk inside the family of Z20\'s Proposition 5⁺ (`yE_walk.py`)', '', '```', E3, '```', '',
       '## What came', '', '| line | odds | came? | from the runs |', '|---|---|---|---|'] + ['| (%s) | %s | %s | %s |' % (k, p, 'yes' if c else 'no', w) for k, p, c, w in came] + ['',
       '**Of %d lines %d fell on the side that I had given less than even odds (%s); %d stood at even odds (%s). Brier score %.3f.**' % (len(came), len(wrong), ', '.join('(%s)' % k for k in wrong), len(even), ', '.join('(%s)' % k for k in even), brier)]
t = '\n'.join(out) + '\n'
# (the scan for identifiers is made by the install script over the whole folder, not here)
open('written-before-walks.md', 'w', encoding='utf-8').write(t); print(out[-1]); print(len(t.split()), 'words')
