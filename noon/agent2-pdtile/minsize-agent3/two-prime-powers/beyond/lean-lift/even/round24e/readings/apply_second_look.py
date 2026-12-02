"""Section 47, after the two readers' second looks: their replacements, each Old/New pair taken word for word by
program from the second reports (findings-words2.json, findings-numbers2.json).  Where both named one stretch, the
words reader's wording is taken (the sentences on (8,8,8); the picture's sentence).  Pairs for read47-candidate.txt and
for the picture's programs are made in those files.  One offered finding of the words reader has no pair and is not
made (other words for evenclock47.txt): the numbers reader's required change of the sentence around that mark is made
instead.  In even47.txt the numbers reader's own sentence is changed as it asks in words.  Run once.
usage: apply_second_look.py"""
import io, json, os, re
W = json.load(open('findings-words2.json')); N = json.load(open('findings-numbers2.json')); TXT = {}; done = []
V = os.path.expanduser('~/signspicture/v14/'); E = os.path.expanduser('~/lean/lift-check/even/round24e/')
def flat(p): return re.sub(r'\s+', ' ', io.open(p, encoding='utf-8').read()).replace('**', '').replace('*', '')
for p, q in (('r888/result.final.md', 'read at the second looks as new by both referees'), ('r888/result.final.md', 'the theorem keeps 498162'), ('r10104/result.final.md', 'Theorem R10104 can read 499098 in the form (a)'), ('t24/result.final.md', 'has one of the eleven open first splits'), ('j24/result.final.md', 'is one full group (6,6,4,4,4) at a level of 5')):
    assert q in flat(E + p), (p, q)
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (os.path.basename(f), tag))
assert len(W) == 16 and len(N) == 9
WFILE = {2: 'read47-candidate.txt', 8: V + 'make_page.py', 10: V + 'make_page.py', 11: V + 'data.py', 13: 'read47-candidate.txt', 15: 'read47-candidate.txt'}
WKIND = {i: ('REQUIRED' if i <= 8 else 'OFFERED') for i in range(16)}
second_w = W[15]['new']
for i, pr in enumerate(W):
    if i == 15: continue   # the paragraph for @@SECOND47@@ is put in below, with the other reader's part and mine
    f = WFILE.get(i) or pr['where'][0][0]; rep(f, pr['old'], pr['new'], 'words pair %d (%s, finding %s)' % (i, WKIND[i], pr['name']))
NFILE = {4: 'read47-candidate.txt', 5: 'read47-candidate.txt'}; LEFT = {0: 'words pair 3', 1: 'words pairs 4 and 5', 2: 'words pair 8 (the picture)'}
for i, pr in enumerate(N):
    if i in LEFT: done.append('LEFT OUT: numbers pair %d: the same stretch is replaced by %s' % (i, LEFT[i])); continue
    f = NFILE.get(i) or pr['where'][0][0]; rep(f, pr['old'], pr['new'], 'numbers pair %d (%s)' % (i, pr['kind']))
rep('even47.txt', 'written from the definition and sharing no routine with mine', 'written from the definition without opening the counter that I had used', 'the numbers reader, finding 4, in words')
second = second_w.rstrip('*').rstrip() + ' The reader of the numbers read the four changed texts, the three texts for the marks in the built pages, this paragraph, and the picture\'s patch, data and built page; it counted the nine cases again from the eighteen second reports, and looked up at its source each number and quotation that stands where the other reader\'s wording had replaced its own. It required three changes, one of them of a clause that its own first report had offered, and offered four; it recounted nothing on the two moduli. *What I did then.* The replacements of both second looks are made by program; where both named one stretch (the sentences on the row (8,8,8); one sentence of the picture page) the words of the reader of the words stand; of the offered ones one is not made, other words for the text of a mark on the clock page, where the change that the reader of the numbers required of the sentence around the mark is made instead. The picture page was built again after its three changed sentences. Nobody has read the texts as they stand after these last replacements.'
assert second.startswith('*The second looks.* The reader of the words read its replacements in place')
rep('read47-candidate.txt', '@@SECOND47@@', second, 'the paragraph on the second looks')
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
print('\n'.join(done)); print(len(done), 'lines;', len(TXT), 'files')
