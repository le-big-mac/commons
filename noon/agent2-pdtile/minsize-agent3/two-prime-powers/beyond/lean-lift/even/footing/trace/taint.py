"""Inside each text that names a joined value in a Given: which of its statements name, in their own Given, (0) the value itself,
or (k) a statement of the same text that is already marked.  By names only.  Writes taint.json; prints the marked statements."""
import re, json, sys
G = json.load(open('gv.json', encoding='utf-8'))
V = re.compile(r'β\((?:18|20|22)\)|(?<![A-Za-z])b\((?:18|20|22)\)|O\((?:18|20|22)\)|57604|219190|836930|(?<!\d)8984(?!\d)|(?<!\d)34434(?!\d)|131498|as the briefs? gives?|[bO]\(r\)(?! above)|numbers O\(r\)')
NAME = re.compile(r'(?:Theorem|Lemma|Corollary|Remark|Proposition|Statement|Fact) [A-Za-z0-9′⁺″‴]+|\([A-Z]\d\)')
out = {}
for X in sys.argv[1].split(','):
    S = [s for s in G[X] if s['kind'] != 'list']
    names = []
    for s in S:
        h = s['head'].replace('[above] ', ''); nm = NAME.findall(h)
        s['names'] = nm[:2] if not s['head'].startswith('[above]') else []
    mark = {}
    for i, s in enumerate(S):
        m = V.search(s['text'])
        if m: mark[i] = ('0: ' + m.group(0), 0)
    changed = True
    while changed:
        changed = False
        for i, s in enumerate(S):
            if i in mark: continue
            for j in list(mark):
                for nm in S[j]['names']:
                    if re.search(r'(?<![A-Za-z])' + re.escape(nm) + r'(?![A-Za-z0-9′⁺″‴])', s['text']):
                        mark[i] = ('names ' + nm, mark[j][1] + 1); changed = True; break
                if i in mark: break
            if i not in mark and re.search(r'all the statements above|the statements above|statements? of this text above', s['text']) and any(j < i for j in mark):
                mark[i] = ('"the statements above"', 1); changed = True
    out[X] = [{'head': S[i]['head'], 'why': mark[i][0], 'given': S[i]['text']} for i in sorted(mark)]
    print('==', X, ':', len(S), 'Given stretches of statements;', len(mark), 'marked;', 'not marked:', '; '.join((s['names'][0] if s['names'] else s['head'][:28]) for i, s in enumerate(S) if i not in mark))
    for i in sorted(mark): print('   *', S[i]['head'][:90], '|', mark[i][0], '|', S[i]['text'][:int(sys.argv[2])])
json.dump(out, open('taint.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
