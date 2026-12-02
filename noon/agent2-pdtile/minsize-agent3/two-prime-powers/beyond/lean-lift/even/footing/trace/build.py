"""Builds result.md from result.tpl.md: every {{Q¶ROLE¶start¶end}} is cut from the final text of ROLE (line breaks taken out),
from the first place of `start` to the end of the first `end` at or after it (end left out: the start alone);
{{T¶…}} the same for a table cell; {{=name}} a number or list formed here by program.  Writes quotes.log (how often each start stands in its file)."""
import re, json, math, sys
from lib58 import *
P = paths(); TXT = {r: norm(raw(p)) for r, p in P.items()}
FOOT = '/home/agent3/lean/lift-check/even/footing/'
TXT['REF2'] = norm(raw(FOOT + 'report-referee-trace-2.md'))   # the second report
TXT['REF'] = norm(raw(FOOT + 'report-referee-trace.md'))   # the referee's report, for quotations given to the report
G = json.load(open('gv.json', encoding='utf-8')); g3 = json.load(open('graph3.json', encoding='utf-8'))
d = json.load(open('/home/agent3/lean/lift-check/even/footing/given.json', encoding='utf-8'))
E = {tuple(e) for e in g3['edges']}; TH = {(e['from'], e['to']) for e in d['edges'] if e['to'] in P}
adj = {}
for a, b in E: adj.setdefault(a, set()).add(b)
ten = ['T24', 'R1644', 'R1464', 'R1284', 'R10104', 'R1266', 'R1086', 'R888', 'P24', 'R20h']
seen = set(ten); st = list(ten)
while st:
    v = st.pop()
    for w in adj.get(v, ()):
        if w not in seen: seen.add(w); st.append(w)
STRICT = re.compile(r'β\((?:18|20|22)\)|(?<![A-Za-z])b\((?:18|20|22)\)|O\((?:18|20|22)\)|14401|109595|418465|57604|219190|836930|(?<!\d)8984(?!\d)|(?<!\d)34434(?!\d)|131498')
zero = [r for r in P if not STRICT.search(TXT[r])]
NAMEV = re.compile(r'β\((?:18|20|22)\)|(?<![A-Za-z])b\((?:18|20|22)\)|O\((?:18|20|22)\)|14401|109595|418465')
nonames = [r for r in P if not NAMEV.search(TXT[r])]
ingiven = sorted({r for r, S in G.items() for s in S if STRICT.search(s['text'])})
# T20's table read as data: the rows that are not three even classes
t = TXT['T20']; i = t.index('| (18,2) | 0 | 0 | 17968'); seg = t[t.rfind('| 3-split', 0, i):i + 6000]
rows = re.findall(r'\| \((\d+(?:,\d+)*)\) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| (closed|open)[^|]*\|', seg)
last = lambda c: int(re.findall(r'\d+', c)[-1]); oth = []
for r in rows:
    sp = tuple(int(x) for x in r[0].split(','))
    if len(sp) == 3 and all(x % 2 == 0 for x in sp): continue
    oth.append((last(r[3]) if len(sp) <= 2 else last(r[1]) + last(r[2]) + last(r[3]), sp))
oth.sort(reverse=True); r182 = [x for x in oth if x[1] == (18, 2)][0][0]
V = {'n_stretch': sum(len(S) for S in G.values()), 'n_stretch_theirs': sum(x['given_stretches'] + x['given_lists'] for x in d['texts']),
     'e_mine': len(E), 'e_theirs': len(TH), 'e_theirs_all': len(d['edges']), 'e_both': len(E & TH), 'e_mine_only': len(E - TH), 'e_theirs_only': len(TH - E),
     'n_reached': len(seen), 'not_reached': ', '.join(sorted(set(P) - seen)), 'pairs': '; '.join(a + ' and ' + b for a, b in sorted(E) if (b, a) in E and a < b),
     'zero': ', '.join(zero), 'n_zero': len(zero), 'nonames': ', '.join(nonames), 'n_nonames': len(nonames), 'ingiven': ', '.join(ingiven), 'n_ingiven': len(ingiven),
     'names_T24': ', '.join(sorted(a for a, b in E if b == 'T24')), 'names_O23': ', '.join(sorted(a for a, b in E if b == 'O23')), 'names_T23': ', '.join(sorted(a for a, b in E if b == 'T23')),
     'names_O21': ', '.join(sorted(a for a, b in E if b == 'O21')), 'names_T21': ', '.join(sorted(a for a, b in E if b == 'T21')), 'names_T22': ', '.join(sorted(a for a, b in E if b == 'T22')),
     'names_J': ', '.join(sorted(a for a, b in E if b in ('J18', 'J20', 'J22'))) or 'none', 'T19_names': ', '.join(sorted(adj['T19'])),
     's_o21': 62838 + 2*57604, 's_o21_b18': 62838 + 2*57898, 's_t21_q': 62838 + 2*89204, 'c18': math.comb(18, 9), 's_b18': math.comb(18, 9) + 9278,
     'z_iii': 2*8984, 'z_row': 2*8984 + 2178, 'z_iii_f': 2*9278, 'z_row_f': 2*9278 + 2178, 'thr1': 30688 // 2, 'thr2': 32346 // 2, 'thr3': 32872 // 2,
     'n_oth': len(oth), 'oth_max': '%d at %s' % (oth[0][0], str(oth[0][1]).replace(' ', '')), 'oth_182': r182,
     'c22': math.comb(22, 11), 'b22_row': 851172 - math.comb(22, 11), 't22_1822': 87516 + 4356 + 4*9278 + 8206, 't22_184': 6*9278 + 8206, 't22_202': 2*35538 + 8206, 'c20': math.comb(20, 10), 'b20_row': 220294 - math.comb(20, 10)}
V['z20_hits'] = 'in Z20: ' + ', '.join('%s %d times' % (nm, TXT['Z20'].count(s)) for nm, s in (('β(18)', 'β(18)'), ('8984', '8984'), ('"(18,2)"', '(18,2)'), ('"eighteen"', 'eighteen')))
V['n_other'] = len(P) - len({'T20', 'O21', 'T21', 'T22', 'O23', 'T23', 'T24', 'J18', 'J20', 'J22', 'J24'})
# --- after the referee's report ---
d2 = json.load(open(FOOT + 'given2.json', encoding='utf-8')); T2 = {(e['from'], e['to']) for e in d2['edges'] if e['to'] in P}
rr = json.load(open(FOOT + 'referee-trace/gr.json', encoding='utf-8')); GR = {(e[0], e[1]) for e in rr['edges_all']}
def refnum(pat):
    m = re.findall(pat, TXT['REF']); assert len(m) == 1, (pat, m); return int(m[0])
ER = json.load(open('edges-read.json', encoding='utf-8'))
inmine = lambda e: e['in_graphs']['author (graph3)']
V.update({'o1_thr': (215998 - 62838) // 2, 'thr4': 31850 // 2,
  'n2_all': len(d2['edges']), 'n2_58': len(T2), 'n2_both': len(T2 & E), 'n2_mine_only': len(E - T2), 'n2_only_n': len(T2 - E), 'n2_only': ', '.join(a + ' → ' + c for a, c in sorted(T2 - E)),
  'ref_gr_n': len(GR), 'ref_all': refnum(r'\| mine, every form \| (\d+) \|'), 'ref_strict': refnum(r'\| mine, without bare names \| (\d+) \|'),
  'ref_common': refnum(r'\| in all three \(mine, author.s, given2\) \| (\d+) \|'), 'ref_differ': refnum(r'\| on which two of the three differ \| (\d+) \|'),
  'k21_by': ', '.join(sorted(a for a, c in E if c == 'K21')) or 'no text', 'k23_by': ', '.join(sorted(a for a, c in E if c == 'K23')) or 'no text',
  'er_n': len(ER), 'er_both': sum(e['looked_up_by'] == 'both' for e in ER), 'er_author': sum(e['looked_up_by'] == 'the author' for e in ER), 'er_ref': sum(e['looked_up_by'] == 'the referee' for e in ER),
  'er_authall': sum(e['looked_up_by'] != 'the referee' for e in ER), 'er_refall': sum(e['looked_up_by'] != 'the author' for e in ER), 'er_bef': sum(e['author_looked_it_up'] == 'before the report' for e in ER),
  'er_take': sum(e['verdict'] == 'a taking' for e in ER), 'er_mention': sum(e['verdict'] == 'a mention' for e in ER), 'er_not': sum(e['verdict'] == 'named as not taken' for e in ER), 'er_err': sum(e['verdict'] == 'an error of a pattern' for e in ER),
  'er_mine_no': sum(inmine(e) and e['verdict'] != 'a taking' for e in ER), 'er_take_missing': sum((not inmine(e)) and e['verdict'] == 'a taking' for e in ER), 'er_mine_n': sum(inmine(e) for e in ER)})
assert V['ref_gr_n'] == V['ref_all'] and V['n2_all'] == refnum(r'\| `given2\.json` \| (\d+) \(\d+ among the 58\) \|') and V['n2_58'] == refnum(r'\| `given2\.json` \| \d+ \((\d+) among the 58\) \|') and V['n2_both'] == V['ref_common'] and V['n2_mine_only'] == refnum(r"\| the author.s only, against given2 \| (\d+) \|") and V['n2_only_n'] == refnum(r"\| given2.s only, against the author.s \| (\d+) \|"), 'my counts against given2 differ from the referee\'s'
rows = ['| edge | verdict | looked up by | in my graph | in place, or a note |', '|---|---|---|---|---|']
for e in ER:
    who = e['looked_up_by'] + (' (I: ' + e['author_looked_it_up'] + ')' if e['author_looked_it_up'] else '')
    place = ('{{T¶%s¶%s}}' % (e['from'], e['anchor_in_the_naming_text']) if e['anchor_in_the_naming_text'] else '') + ('; ' if e['anchor_in_the_naming_text'] and e['note'] else '') + e['note']
    rows.append('| %s → %s | %s | %s | %s | %s |' % (e['from'], e['to'], e['verdict'], who, 'yes' if inmine(e) else 'no', place))
V['edges_table'] = '\n'.join(rows)
five = [e for e in ER if e['author_looked_it_up'].startswith('before the text was returned')]
V['er_bef5'] = len(five); V['five_names'] = ', '.join(e['from'] + ' → ' + e['to'] for e in five)
SH = json.load(open('short.json', encoding='utf-8')); se = sorted({(r, x) for r, rows_ in SH.items() for row in rows_ for x in row['texts_named_in_owner_form_that_graph3_lacks']})
V.update({'short_n': sum(len(v) for v in SH.values()), 'short_texts_n': len(SH), 'short_texts': ', '.join(SH), 'short_edges_n': len(se), 'short_edges': ', '.join(a + ' → ' + c for a, c in se)})
log = []
def cut(m):
    kind, role, start = m.group(1), m.group(2), m.group(3); end = m.group(4)
    tx = TXT[role]; n = tx.count(start)
    if n == 0: log.append('MISSING start in %s: %s' % (role, start)); return '⟦MISSING⟧'
    i = tx.index(start)
    if end:
        j = tx.find(end, i)
        if j < 0: log.append('MISSING end in %s: %s' % (role, end)); return '⟦MISSING⟧'
        q = tx[i:j + len(end)]
    else: q = start
    log.append('%s start %dx, %d chars: %s' % (role, n, len(q), start[:50]))
    q = q.replace('*', '\\*')
    if kind == 'T': q = q.replace('|', '\\|')
    return '«' + q + '»'
tpl = open('result.tpl.md', encoding='utf-8').read()
def val(m):
    if m.group(1) not in V: log.append('MISSING value ' + m.group(1)); return '⟦MISSING⟧'
    return str(V[m.group(1)])
out = re.sub(r'\{\{=([a-z0-9_A-Z]+)\}\}', val, tpl)
out = re.sub(r'\{\{([QT])¶([A-Za-z0-9]+)¶(.*?)(?:¶(.*?))?\}\}', cut, out, flags=re.S)
open('result.md', 'w', encoding='utf-8').write(out); open('quotes.log', 'w', encoding='utf-8').write('\n'.join(log) + '\n')
bad = [l for l in log if l.startswith('MISSING') or not re.search(r'start 1x', l)]
print(len(log), 'quotations and values logged;', len(bad), 'to look at:'); print('\n'.join(bad)); print(len(out.split()), 'words in result.md')
for k in ('n_stretch', 'n_stretch_theirs', 'e_mine', 'e_theirs', 'e_both', 'e_mine_only', 'n_reached', 'not_reached', 'pairs', 'n_zero', 'n_nonames', 'nonames', 'ingiven', 'n_oth', 'oth_max', 'oth_182', 'names_T22', 'names_T21'): print(k, '=', V[k])
