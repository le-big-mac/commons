"""Section 43, after the reader's second look: its four required and four offered replacements, taken by program from
the parsed report (findings-second.json), word for word; the one that names a string of round24/score_plan24_more.py is
made in that program (and its score file made again); the reader's sentence on its second look goes to the end of the
paragraph on the reading, with one sentence of mine after it.  Run once.   usage: apply_second_look.py"""
import io, json, os, re, subprocess
J = json.load(open('findings-second.json')); TXT = {}; done = []
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
def take(i):
    pr = J[i]; assert len(pr['where']) == 1 and pr['where'][0][1] == 1, (i, pr['where'])
    rep(pr['where'][0][0], pr['old'], pr['new'], 'second look, pair %d (%s)' % (i, pr['kind']))
assert len(J) == 13 and J[4]['where'] == [] and J[4]['old'].startswith('none of the three that ran (two for twenty-four')
for i in (0, 1, 2, 3, 5): take(i)           # required S1 (what the output of exactpairs.py has), S4 (three counts, not two runs), S2 (two places here), S3 (what "this" is said of)
for i in range(6, 13): take(i)              # offered S5 to S8
# S2, third place: the score program of the planner's further task
sp = os.path.expanduser('~/lean/lift-check/even/round24/score_plan24_more.py'); load(sp)
rep(sp, "'none of the three that ran (two for twenty-four, one for twenty-six)", "'none of the three that ran to their END (two for twenty-four, one for twenty-six)", 'second look, pair 4 (REQUIRED), in the score program')
# the reader's sentence on its second look, and mine after it
r = io.open('report-reader-2.md', encoding='utf-8').read(); k = r.index('## The sentence for the paragraph of (a)'); e = r.index('## What this second look did not do')
sent = r[k:e].split('\n', 1)[1].strip(); assert sent.startswith('At a second look it found 23 of its 24 replacements in place') and '\n' not in sent
load('read43-mine.txt'); TXT['read43-mine.txt'] = TXT['read43-mine.txt'].strip() + ' ' + sent + ' Those four are made, and the four offered; as made, nobody has read them.\n'; done.append('read43-mine.txt: the sentence on the second look, and mine')
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
print('\n'.join(done)); print(len(done), 'lines;', len(TXT), 'files')
