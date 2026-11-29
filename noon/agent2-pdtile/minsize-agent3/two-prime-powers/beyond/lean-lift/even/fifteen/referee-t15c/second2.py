"""Second look, checks by program: tables, quotations, counts of the added tests of the third referee's part, old stretches."""
import re, json, glob
F = '/home/agent3/lean/lift-check/even/fifteen/'; T = F + 't15/'
new = open(T + 'result.md', encoding='utf-8').read(); old = open(T + 'result.as-returned.md', encoding='utf-8').read()
mine = open(F + 'report-referee-t15c.md', encoding='utf-8').read()
def ws(s): return re.sub(r'\s+', ' ', s)
print('== 1. the second table against my rows (rows26.py with the two remarks)')
from rows26 import ROWS
seg = new[new.index('| 3-split | N | II | III | total | as returned |'):new.index('(In the row (11,3,1) the numbers are those of a multiset heavy at 5')]
tab = {}
for line in seg.split('\n'):
    m = re.match(r'\| \(([0-9,]+)\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|', line)
    if m: tab[tuple(int(t) for t in m.group(1).split(','))] = tuple(int(m.group(i)) for i in range(2, 7))
diff = 0
for s, (N, II, III, tot, kind) in ROWS.items():
    II2 = 0 if len(s) == 2 else (2790 if s == (11, 3, 1) else II); want = (1202, II2, III, 1202 + II2 + III, tot)
    if tab.get(s) != want: diff += 1; print('  DIFFERENT', s, tab.get(s), want)
print('  rows parsed:', len(tab), 'rows that differ from mine:', diff, '| largest three:', sorted(((v[3], s) for s, v in tab.items()), reverse=True)[:3], '| sums right:', all(v[0] + v[1] + v[2] == v[3] for v in tab.values()))
print('== 2. thirteen elements: tables15r.out and the table of part 3 against my rows13.py')
from rows13 import ROWS13
out = open(T + 'tables15r.out', encoding='utf-8').read(); seg = out[out.index('thirteen elements:'):]; t13 = {}
for line in seg.split('\n'):
    m = re.match(r'\| \(([0-9,]+)\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|', line)
    if m: t13[tuple(int(t) for t in m.group(1).split(',') if t)] = tuple(int(m.group(i)) for i in range(2, 6))
d13 = 0
for s, v in ROWS13.items():
    want = (330, 0 if len(s) == 2 else v[1], v[2], v[4])
    if t13.get(s) != want: d13 += 1; print('  DIFFERENT', s, t13.get(s), want)
print('  rows in tables15r.out:', len(t13), '(with (11,1,1):', (11, 1, 1) in t13, ') rows that differ from mine:', d13)
seg = new[new.index('*Thirteen elements, Remark S″ (d)*'):]; seg = seg[:seg.index('\n\n', seg.index('| 3-split |'))]; p13 = {}
for line in seg.split('\n'):
    m = re.match(r'\| \(([0-9,]+)\) \| (\d+) \| (\d+) \| (\d+) \|', line)
    if m: p13[tuple(int(t) for t in m.group(1).split(',') if t)] = tuple(int(m.group(i)) for i in range(2, 5))
r13 = json.load(open(T + 'run13-rows-78.out')); dd = 0
for k, v in r13['rows'].items():
    s = tuple(int(t) for t in k.strip('()').split(',') if t)
    if p13.get(s) != tuple(v) or v[2] != ROWS13[s][4]: dd += 1; print('  DIFFERENT', s, p13.get(s), v, ROWS13[s][4])
print('  run13-rows-78.out: multisets', r13['multisets'], 'failures', r13['failures'], 'largest', r13['largest'], 'moduli', len(r13['by_modulus']), '| rows in part 3:', len(p13), 'rows in the output:', len(r13['rows']), 'different:', dd)
print('  rows of thirteen attained in that run:', [k for k, v in r13['rows'].items() if v[1] == v[2]])
print('== 3. quotations')
q = 'I found no gap, no wrong number and no multiset that exceeds a row or 4654. Lemma S holds as written, given what it lists; the bound 1204 of Lemma B15 is taken as stated, and was tested here only as the column N. What must change is one credit and two wordings. Four true things are not drawn, the most useful being that the largest row can read 4158 instead of 4384, and that a multiset with 3-split (11,3,1) has 3992 bad signings against the text\'s "largest met" of 3974.'
print('  verdict of the third referee: in result.md', ws(new).count(q), 'time(s); in my report as saved', ws(mine).count(q))
for name, s in (('bracket of the credit', '(N1\'s Theorem 5 and T12\'s Theorem A have such tables, and their proofs have every kind of bound that Lemma S uses: slice 0 puts ε|T into N(T); equal slices put (ε|T, −ε|T′) into N(T ∪ T′); half of N(C ∪ {u}) for each sign of u (T12\'s (H)); III inside the product of the Bad(C_t); and, in T12\'s row (8,2,2), "three equal sums, or a signing of N′". There the rows are then refined; Lemma S leaves them crude.)'),
                ('sentence of "Mine"', 'Lemma S: only that for fifteen elements the unrefined products, with |N(B)| ≤ 1204 of Lemma B15, stay below 4654 in every row, and the table; the kinds of bound are N1\'s and T12\'s.'),
                ('change 2', 'which needs, beside |N(B)| ≤ 1204 of Lemma B15, only the known numbers for fewer elements'),
                ('change 3', 'β(3), …, β(8) of the third text (table of its part 0; β(6) and β(8) are the exact values proved after Theorem 6 in §4, not Theorem 6\'s numbers)')):
    print('  ', name, ': in result.md', ws(new).count(s), '; in my report', ws(mine).count(s))
t12 = ws(open(F + '../twelve/t12/result.final.md', encoding='utf-8').read())
c = 'at most 6 unless the first live level of 5 has structure ((4,2,2,2,2); 0) (all of B in one group, classes of 4, 2, 2, 2, 2)'
i = t12.index(c); print('  Lemma N12\'s clause: in T12 final', t12.count(c), 'time(s); in result.md', ws(new).count(c)); print('   its sentence in T12:', t12[t12.rfind('For twelve', 0, i):i + len(c) + 1])
print('  "Theorem 6" in result.md:', [new[m.start() - 60:m.end() + 40].replace('\n', ' ') for m in re.finditer('Theorem 6', new)])
print('== 4. blocks of my part, as returned against revised')
import difflib
def block(txt, start, end):
    i = txt.index(start); return txt[i:txt.index(end, i) + len(end)]
for name, a, b in (('statement of Lemma S', '**Lemma S (the other first splits).**', '\n'), ('proof of Lemma S with its table', '**Proof of Lemma S.**', 'is attained.) ∎'), ('statement of Theorem 1', '**Theorem 1.**', '\n'), ('proof of Theorem 1', '**Proof of Theorem 1.**', '∎')):
    x, y = block(old, a, b), block(new, a, b); sm = difflib.SequenceMatcher(None, x, y, autojunk=False)
    ch = [(tag, x[i1:i2], y[j1:j2][:140]) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != 'equal']
    print('  ', name, ': identical' if not ch else ': %d change(s): %s' % (len(ch), ch), '| numbers of the old block all still there:', set(re.findall(r'\d+', x)) <= set(re.findall(r'\d+', y)))
print('== 5. the added runs, numbers of my part from the outputs')
runs = sorted(glob.glob(T + 'runr-*-7?.out') + glob.glob(T + 'runr-*-8?.out')); tot = 0; fl = 0; two = 0; twoII = 0; rows = {}; oth = 0; keys = set()
for r in runs:
    d = json.load(open(r)); tot += d['multisets']; fl += d['failures']; two += d.get('two_class', 0); twoII += d.get('two_class_II_nonempty', 0); keys |= set(d)
    mo = d.get('max_count_other_split'); oth = max(oth, mo if isinstance(mo, int) else 0)
    for s, v in d.get('rows_r', {}).items():
        e = rows.setdefault(s, [0, 0, v[2], 0]); e[0] += v[0]; e[1] = max(e[1], v[1]); e[3] += v[3]; assert e[2] == v[2]
print('  runs:', len(runs), 'multisets', tot, 'failures', fl, 'two classes', two, 'with II nonempty', twoII, 'largest for another split', oth)
print('  keys about (11,3,1) or two classes:', sorted(k for k in keys if '1131' in k or 'two' in k or 'r1131' in k or '3992' in k))
seg = new[new.index('| 3-split | multisets | largest count met | the row of Remark S′ | multisets that attain the row |'):]; seg = seg[:seg.index('\n\n')]; pt = {}
for line in seg.split('\n'):
    m = re.match(r'\| (\([0-9,]+\)) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|', line)
    if m: pt[m.group(1)] = [int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5))]
print('  table by 3-split of the added runs: rows in the text', len(pt), 'in the outputs', len(rows), 'different:', [s for s in rows if pt.get(s) != rows[s]])
print('  rows of that table against my sharpened rows: different:', [s for s, v in pt.items() if s != '(13,1,1)' and v[2] != tab[tuple(int(t) for t in s.strip('()').split(',') if t)][3]])
d = json.load(open(T + 'runr-r1131-79.out')); print('  runr-r1131-79.out:', {k: d[k] for k in d if k not in ('by_modulus', 'by_split', 'rows_r')})
print('== 6. how often the stretches of possible replacements stand in result.md')
for s in ['and, in T12\'s row (8,2,2), "three equal sums, or a signing of N′".', '(its (b) and (c); by its report unrefereed)', 'let ε ∈ II(B) be bad at 3^(j_0)·e, y of order e.', 'the numbers ν, ν′, b of the proof of Lemma S for at most twelve elements; Lemma G.*', 'they need ν, ν′ and b for at most twelve elements only.', '(e) Columns of Lemma S that are attained though their rows are not:', 'and N = 1202, II = 660, III = 2520 together in the row (13,2),', 'I do not claim that any other row is attained; the largest count that I know for another 3-split is 3992.']:
    print('  ', new.count(s), ws(new).count(s), '|', s)
