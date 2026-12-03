import re, json, glob
D = '/home/agent3/pq2/rule-drafts/round-sec50/'
P = '/home/agent3/signspicture/'
for v in ('v14', 'v15'):
    d = json.load(open(P + v + '/data.json'))
    rows = d if isinstance(d, list) else d.get('rows', d)
    if isinstance(rows, dict):
        print(v, 'keys', list(rows.keys())[:12]); rows = rows.get('rows') or rows.get('data') or []
    ms = [r['m'] for r in rows]
    print(v, 'rows', len(rows), 'm from', min(ms), 'to', max(ms), 'keys', sorted(rows[0].keys()))
    by = {r['m']: r for r in rows}
    ce = [(r['m'], r.get('ceiling_scaled')) for r in rows if r.get('ceiling_scaled') is not None]
    print(v, 'rows with a ceiling', len(ce), '; ceilings at or above 1:', [(m, round(c, 4)) for m, c in ce if c >= 1][:12], 'count', sum(1 for m, c in ce if c >= 1))
    print(v, 'largest ceiling', max(ce, key=lambda x: x[1]), '; largest from 25 on', max([x for x in ce if x[0] >= 25], key=lambda x: x[1]))
    for m in (24, 25, 26, 27, 40, 199, 200, 201, 202, 1000):
        if m in by: print('  ', v, m, by[m].get('ceiling_scaled'), by[m].get('example_scaled'), str(by[m].get('source'))[:90])
    src = {}
    for r in rows:
        if r['m'] >= 25: src[str(r.get('source'))[:60]] = src.get(str(r.get('source'))[:60], 0) + 1
    print(v, 'sources from 25 on:', src)
    if v == 'v15':
        d14 = {r['m']: r for r in (json.load(open(P + 'v14/data.json')) if isinstance(json.load(open(P + 'v14/data.json')), list) else json.load(open(P + 'v14/data.json')).get('rows', []))}
        diff = [m for m in by if m in d14 and by[m].get('example_scaled') != d14[m].get('example_scaled')]
        print('dots (example_scaled) differing between v14 and v15 at', len(diff), 'sizes', diff[:10], '; sizes only in one:', len(set(by) ^ set(d14)))
        dc = [m for m in by if m in d14 and by[m].get('ceiling_scaled') != d14[m].get('ceiling_scaled')]
        print('ceilings differing at', len(dc), 'sizes; least such m', min(dc) if dc else None)
h = open(P + 'v15/picture.html', encoding='utf-8').read()
for w in ('blue', 'level 1', '1/√m', 'checked', 'read by'):
    i = h.find(w); print('html', repr(w), h.count(w), '|', re.sub(r'\s+', ' ', h[max(0, i-150):i+200]) if i >= 0 else '')
for name, pats in (('note.candidate.md', ['none is wanted since section 50', "since section 50 the picture's ceilings"]), ('signs.candidate.md', ['and for every even m, given the texts that the joining text of section 50 names (section 50).]', 'On every Z_n this item has 3.12']), ('clock.candidate.md', ['and, beyond the table, in section 50'])):
    t = open(D + name, encoding='utf-8').read()
    for p in pats:
        for m in re.finditer(re.escape(p), t):
            hs = [x.group(0) for x in re.finditer(r'^## .{0,60}', t[:m.start()], re.M)]
            print('---', name, '[%s]' % (hs[-1] if hs else ''), '\n   …' + t[max(0, m.start()-430):m.start()+60].replace('\n', ' ⏎ '))
