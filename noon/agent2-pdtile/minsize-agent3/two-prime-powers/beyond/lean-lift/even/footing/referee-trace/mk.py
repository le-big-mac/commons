"""mk.py: who names a value-carrying statement of the seven texts, in any of my stretches (kinds told), by owner form or after "From X"/"X (`…`):" within the same list part.
Marked names (by the look-up's taint list and my reading): T20: Theorem A20, Corollary B20, Remark O, table/columns/Rules with the numbers; T22: Theorem A22, Corollary B22, Remark B, Remark O, table;
T21: Lemma S21, Theorem 1, Theorem 2, Corollary, Proposition 3, Propositions T2/T3; O21: Lemma S21, Theorem O, Corollary P; O23: Lemma S23, Theorem O23, Corollary P23; T23: Lemma S23, Theorem 1, Theorem 2, Corollary, Proposition 3; T24: Theorem A24, Corollary B24, Lemma R1842, Remark B, Remark X24, Remark R1842′, table."""
import re, json
G = json.load(open('gx.json', encoding='utf-8'))
M = {'T20': r'Theorem A20|Corollary B20|Remark O\b|tables?\b|columns?\b|Rules with the numbers|rows?\b',
     'T22': r'Theorem A22|Corollary B22|Remark B\b|Remark O\b|tables?\b|columns?\b|Rules with the numbers',
     'T21': r'Lemma S21|Theorems? [12]\b|Corollary\b|Proposition 3\b|Proposition T[23]|tables?\b|248462',
     'O21': r'Lemma S21|Theorem O\b|Corollary P\b|Statement (?:7|8|10)\b|tables?\b|215998|245760',
     'O23': r'Lemma S23|Theorem O23|Corollary P23|Statement (?:8|9)\b|tables?\b',
     'T23': r'Lemma S23|Theorems? [12]\b|Corollary\b|Proposition 3\b|tables?\b|947100',
     'T24': r'Theorem A24|Corollary B24|Lemma R1842|Remark B\b|Remark X24|Remark R1842|tables?\b|Lemma L213|Remark OS′'}
res = {}
for A, S in G.items():
    for s in S:
        t = s['text']
        for X, pat in M.items():
            if X == A: continue
            for m in re.finditer(r'(?<![A-Za-z0-9])' + X + r"(?:[’']s| \(`[^`]*`\)| as (?:returned|revised)|:)?[^;.]{0,160}?(" + pat + ')', t):
                seg = t[m.start():m.end()]
                if re.search(r'(?<![A-Za-z0-9])(?:T1[2-9]|T2[0-4]|O2[13]|N2[24]|[RUWHZKP]\d+[ab]?)[’\']s', seg[len(X) + 2:]): continue   # another owner stands between
                res.setdefault((A, X), {}).setdefault(m.group(1), []).append((s['kind'], s['head'][:50], t[max(0, m.start() - 60):m.end() + 90]))
for (A, X), d in sorted(res.items()):
    for nm, v in d.items():
        kinds = sorted({k for k, _, _ in v})
        print('%s -> %s: %s  x%d %s | %s | …%s…' % (A, X, nm, len(v), kinds, v[0][1], v[0][2]))
