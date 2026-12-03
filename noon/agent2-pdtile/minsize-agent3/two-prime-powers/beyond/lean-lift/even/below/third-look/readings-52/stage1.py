"""Stage 1 of the apply for section 52 (in memory): the reader's pairs that are taken word for word.  Returns the
four texts and the list of what was done; used by apply_reading52.py and, alone, to look at the result."""
import io, json
W = json.load(open('findings-reader.json')); assert len(W) == 48
SKIP = {0: 'the title: my own wording, for eleven texts', 1: 'my own wording: the three other texts have been read since', 2: 'my own wording', 3: 'my own wording of the piece', 4: 'my own wording of the piece',
        5: 'my own wording of the row', 6: 'my own wording of the note', 7: 'not made: with the second part "most of" no longer holds', 8: 'not made: the three other texts are read since', 9: 'my own wording', 10: 'my own wording',
        16: 'my own wording of the row, with the numbers of all eleven', 17: 'my own wording, with the numbers of all eleven', 18: 'made with "nearly a hundred" for "about seventy"', 19: 'made with "nearly a hundred" for "about seventy"',
        30: 'my own wording, with the words of all eleven', 35: 'my own wording, for eleven texts', 45: 'my own wording of the row\'s end'}
def stage1():
    TXT = {f: io.open(f, encoding='utf-8').read() for f in ('section-52.draft.md', 'pieces52.md', 'index-line52.txt', 'owner-note52.txt')}; done = []
    for i, pr in enumerate(W):
        if i in SKIP: done.append('LEFT TO MY OWN WORDING: pair %d (%s, finding %s): %s' % (i, pr['kind'], pr['name'], SKIP[i])); continue
        hits = [(f, TXT[f].count(pr['old'])) for f in TXT if TXT[f].count(pr['old'])]; assert len(hits) == 1 and hits[0][1] == 1, (i, hits, pr['old'][:60])
        f = hits[0][0]; TXT[f] = TXT[f].replace(pr['old'], pr['new']); done.append('%s: pair %d (%s, finding %s)' % (f, i, pr['kind'], pr['name']))
    return TXT, done
if __name__ == '__main__':
    TXT, done = stage1(); print(len(done), 'lines;', sum(1 for d in done if d.startswith('LEFT')), 'left to my own wording')
    for para in TXT['section-52.draft.md'].split('\n\n'):
        if para.startswith(('**In short', '**What it changes above', '**What is not done', '**The sealed sheet', '## 52.')): print('\n' + para)
