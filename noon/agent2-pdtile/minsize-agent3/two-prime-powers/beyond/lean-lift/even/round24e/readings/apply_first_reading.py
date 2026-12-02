"""Section 47, after the two readers' first looks: the replacements of both, each Old/New pair taken word for word by
program from the reports (findings-words.json, findings-numbers.json, made by parse_findings47.py).  Where the two
readers named one stretch, the words reader's fuller wording is taken and the numbers reader's pair is left out (listed
below).  One pair of the words reader is NOT made: its replacement for the piece `dots` says that the picture page is
not redrawn; I redrew it instead (the picture's fourteenth version), which the reader names as the other way.
Three brackets that the words reader asks for at places without a piece are added as pieces, with their lines in
build_sec47.py.  Files are written only at the end.  Run once.   usage: apply_first_reading.py"""
import io, json
W = json.load(open('findings-words.json')); N = json.load(open('findings-numbers.json')); TXT = {}; done = []
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
assert len(W) == 62 and len(N) == 20 and all(len(p['where']) == 1 and p['where'][0][1] == 1 for p in W + N)
NOT_W = {25: 'the piece `dots`: not made; the picture is redrawn instead'}
assert W[25]['old'].startswith('and for twenty-four marks since section 47') and W[36]['old'].startswith('and proves nothing new, with two referees in three looks') and W[37]['old'].startswith('and it leans on two referees')
TAKE_N = {4: 'finding 4, first pair', 11: 'finding 6 (offered)', 12: 'finding 6 (offered)', 13: 'finding 6 (offered)', 14: 'finding 7 (offered)', 18: 'finding 10 (offered)', 19: 'finding 11 (offered: two consequences, the reader\'s own)'}
LEFT_N = {0: 'words pair 8 (at least nine)', 1: 'words pair 7', 2: 'words pair 6', 3: 'words pair 17', 5: 'words pair 18', 6: 'words pair 10', 7: 'words pair 11 (the added lemma\'s gap, told once)', 8: 'words pair 12', 9: 'words pair 13', 10: 'words pair 14', 15: 'words pair 16', 16: 'words pair 15', 17: 'words pair 51'}
assert sorted(list(TAKE_N) + list(LEFT_N)) == list(range(20))
n = 0
for i, pr in enumerate(W):
    if i in NOT_W: done.append('NOT MADE: words pair %d: %s' % (i, NOT_W[i])); continue
    rep(pr['where'][0][0], pr['old'], pr['new'], 'words pair %d (%s, finding %s)' % (i, 'REQUIRED' if i <= 36 else 'OFFERED', pr['name'])); n += 1
for i, pr in enumerate(N):
    if i in LEFT_N: done.append('LEFT OUT: numbers pair %d: the same stretch is replaced by %s' % (i, LEFT_N[i])); continue
    rep(pr['where'][0][0], pr['old'], pr['new'], 'numbers pair %d (%s)' % (i, TAKE_N[i])); n += 1
assert n == 61 + 7, n
# the three brackets that the words reader asks for where no piece stands (its finding 13), as pieces
load('pieces47.md'); add = '''
=== sec41nd
 [Added @@NOW@@ UTC, 2 December: twenty-four elements since section 47, given all that its joined statement is given; twenty-five and more are not done.]

=== sec43nd
 [Added @@NOW@@ UTC, 2 December: for twenty-four elements section 47 says it of 3206110, given all that its joined statement is given; for twenty-six and beyond nothing says it.]

=== sec46c
 [Added @@NOW@@ UTC, 2 December: ended since, without a gain: section 47.]
'''
TXT['pieces47.md'] = TXT['pieces47.md'].rstrip('\n') + '\n' + add; done.append('pieces47.md: three new pieces sec41nd, sec43nd, sec46c (words reader, finding 13)')
load('build_sec47.py')
rep('build_sec47.py', "P = pieces('pieces47.md'); assert len(P) == 37", "P = pieces('pieces47.md'); assert len(P) == 40", 'forty pieces')
rep('build_sec47.py', "s = after(s, 'The bound for β(24) does not change by this section: it needs the other rows.', P['sec46a'])",
    "s = after(s, 'Twenty-four elements and more.', P['sec41nd']); s = after(s, 'so nothing says that any count of this section or of section 42 is the largest for its size', P['sec43nd']); s = after(s, 'The long list of runs of section 45 is still going.', P['sec46c'])\ns = after(s, 'The bound for β(24) does not change by this section: it needs the other rows.', P['sec46a'])", 'three more brackets in the note')
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
print('\n'.join(done)); print(len(done), 'lines;', len(TXT), 'files;', n, 'replacements of the readers')
