import json
d = json.load(open('../findings-words.json', encoding='utf-8'))
src = {}
def load(n):
    if n not in src:
        p = n if n.startswith('/') else '../' + n
        try: src[n] = open(p, encoding='utf-8').read()
        except Exception as e: src[n] = None
    return src[n]
built = load('section-36.built.md.txt')
for i, it in enumerate(d):
    try: f = int(it['finding'])
    except: f = None
    if f is None or f > 16: continue
    files = [w[0] for w in it.get('where', [])]
    out = []
    for fn in files + ['section-36.built.md.txt']:
        t = load(fn)
        if t is None: out.append((fn, 'missing')); continue
        out.append((fn, 'old %d new %d' % (t.count(it['old']), t.count(it['new']))))
    print(i, 'F', it['finding'], '|', it['old'][:60].replace('\n', ' '), '|', out)
