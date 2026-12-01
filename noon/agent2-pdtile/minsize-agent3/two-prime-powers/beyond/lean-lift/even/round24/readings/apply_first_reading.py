"""Section 43, after the reader's first look: the replacements in section-43.draft.md, pieces43.md, index-line43.txt and
owner-note43.txt, taken by program from the parsed report (an index of findings-reader.json).  Every required and every
offered replacement is taken word for word but one: the pair for its finding 7 (only one of my recounts had its output
on file) is made otherwise in apply_recounts.py, after I had made the two other recounts again with their outputs kept.
Files are written only at the end.  Run once.   usage: apply_first_reading.py"""
import io, json
J = json.load(open('findings-reader.json')); TXT = {}; done = []
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
def take(i):
    pr = J[i]; assert len(pr['where']) == 1 and pr['where'][0][1] == 1, (i, pr['where'])
    rep(pr['where'][0][0], pr['old'], pr['new'], 'finding %s, pair %d (%s)' % (pr['name'], i, pr['kind']))
assert len(J) == 24 and J[11]['old'].startswith('`lean-lift/even/twenty-four/final43.json` has both')
for i in range(0, 11): take(i)        # required 1 to 6: the blind runs; statements, not proofs (two places); the referee's own steps unread (five places); the owner's note on twenty-eight and more; 12325542; the planner's list
# pair 11 (required 7): made otherwise, in apply_recounts.py
take(12)                              # required 8: four sentences of section 42 without a bracket
for i in range(13, 24): take(i)       # offered 9 to 17
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
print('\n'.join(done)); print(len(done), 'lines;', len(TXT), 'files')
