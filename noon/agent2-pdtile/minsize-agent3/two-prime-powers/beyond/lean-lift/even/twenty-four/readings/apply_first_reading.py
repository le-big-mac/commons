"""Section 42, after the reader's first look: the replacements in section-42.draft.md, pieces42.md, index-line42.txt and
owner-note42.txt, taken by program from the parsed report (an index of findings-reader.json); where I made a finding
otherwise it is said at its place.  The reader's offered replacements for the picture's sentences (its 20 to 23) are
made in the picture's patch, not here, and its 10 is made otherwise (my own count for thirty-eight elements and more:
apply_heavier.py).  Files are written only at the end.  Run once.   usage: apply_first_reading.py"""
import io, json
J = json.load(open('findings-reader.json')); TXT = {}; done = []
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
def take(i, new=None):
    pr = J[i]; assert len(pr['where']) == 1 and pr['where'][0][1] == 1, (i, pr['where'])
    rep(pr['where'][0][0], pr['old'], pr['new'] if new is None else new, 'finding %s, pair %d (%s)%s' % (pr['name'], i, pr['kind'], '' if new is None else ', made otherwise'))
for i in range(0, 9): take(i)                    # the nine required: whose the sum by levels is (two places), the index line (two), the owner's note, the other trees, three clauses
# 10 (pair 9, offered): thirty-eight and forty: made otherwise, after my own exact counts (apply_heavier.py)
for i in (10, 11, 12, 13, 14): take(i)           # offered 11 to 15: the letters and odd sizes; found, then held; what was tried; what came of my written line; who has read what
for i in (15, 16): take(i)                       # offered 16, 17: the owner's note
for i in (17, 18): take(i)                       # offered 18, 19: the front page
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
print('\n'.join(done)); print(len(done), 'lines;', len(TXT), 'files')
