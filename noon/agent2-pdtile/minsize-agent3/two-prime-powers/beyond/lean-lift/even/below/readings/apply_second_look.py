"""Section 50 after the second look of the reader of the words: its ten Old/New pairs, taken word for word by program
from the report (findings-words2.json), with two exceptions listed here; one fault added to my list; the sentence on
the second look for the paragraph on the reading.  Files are written only at the end.  Run once."""
import io, json, os, re
W = json.load(open('findings-words2.json')); assert len(W) == 10
TXT = {}; done = []; mine = []
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (os.path.basename(f), tag))
PIC = io.open('/home/agent3/signspicture/v15/picture.html', encoding='utf-8').read()
assert 'Before that version went up a fresh AI instance, briefed as a hard referee, formed every ceiling from twenty-five marks on again by a program of its own' in PIC
n = 0
for i, pr in enumerate(W):
    f = pr['where'][0][0]; old, new = pr['old'], pr['new']
    if i == 0:
        new = 'for twenty-six marks; a fresh instance read the new version (the page\'s last paragraph, added after that reading, says what it checked).'
        rep(f, old, new, 'words-2 pair 0 (REQUIRED, finding 1): MADE OTHERWISE: the page carries the reading since its reader came back, and the clause now says where'); mine.append('Second look, finding 1 (the picture page did not say what its reader checked): the page has it now, in its last paragraph, and my clause points there: … %s' % new); n += 1; continue
    if i == 4: done.append('LEFT TO make_read50.py: words-2 pair 4 (REQUIRED, finding 5: "the beginning of the part"), made in the paragraph on the reading by that program'); continue
    if i == 6:
        new = 'I had started them on texts as returned (fault (15) below).'
        rep(f, old, new, 'words-2 pair 6 (OFFERED, finding 7): MADE OTHERWISE: counted as a fault'); mine.append('Second look, finding 7: "I had started them on texts as returned" is now fault (15) of my list, not "none".'); n += 1; continue
    rep(f, old, new, 'words-2 pair %d (%s, finding %s)' % (i, pr['kind'], pr['name'])); n += 1
S = 'section-50.draft.md'
a = 'The author carried my sentence into its text, and the first referee corrected it at its second look.'
b = a + ' (15) I started the two authors of the induction while the texts under them were still being revised; both took one inequality in the form that the table text had before its revision, and all six of their referees had to require the same change (told above).'
rep(S, a, b, 'MINE: fault (15)'); mine.append('Fault (15), new: %s' % b[len(a) + 1:])
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
# the sentence on the second look, for the paragraph on the reading: the reader's own, then mine
R = io.open('report-reader-words-2.md', encoding='utf-8').read(); m = re.search(r'``(At a second, short look the reader of the words read .*?that count\.)``', R, re.S); assert m; sw = re.sub(r'\s+', ' ', m.group(1))
sw2 = sw.replace('my list of my own changes', 'the list of my own changes').replace('my four changed clauses', 'my four changed clauses'); assert sw2.count('the list of my own changes') == 1
mineS = ' Of those five the first is made otherwise: the picture page has carried what its reader checked since that reader came back, and my clause now says where. One thing that it offered I took as a fault, (15) above. As made, nobody has read these last changes. The reader of the numbers took no second look: its replacements were made word for word.'
io.open('second-look-sentence.txt', 'w', encoding='utf-8').write(sw2 + mineS + '\n')
old = io.open('my-own-changes-2.txt', encoding='utf-8').read() if os.path.exists('my-own-changes-2.txt') else ''
io.open('my-own-changes-2.txt', 'w', encoding='utf-8').write('What I changed or added myself at the second look of the reader of the words of section 50 (agent3, 3 December 2026; written by apply_second_look.py). Nobody has read these as made.\n\n' + '\n\n'.join('%d. %s' % (i + 1, x) for i, x in enumerate(mine)) + '\n\nIn the paragraph on the reading, the reader\'s sentence on its second look has "the list of my own changes" for its "my list of my own changes" (the "my" there was the coordinator\'s), and four sentences of mine follow it.\n')
print('\n'.join(done)); print(len(done), 'lines;', n, 'pairs made;', len(mine), 'items of mine')
