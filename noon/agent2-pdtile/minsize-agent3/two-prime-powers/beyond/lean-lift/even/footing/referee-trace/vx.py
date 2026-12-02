"""vx.py: value stems inside my own stretches (all four kinds) of the 47 texts that the look-up calls 'other'; prints every hit sentence."""
import re, json, sys
G = json.load(open('gx.json', encoding='utf-8'))
SEP = r'[\s,.\u202f\u2009\u00a0]?'
V = re.compile(r'β\s?\(\s?(?:18|20|22)\s?\)|(?<![A-Za-z])b\s?\(\s?(?:18|20|22)\s?\)|O\s?\(\s?(?:18|20|22)\s?\)|57' + SEP + r'604|219' + SEP + r'190|836' + SEP + r'930|(?<!\d)8' + SEP + r'984(?!\d)|(?<!\d)34' + SEP + r'434(?!\d)|131' + SEP + r'498|14' + SEP + r'401|109' + SEP + r'595|418' + SEP + r'465'
               r'|(?i:\bbriefs?\b[^.;]{0,60}\b(?:gives?|gave|states?|lists?|names?|says?|has|have|tells?)\b)|(?i:as (?:the|its|my) briefs?)|(?i:\bjoin)|[βbO]\(r\)|β\(m\)|β\(\d+\), …|…, β\(|(?i:values? of β)|(?i:\brecords?\b)|(?i:largest share)|(?i:exact value)')
skip = {'T20', 'O21', 'T21', 'T22', 'O23', 'T23', 'T24', 'J18', 'J20', 'J22', 'J24'}
kinds = sys.argv[1].split(','); n = 0; per = {}
for r, S in G.items():
    if r in skip: continue
    for s in S:
        if s['kind'] not in kinds: continue
        for m in V.finditer(s['text']):
            n += 1; per[r] = per.get(r, 0) + 1
            print('%s | %s | %s | …%s⟦%s⟧%s…' % (r, s['kind'], s['head'][:60], s['text'][max(0, m.start() - 230):m.start()], m.group(0), s['text'][m.end():m.end() + 230]))
print(n, 'hits;', per); print('texts of the 47 with no hit:', sorted(set(G) - skip - set(per)))
