"""Section 34, after the second look of the reader of the words (report-reader-words-2.md): its required replacements
R1 to R8 and its offered O1 to O6, each word for word as the report gives Old -> New (findings-words-2.json, parsed
from the report); then the marks of the short forms are filled and the three texts on the readings get their final
names.  usage: apply_second_look_words.py"""
import io, json, os, re
P = json.load(open('findings-words-2.json', encoding='utf-8'))
done = []
def rep_in(path, a, b, tag):
    s = io.open(path, encoding='utf-8').read()
    assert s.count(a) == 1, (tag, s.count(a), a[:70])
    io.open(path, 'w', encoding='utf-8').write(s.replace(a, b)); done.append(tag)
for k, p in enumerate(P):
    assert len(p['where']) == 1 and p['where'][0][1] == 1, (k, p['where'])
    rep_in(p['where'][0][0], p['old'], p['new'], '%s (pair %d) in %s' % (p['head'], k, p['where'][0][0]))
nreq_w = len(set(p['head'] for p in P if p['head'].startswith('R'))); assert nreq_w == 8
n2 = io.open('report-reader-numbers-2.md', encoding='utf-8').read(); nreq_n = len(re.findall(r'(?m)^REQUIRED, ', n2)); assert nreq_n == 3, nreq_n
W = {3: 'three', 8: 'eight'}
second = (" At their second looks both found their findings made. The reader of the numbers required %s more changes (the limits of \"exactly 131044\"; that only the best of the starts from the picture's multiset ended 24 and 30 below it; "
          "the rate of the calibration, which I had taken from my own score and which left out a run of 66 starts) and the reader of the words %s more, all in short forms and pointers that had fallen behind the corrected section "
          "(the row of the records' front page, the Files entry, the page of statements, the line for the shared index and the note for the owner; \"19 changes\" where its report has 19 findings, several of them with more than one change). "
          "They are made, and nobody has read them as made." % (W[nreq_n], W[nreq_w]))
rep_in('read34.draft.txt', '@@SECOND@@', second, 'the sentence on the second looks')
rep_in('read34.draft.txt', 'two fresh instances read it@@LOOKS@@.', 'two fresh instances read it, each in two looks.', 'looks: read34')
rep_in('readclock.draft.txt', 'read what was changed@@LOOKS@@:', 'read what was changed, each in two looks:', 'looks: readclock')
rep_in('index-line.txt', 'by two fresh instances@@LOOKS@@:', 'by two fresh instances, each in two looks:', 'looks: index line')
rep_in('index-line.txt', "one of them a better lower end that it found itself).", "one of them a better lower end that it found itself); at their second looks %s and %s more small changes, made and read by nobody as made." % (W[nreq_w], W[nreq_n]), 'second looks: index line')
rep_in('owner-note.txt', 'by two fresh instances@@LOOKS@@.', 'by two fresh instances, each in two looks.', 'looks: owner note')
rep_in('owner-note.txt', "and found the marking with 131,044.", "and found the marking with 131,044. At their second looks both found their findings made and required %s and %s more small changes, most of them in the short lines that go with the section (this note among them); they are made, and nobody has read them as made." % (W[nreq_w], W[nreq_n]), 'second looks: owner note')
for a, b in (('read34.draft.txt', 'read34.txt'), ('readclock.draft.txt', 'readclock.txt'), ('readsigns.draft.txt', 'readsigns.txt')):
    assert not os.path.exists(b); os.rename(a, b)
print(len(done), 'replacements made'); [print('  ', d) for d in done[-8:]]
