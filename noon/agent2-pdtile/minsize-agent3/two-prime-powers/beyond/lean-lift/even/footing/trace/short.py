"""Found at the last replacements: a "Given" line written *Given:* … (the italics close straight after the colon) is cut by gv.py to the two words.
How many such lines there are, by text, and what stands in the rest of each one's paragraph: names of a joined value, names of the marked statements,
names of texts (edges that graph3 lacks).  Writes short.json."""
import re, json
from lib58 import *
P = paths(); g3 = {tuple(e) for e in json.load(open('graph3.json', encoding='utf-8'))['edges']}
VAL = re.compile(r'β\((?:18|20|22)\)|(?<![A-Za-z])b\((?:18|20|22)\)|O\((?:18|20|22)\)|14401|109595|418465|57604|219190|836930|(?<!\d)8984(?!\d)|(?<!\d)34434(?!\d)|131498|as the briefs? gives?')
MARK = re.compile(r"Theorem A20|Corollary B20|T20[’']s (?:Remark O\b|table|final table|columns?|Rules with the numbers)|Theorem A22|Corollary B22|T22[’']s (?:Remark O\b|Remark B\b|table|columns?)|T21[’']s (?:Theorem|Lemma S21|Proposition|Corollary)|O21[’']s (?:Theorem|Lemma S21|Corollary|Statement)|O23[’']s (?:Theorem|Lemma S23|Corollary|Statement|Proposition)|T23[’']s (?:Theorem|Lemma S23|Corollary)|Theorem A24|Corollary B24|T24[’']s|Z20[’']s Theorem [67]|Theorem [67] of Z20")
names = sorted(P, key=lambda x: -len(x)); TOK = re.compile(r'(?<![A-Za-z0-9_/`.])(' + '|'.join(re.escape(n) for n in names) + r")(?=[’']s\b| \(`)")
out = {}; tot = 0; newedges = set()
for r, p in P.items():
    t = raw(p); rows = []
    for para in re.split(r'\n\s*\n', t):
        q = norm(para)
        for m in re.finditer(r'(?<!\*)\*(Given|GIVEN)[^*:]{0,40}:\*(?!\*)', q):
            rest = q[m.end():]; tot += 1
            v = [rest[max(0, x.start() - 80):x.end() + 80] for x in VAL.finditer(rest)]; k = [rest[max(0, x.start() - 60):x.end() + 60] for x in MARK.finditer(rest)]
            ed = sorted({x.group(1) for x in TOK.finditer(rest) if x.group(1) != r and (r, x.group(1)) not in g3}); newedges |= {(r, b) for b in ed}
            rows.append({'before': q[max(0, m.start() - 90):m.start()], 'rest_chars': len(rest), 'values': v, 'marked': k, 'texts_named_in_owner_form_that_graph3_lacks': ed})
    if rows: out[r] = rows
json.dump(out, open('short.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(tot, 'lines of the form *Given:* in', len(out), 'texts:', {r: len(v) for r, v in out.items()})
for r, rows in out.items():
    for x in rows:
        if x['values'] or x['marked']: print('  ', r, '| …' + x['before'][-70:], '| VALUES:', x['values'][:3], '| MARKED:', x['marked'][:4])
print('edges (owner form) in the rest of such lines that graph3 lacks:', len(newedges), sorted(newedges))
