"""Section 42, after the reader's second look: its ten replacements (five required, five offered), taken by program from
the parsed report; the one on the picture's sentence (B) is made in the picture's patch and shows here in
picture-changes.txt when that is made anew.  The mark for the second look in read42.txt is filled with the reader's
sentence and one of mine.  Files are written only at the end.  Run once.   usage: apply_second_look.py"""
import io, json
J = json.load(open('findings-reader-2.json')); TXT = {}; done = []
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
def take(i):
    pr = J[i]; assert len(pr['where']) == 1 and pr['where'][0][1] == 1, (i, pr['where']); rep(pr['where'][0][0], pr['old'], pr['new'], 'pair %d (%s)' % (i, pr['kind']))
for i in (0, 2, 3, 4, 5, 6, 7, 8, 9): take(i)            # A, C, D, E (required); F, G, H, I, J (offered); B (pair 1) is the picture's
r = io.open('report-reader-2.md', encoding='utf-8').read()
sent = " At a second look it found every number of the table (*) and of the sentences around it as the record has them, with its own counts for all eleven sizes and for fifty-six and its own counts of the picture's family for twenty-six to fifty-six; it recounted the multisets behind the twelve first splits and the two other multisets with 3205812 (the same numbers), found its replacements made as meant, and required five more changes of words, the gravest that the family being ahead \"from fifty-six on\" was compared at five sizes up to seventy-two."
assert sent.strip() in r
rep('read42.txt', '@@SECOND42@@', sent + " They are made, with its five offered ones; as made nobody has read them.", 'the mark for the second look: the reader\'s sentence and one of mine')
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
print('\n'.join(done)); print(len(done), 'lines;', len(TXT), 'files')
