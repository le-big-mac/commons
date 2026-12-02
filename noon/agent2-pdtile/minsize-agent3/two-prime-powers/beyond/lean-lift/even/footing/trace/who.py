"""who.py: for each statement that carries a joined value by names, the Given stretches of OTHER texts that name it."""
import json, sys, re
G = json.load(open('gv.json', encoding='utf-8'))
T = [('T20', r'Theorem A20|Corollary B20|T20[’\']s (?:Remark O\b|table|final table|Remark 18)'), ('T22', r'Theorem A22|Corollary B22|T22[’\']s (?:Remark O\b|Remark B\b|table|final table)'),
     ('T21', r'T21[’\']s (?:Theorem|Lemma S21|Proposition|table)|Lemma S21'), ('O21', r'O21[’\']s (?:Theorem|Lemma S21|Corollary|table|Statement)|Theorem O\b'), ('O23', r'O23[’\']s (?:Theorem|Lemma|Corollary|table|Statement)|Theorem O23'),
     ('T23', r'T23[’\']s (?:Theorem|Lemma|Corollary|Proposition|table)|Lemma S23'), ('T18', r'Theorem A18|Corollary B18'), ('T24', r'Theorem A24|Corollary B24|T24[’\']s')]
skipJ = len(sys.argv) > 1
for X, pat in T:
    print('=====', X, pat)
    for A, S in G.items():
        if A == X or (skipJ and A in ('J18', 'J20', 'J22')): continue
        for s in S:
            for m in re.finditer(pat, s['text']):
                print('  %s [%s] …%s⟦%s⟧%s…' % (A, 'LIST' if s['kind'] == 'list' else s['head'].replace('[above] ', '^')[:40], s['text'][max(0, m.start() - 60):m.start()], m.group(0), s['text'][m.end():m.end() + 100]))
