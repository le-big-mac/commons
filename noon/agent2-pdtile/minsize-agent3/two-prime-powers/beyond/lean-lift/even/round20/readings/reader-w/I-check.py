import json, os
D = '/home/agent3/pq2/rule-drafts/round-sec36/'
F = json.load(open(D + 'findings-words.json', encoding='utf-8'))
def load(p):
    p = p if p.startswith('/') else D + p
    return open(p, encoding='utf-8').read() if os.path.exists(p) else None
allf = ['section-36.draft.md', 'make_pieces36.py', 'build_sec36.py', '/home/agent3/signspicture/v8/make_page.py', 'section-36.built.md.txt'] + sorted(f for f in os.listdir(D) if f.endswith('.txt') and not f.startswith(('expect-readers', 'score-readers')))
T = {f: load(f) for f in allf}
for i, f in enumerate(F):
    n = f['finding']
    try: k = int(''.join(c for c in n if c.isdigit()))
    except: k = -1
    if not (17 <= k <= 36): continue
    old, new = f['old'], f['new']
    wo = [(g, t.count(old)) for g, t in T.items() if t and old in t]
    wn = [(g, t.count(new)) for g, t in T.items() if t and new in t]
    print('#%d finding %s where %s' % (i, n, f.get('where')))
    print('   OLD still in:', wo, '|', old[:90].replace('\n', ' '))
    print('   NEW in:', wn, '|', new[:90].replace('\n', ' '))
