# reader, second look: is each New of the first report in place, is each Old gone?
import json, os, re
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(n): return open(os.path.join(D, n), encoding='utf-8').read()
def flat(s): return re.sub(r'\s+', ' ', s)
J = json.load(open(os.path.join(D, 'findings-reader.json'), encoding='utf-8'))
CUR = {f: flat(rd(f)) for f in ('section-45.draft.md', 'pieces45.md', 'index-line45.txt', 'owner-note45.txt')}
FIRST = {f: flat(rd('as-first-read/' + f)) for f in CUR}
print(len(J), 'pairs;', sum(p['kind'] == 'REQUIRED' for p in J), 'REQUIRED,', sum(p['kind'] == 'OFFERED' for p in J), 'OFFERED')
notin = 0
for i, p in enumerate(J):
    f = p['where'][0][0]; o, w = flat(p['old']), flat(p['new'])
    c_new, c_old, c_first = CUR[f].count(w), CUR[f].count(o), FIRST[f].count(o)
    flag = '' if (c_new == 1 and c_first == 1 and (c_old == 0 or o in w)) else '   <-- LOOK'
    if flag: notin += 1
    if flag or i in (0, 27): print(i, p['kind'], f, 'new in place:', c_new, '| old left:', c_old, '| old in first text:', c_first, '|', o[:60], flag)
print('pairs to look at:', notin)
for f in CUR: print(f, len(FIRST[f].split()), '->', len(CUR[f].split()), 'words')
