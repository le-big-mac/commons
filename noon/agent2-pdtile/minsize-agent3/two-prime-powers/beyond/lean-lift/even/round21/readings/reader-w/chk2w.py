"""words reader, second look: for every Old -> New pair of my first report (as the coordinator's parser listed them in
findings-words.json; read only), how often the New and the Old stand in the current source and in the source as first read."""
import json, os, sys
D = os.path.expanduser('~/pq2/rule-drafts/round-sec37/')
P = json.load(open(D + 'findings-words.json', encoding='utf-8'))
def rd(p):
    try: return open(p, encoding='utf-8').read()
    except Exception as e: return None
ALL = ['section-37.draft.md', 'make_pieces37.py', 'make_small37.py', 'slips.txt', 'index-line37.txt', 'owner-note37.txt']
cur = {f: rd(D + f) for f in ALL}
cur['make_page.py'] = rd(os.path.expanduser('~/signspicture/v9/make_page.py'))
cur['v9_patch2.py'] = rd(os.path.expanduser('~/signspicture/v9/v9_patch2.py'))
for k, p in enumerate(P):
    old, new = p['old'], p['new']
    hits = ['%s new %d old %d' % (f, t.count(new), t.count(old)) for f, t in cur.items() if t and (new in t or old in t)]
    print('W%-2d f%-3s %s | %s || %s' % (k, p['finding'], [w[0] for w in p['where']], '; '.join(hits) or 'NEITHER OLD NOR NEW IN ANY SOURCE', old[:60].replace('\n', ' ')))
