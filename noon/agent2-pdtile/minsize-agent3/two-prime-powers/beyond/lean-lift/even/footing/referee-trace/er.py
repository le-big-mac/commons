"""er.py: the author's edges-read.json against my verdicts of the first look and against my graph files."""
import json
d = json.load(open('/home/agent3/lean/lift-check/even/footing/trace/edges-read.json', encoding='utf-8'))
print('keys:', list(d.keys()) if isinstance(d, dict) else type(d))
E = d['edges'] if isinstance(d, dict) and 'edges' in d else d
print('edges:', len(E)); print('fields:', sorted(E[0].keys()))
for k, v in (d.items() if isinstance(d, dict) else []):
    if k != 'edges': print(k, ':', json.dumps(v, ensure_ascii=False)[:600])
mine = {}
def put(v, s):
    for e in s.split(): mine[e] = v
put('a taking', 'J20>R1064 J20>R1244 J20>R884 J22>R1066 J22>R1084 J22>R1264 J22>R886 R20b>T18 R16a>R16b R16b>R16a R20h>R20a U20>T21 R1284>T18 Z20>R18a O21>T12 O23>T14 R1086>H24 R1264>N22 T19>N2')
put('named as not taken', 'H24>U20 N24>U20 R1064>R16b R1266>Z20 R1266>U20 Z20b>U22 Z20b>H24 R1644>T22')
put('an error of a pattern', 'R1266>T24 R888>T24 R1644>T24 R1086>P24 R1644>P24 R888>P24 R1266>P24 J22>R884')
put('a mention', 'T24>R10 O23>T23 J24>R20b T24>O23 Z20>R16b R1644>R1244 P24>R1064 J24>O21 R18a>W18 J20>R16b J22>R18b')
print('my looked-up edges:', len(mine))
cnt = {}; who = {}; seen = set()
g = json.load(open('gr.json', encoding='utf-8')); allm = {tuple(e) for e in g['edges_all']}; strict = {tuple(e) for e in g['edges_strict']}
g3 = json.load(open('/home/agent3/lean/lift-check/even/footing/trace/graph3.json', encoding='utf-8')); auth = {tuple(e) for e in g3['edges']}
d2 = json.load(open('/home/agent3/lean/lift-check/even/footing/given2.json', encoding='utf-8')); c2 = {(e['from'], e['to']) for e in d2['edges']}
for e in E:
    a = e.get('from'); b = e.get('to'); k = '%s>%s' % (a, b); seen.add(k)
    v = e.get('verdict'); w = e.get('looked_up_by') or e.get('by'); cnt[v] = cnt.get(v, 0) + 1; who[str(w)] = who.get(str(w), 0) + 1
    flag = ''
    if k in mine and mine[k] != v: flag += ' VERDICT DIFFERS FROM MINE (%s)' % mine[k]
    if k not in mine and 'referee' in str(w): flag += ' SAID TO BE LOOKED UP BY ME, NOT IN MY LIST'
    ing = e.get('in_graphs')
    pass
    print('%-14s %-22s %-28s authorgraph=%s mine(all)=%d strict=%d given2=%d%s' % (k, v, str(w)[:28], ing, (a, b) in allm, (a, b) in strict, (a, b) in c2, flag))
print(cnt); print(who); print('my edges not in the file:', sorted(set(mine) - seen)); print('in the file, not mine:', sorted(seen - set(mine)))
print(json.dumps(E[0], ensure_ascii=False)[:700]); print(json.dumps(E[7], ensure_ascii=False)[:700])
