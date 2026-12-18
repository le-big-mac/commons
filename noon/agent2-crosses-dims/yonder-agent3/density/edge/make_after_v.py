"""agent3, 17 Dec 2026.  After the reader's twenty-second look: every Old and New pair of its report (report-reader-v.md) is put
into the file that its "In FILE:" line names, in the reader's words, each Old found exactly once:
  note-fourteenth-b.md -> note-fourteenth-2.md,   note-thirteenth-2.md -> note-thirteenth-3.md.
Then, MINE and marked as such: the thirteenth's new name in the fourteenth, and a closing paragraph of the fourteenth.
The figures that the pairs bring in are made again here from the solver's logs.  Refuses to overwrite.
usage: make_after_v.py > make-after-v.out"""
import io, os, re, collections
E = '/home/agent3/crosses/density/edge/'; L = E + 'long/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
MAP = {'note-fourteenth-b.md': 'note-fourteenth-2.md', 'note-thirteenth-2.md': 'note-thirteenth-3.md'}
for o in MAP.values(): assert not os.path.exists(E + o), o
rep = X(E + 'report-reader-v.md'); body = rep[rep.index('## Report of the hard reader of the edge addendum, twenty-second look'):]
for q in ('MY OWN CHECK OF THE FILE: the same eight coefficients', 'THEOREM 16: shown', 'THE WHOLE NUMBERS: as said', 'WHAT HAD STOOD IN THE WAY: more than the logs show in 3 places', "THE THIRTEENTH'S CLOSING PARAGRAPH: not true in 2 places", 'REQUIRED: 4', 'STANDS: yes'): assert ('\n' + q + '\n') in body, q
heads = re.findall(r'^\*\*(\d+)\. (REQUIRED|SUGGESTED)\. \[', body, re.M); assert [int(n) for n, _ in heads] == list(range(1, 10)) and sum(1 for _, k in heads if k == 'REQUIRED') == 4
trip = []; cur = None; old = None
for l in body.split('\n'):
    m = re.match(r'^In ([A-Za-z0-9.-]+):$', l)
    if m: cur = m.group(1); assert cur in MAP, cur; continue
    m = re.match(r'^- \*\*Old:\*\* `(.*)`$', l)
    if m: assert cur and old is None; old = m.group(1); continue
    m = re.match(r'^- \*\*New:\*\* `(.*)`$', l)
    if m: assert cur and old is not None; trip.append((cur, old, m.group(1))); old = None; cur = None
assert len(trip) == 16 and old is None, len(trip)
T = {f: X(E + f) for f in MAP}; n_in = collections.Counter()
for f, o, n in trip:
    assert T[f].count(o) == 1, ('an Old is not there exactly once', f, T[f].count(o), o[:60]); T[f] = T[f].replace(o, n); n_in[f] += 1
assert dict(n_in) == {'note-fourteenth-b.md': 14, 'note-thirteenth-2.md': 2}, dict(n_in)
# ---- the figures that the pairs bring in, made again from the solver's logs
pat = r'^\s+(\d+)\s+(-?[0-9.]+e[+-]\d+)\s+(Ph1|Pr): (\d+)\(([0-9.e+-]+)\); Du: (\d+)\(([0-9.e+-]+)\)\s+(\d+)s$'
def log(nm):
    lg = X(L + nm + '.pickle.highs.log'); its = re.findall(pat, lg, re.M); obj = float(re.search(r'^\s+objective value:\s+([0-9.e+-]+)$', lg, re.M).group(1)); return its, obj
t14 = T['note-fourteenth-b.md']; nph1 = 0; begun = []; ipm = []; above = {}; secs2 = {}
for nm in ('d3-boxh-1', 'd3-boxi-5', 'd3-boxi-6', 'd3-boxi-7', 'd3-boxi-9'):
    its, obj = log(nm); ph1 = [i for i in its if i[2] == 'Ph1']; nph1 += len(ph1); assert all(abs(float(i[1]) + float(i[6])) <= 1e-5 * max(1.0, abs(float(i[6]))) for i in ph1), nm
    pos = [i for i in its if i[2] == 'Pr' and int(i[3]) > 0]
    if pos: begun.append('{:,.0f}'.format(float(pos[0][1]))); ipm.append('{:,.0f}'.format(obj)); above[nm] = float(pos[-1][1]) - obj; secs2[nm] = int(pos[-1][7]) - int(pos[0][7])
    else: assert nm == 'd3-boxi-7'
assert nph1 == 282 and begun == ['-6,951', '-1,126', '-5,464', '-3,175'] and ipm == ['-2,478', '919', '919', '1,230']
assert 'at objectives of -6,951, -1,126, -5,464 and -3,175 where the interior point had ended at -2,478, 919, 919 and 1,230' in t14
its, obj = log('d3-boxh-1'); pos = [i for i in its if i[2] == 'Pr' and int(i[3]) > 0]; nil = [i for i in its if i[2] == 'Pr' and int(i[3]) == 0]; last2 = int(pos[-1][0])
assert len(nil) == 23 and nil[0][5] == '44474' and nil[-1][5] == '116304' and len({'%.4f' % float(i[1]) for i in nil}) == 1 and its[-1] == nil[-1] and int(nil[-1][7]) == 3519 and 1700 <= int(nil[-1][7]) - int(nil[0][7]) <= 1900 and 99000 <= last2 <= 101000
assert '23 lines of its log with no primal infeasibility' in t14 and 'rising from 44,474 to 116,304, for half an hour until I stopped it' in t14 and 'after some 100,000 steps' in t14
assert ['%.1f' % above[n] for n in ('d3-boxi-5', 'd3-boxi-6', 'd3-boxh-1')] == ['2.1', '2.3', '2.2'] and 'two of them at objectives 2.1 and 2.3 above the interior point\'s, where the first try\'s second phase had last stood 2.2 above it' in t14
s13 = sorted(secs2[n] for n in ('d3-boxi-5', 'd3-boxi-6', 'd3-boxi-9')); assert (s13[0], s13[-1]) == (110, 379) and 'after 110 to 379 seconds of its second phase' in t14 and 350 <= int(nil[0][7]) - int(pos[0][7]) <= 450 and 350 <= secs2['d3-boxh-1'] <= 450 and 'had taken some 400 seconds' in t14
apart = []
for nm in ('d3-boxl-1', 'd3-boxl-2', 'd3-boxl-3', 'd3-boxl-4'):
    its, obj = log(nm); assert its[0][0] == '0' and its[0][2] == 'Pr' and its[0][3] == '0'; apart.append(abs(float(its[0][1]) - obj))
    if nm == 'd3-boxl-1': assert '%.4f' % float(its[0][1]) == '1230.0706' and '%.4f' % obj == '1230.1486'
assert max(apart) < 0.08 and "within 0.08 of the interior point's (1,230.0706 against 1,230.1486 in the theorem's run)" in t14
dinf = lambda nm: float(re.search(r'basic solution dual infeasibility:\s+([0-9.e+-]+)', X(L + nm + '.pickle.highs.log')).group(1))
assert (dinf('d3-boxh-1'), dinf('d3-boxi-7'), dinf('d3-boxi-9')) == (0.019, 0.0156, 0.00465) and 'it had left 0.0190, more than after steps 17 and 19' in t14
# ---- mine: the thirteenth's new name in the fourteenth; the fourteenth's closing paragraph
assert t14.count('note-thirteenth-2.md') == 1 and 'after the thirteenth (`note-thirteenth-2.md`)' in t14; t14 = t14.replace('note-thirteenth-2.md', 'note-thirteenth-3.md')
assert 'NOT READ YET' not in t14 and '- A reading by anyone but me.' in t14 and 'at its twenty-second look' in t14
t13 = T['note-thirteenth-2.md']; assert '*After the reading (mine; read by the same reader at its twenty-second look, against the program that made this form and against its own report).*' in t13 and 'not read by the reader' not in t13
d13 = [(a, b) for a, b in zip(X(E + 'note-thirteenth-2.md').split('\n\n'), t13.split('\n\n')) if a != b]; assert len(d13) == 1 and len(X(E + 'note-thirteenth-2.md').split('\n\n')) == len(t13.split('\n\n')) and d13[0][0].startswith('*After the reading (mine; not read by the reader).*')
closing = ("*After the reading (mine; not read by the reader).* The changes above are the reader's, in the reader's words: every Old and New pair of its report (`report-reader-v.md`) that is for this text, %d of its %d; the other %d are for the closing paragraph of the thirteenth, which now stands as `note-thirteenth-3.md`: that name in the head of this text is mine, put in the place of `note-thirteenth-2.md`, from which the third form differs in that paragraph alone. Two things in this text were wrong before the reading and are right by the reader: I had taken the figure in the dual simplex's column of objectives, in its first phase, for an objective of the programme, and I had taken the twelfth's first try to have been stopped in the second phase. Of the figures that the pairs brought in, the program that made this form (`make_after_v.py`) has made these again from the solver's logs: that on every line of a first phase in the five logs (%d lines) the figure in the column of objectives is minus the sum of the dual infeasibilities on the line; the four objectives at which the second phase began and the interior point's four; the %d lines of the twelfth's first try with no primal infeasibility, their one objective, their counts of dual infeasibilities from 44,474 to 116,304 and the %s seconds between the first of them and the stop (the reader's half an hour); the distances 2.1, 2.3 and 2.2; the 110 to 379 seconds of the second phase in the thirteenth's runs; the objectives at the primal simplex's first line, each within 0.08 of the interior point's; and the three dual infeasibilities of the reader's seventh finding. \"Some 100,000 steps\" and \"some 400 seconds\" are the reader's round figures: the second phase of the twelfth's first try has its last line at step %s, %d seconds after its first, and the first line with no primal infeasibility comes %d seconds after that first. The counts of the reader's own work under the title are the reader's.*"
           % (n_in['note-fourteenth-b.md'], len(trip), n_in['note-thirteenth-2.md'], nph1, len(nil), '{:,}'.format(int(nil[-1][7]) - int(nil[0][7])), '{:,}'.format(last2), secs2['d3-boxh-1'], int(nil[0][7]) - int(pos[0][7])))
T['note-fourteenth-b.md'] = t14.rstrip('\n') + '\n\n' + closing + '\n'
for f, o in MAP.items(): io.open(E + o, 'w', encoding='utf-8').write(T[f])
print("the reader's pairs put in: fourteenth %d, thirteenth %d (of %d)" % (n_in['note-fourteenth-b.md'], n_in['note-thirteenth-2.md'], len(trip)))
for f, o in MAP.items(): print('written %s: %d words (%s: %d)' % (o, len(T[f].split()), f, len(X(E + f).split())))
