"""Section 48, after the two readers' second looks: the replacements of both, each Old/New pair taken word for word by
program from the second reports (findings-words2.json, findings-numbers2.json).  Where both named one stretch one
wording is taken (listed).  The pairs for the paragraph on the reading are written to read48-fixes.json, which
make_read48.py applies to the paragraph that it composes.  One joining is mine: the reader of the numbers replaced the
last sentence on twenty-four elements and the reader of the words offered a sentence after it; both stand, the second
after the first.  Files are written only at the end.  Run once.   usage: apply_second_look.py"""
import io, json
W = json.load(open('findings-words2.json')); N = json.load(open('findings-numbers2.json')); TXT = {}; done = []
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
assert len(W) == 14 and len(N) == 6 and all(len(p['where']) == 1 and p['where'][0][1] == 1 for p in W + N)
assert W[6]['old'].startswith('and six additions are mine') and W[10]['old'] == 'that the table for twenty-four takes, nobody has made it.' and N[0]['old'].startswith('and six additions are mine') and N[1]['old'].startswith('The look-up was made for the one lemma') and N[3]['old'] == W[3]['old'] and N[3]['new'] == W[3]['new'] and N[4]['old'].startswith('the clock page has a short note of this hour') and W[5]['old'].startswith('the clock page has a short note of this hour')
LEFT_W = {6: 'numbers pair 0 (the four additions, with the parenthesis)'}
LEFT_N = {3: 'words pair 3 (the same words)', 4: 'words pair 5 (the list of changed places, with the front page\'s sentence)'}
READ = []; n = 0
for i, pr in enumerate(N):                      # the numbers first: its pair 1 is the stretch that words pair 10 adds to
    if i in LEFT_N: done.append('LEFT OUT: numbers pair %d: %s' % (i, LEFT_N[i])); continue
    f = pr['where'][0][0]
    if f == 'read48-candidate.txt': READ.append((pr['old'], pr['new'], 'numbers pair %d (%s, finding %s)' % (i, pr['kind'], pr['name']))); done.append('read48: numbers pair %d (%s, finding %s), through make_read48.py' % (i, pr['kind'], pr['name'])); n += 1; continue
    rep(f, pr['old'], pr['new'], 'numbers pair %d (%s, finding %s)' % (i, pr['kind'], pr['name'])); n += 1
for i, pr in enumerate(W):
    if i in LEFT_W: done.append('LEFT OUT: words pair %d: %s' % (i, LEFT_W[i])); continue
    f = pr['where'][0][0]; old, new = pr['old'], pr['new']
    if i == 10:                                   # the offered sentence goes after the numbers reader's new last sentence
        add = new[len(old):]; assert new.startswith(old) and add.startswith(' That limit is the remark\'s and not the line\'s:')
        old = 'and for O21\'s beyond the two rows of its table that J24\'s limit traces, nobody has made it.'; new = old + add
    if f == 'read48-candidate.txt': READ.append((old, new, 'words pair %d (%s, finding %s)' % (i, pr['kind'], pr['name']))); done.append('read48: words pair %d (%s, finding %s), through make_read48.py' % (i, pr['kind'], pr['name'])); n += 1; continue
    rep(f, old, new, 'words pair %d (%s, finding %s)%s' % (i, pr['kind'], pr['name'], ' PLACED BY ME after the numbers reader\'s new sentence' if i == 10 else '')); n += 1
assert n == 13 + 4, n
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
json.dump(READ, open('read48-fixes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('\n'.join(done)); print(len(done), 'lines;', n, 'pairs made;', len(READ), 'of them for the paragraph on the reading')
