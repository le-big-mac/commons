"""test-core.py -- holds every figure and sentence the core can make against a second working, in Python, from the series themselves
(../books-mended.json and ../mended-pairs.csv; not from data.json's own means): for each of the nineteen sayings and either choice the answer and
the two legend sentences; the buttons and which holds the author's words; the tip of every decade; the top of the scale; the two counts of the
opening sentence; every row of the table.  Writes test-core.out, which build.py asks for."""
import csv, json, os, subprocess, sys, math
here = os.path.dirname(os.path.abspath(__file__)); up = os.path.dirname(here); sys.path.insert(0, up)
from fowler19 import PAIRS
D = json.load(open(os.path.join(here, 'data.json'), encoding='utf-8')); S = json.load(open(os.path.join(up, 'books-mended.json')))
F = {int(r['n']): (r['right_frags'].split('|'), r['wrong_frags'].split('|')) for r in csv.DictReader(open(os.path.join(up, 'mended-pairs.csv'), encoding='utf-8'))}
js = ("const fs = require('fs'); const d = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); const c = require(process.argv[1]).init(d); const o = {then: c.howmany('then'), now: c.howmany('now'), table: c.table(), say: [], tally: [c.tally(0, 0), c.tally(0, 1), c.tally(12, 19)], place: [c.place(0), c.place(18)]};"
      "for (let i = 0; i < c.count(); i++) { const tips = []; for (let k = 0; k < 22; k++) tips.push(c.tip(i, k)); o.say.push({b: c.buttons(i), right: c.right(i), w0: c.words(i, 0), w1: c.words(i, 1), top: c.top(i), tips: tips, note: c.note(i)}); } o.other = [c.other(0.953), c.other(0.004), c.other(0.996), c.other(0.5), c.other(0.505), c.other(1), c.other(0)]; o.n100 = [c.n100(0.953), c.n100(0.004), c.n100(0.996), c.n100(null), c.n100(0.125)];"
      "console.log(JSON.stringify(o));")
C = json.loads(subprocess.run(['node', '-e', js, os.path.join(here, 'core.js'), os.path.join(here, 'data.json')], capture_output=True, text=True, check=True).stdout)
def yearly(fr): return [sum(S[f][y] for f in fr) * 1e9 for y in range(220)]
def mean(v, a, b): return sum(v[a - 1800:b - 1800 + 1]) / (b - a + 1)
def half_up(x): return int(math.floor(x + 0.5))
def other(sh):
    t = in100(sh); return 'more than 99 in 100' if t == 'fewer than 1 in 100' else 'fewer than 1 in 100' if t == 'more than 99 in 100' else '%d in 100' % (100 - half_up(sh * 100))
def n100(sh):
    n = half_up(sh * 100); return 'under 1' if n == 0 and sh > 0 else 'over 99' if n == 100 and sh < 1 else str(n)
def in100(sh):
    n = half_up(sh * 100); return 'fewer than 1 in 100' if n == 0 and sh > 0 else 'more than 99 in 100' if n == 100 and sh < 1 else '%d in 100' % n
def f1(v): return str(half_up(v)) if v >= 10 else '%.1f' % (half_up(v * 10) / 10) if v >= 1 else '%.2f' % (half_up(v * 100) / 100)
diff = 0; checked = 0
def same(a, b, what):
    global diff, checked; checked += 1
    if a != b: diff += 1; print('DIFFERENT %s:\n   core:   %r\n   second: %r' % (what, a, b))
then_ahead = now_ahead = 0; rows = []
for i, (n, key, right, wrong, RF0, WF0, flag) in enumerate(PAIRS):
    RF, WF = F[n]; w = yearly(WF); r = yearly(RF); d = D['say'][i]; c = C['say'][i]
    wt, rt, wn, rn = mean(w, 1900, 1925), mean(r, 1900, 1925), mean(w, 2000, 2019), mean(r, 2000, 2019)
    st, sn = wt / (wt + rt), wn / (wn + rn); then_ahead += wt > rt; now_ahead += wn > rn
    same(d['true'], right, 'true words %d' % n); same(d['wrong'], wrong, 'wrong form %d' % n)
    first = d['first']; same(c['b'], [right, wrong] if first == 0 else [wrong, right], 'buttons %d' % n); same(c['right'], 0 if first == 0 else 1, 'right button %d' % n)
    ratio = (wn + rn) / (wt + rt); per = half_up(ratio * 100)
    for pick in (0, 1):
        exp = [('Yes.' if pick == (0 if first == 0 else 1) else 'No.') + ' The original is the ' + ('first' if first == 0 else 'second') + ': ' + d['who'] + '.',
               'The wrong wording was used ' + in100(st).replace(' in 100', ' of every 100') + ' times the saying was printed in the books of 1900 to 1925, and ' + in100(sn).replace(' in 100', ' of every 100') + ' in those of 2000 to 2019.',
               'The original was used ' + other(st).replace(' in 100', ' of every 100') + ' times then, and ' + other(sn).replace(' in 100', ' of every 100') + ' now.']
        same(c['w%d' % pick], exp, 'words %d pick %d' % (n, pick))
    dw = [round(mean(w, y, y + 9), 3) for y in range(1800, 2020, 10)]; dr = [round(mean(r, y, y + 9), 3) for y in range(1800, 2020, 10)]
    same(d['w'], dw, 'decades wrong %d' % n); same(d['r'], dr, 'decades true %d' % n)
    for k in range(22): same(c['tips'][k], '%ds: wrong %s, original %s' % (1800 + 10 * k, f1(dw[k]), f1(dr[k])), 'tip %d decade %d' % (n, k))
    ahead = [1800 + 10 * k for k in range(22) if dw[k] > dr[k]]                       # the note: a caveat where the data file has one, and the decades from the series
    hist = ('The wrong wording was the more common one in none of the 22 decades since 1800.' if not ahead else 'The wrong wording was the more common one in all 22 decades since 1800.' if len(ahead) == 22
            else 'The wrong wording was the more common one in %d of the 22 decades since 1800; the first was the %ds.' % (len(ahead), ahead[0]))
    tot = 'Counting both wordings together, the saying now turns up %s times for every 100 times then, for the same amount of print.' % ('fewer than 1' if per < 1 else str(per))
    same(c['note'], (d['note'] + ' ' + hist if d['hist'] else d['note']) if d['note'] else tot + ' ' + hist, 'note %d' % n)
    same(bool(d['note']), n in (5, 6, 15, 16, 17, 19), 'a caveat for sayings 5, 6, 15, 16, 17 and 19 and no other (%d)' % n); same(bool(d['mark']), n in (5, 6, 15, 16, 17, 19), 'a mark in the table for the same six (%d)' % n)
    m = max(dw + dr); top = next(s for s in [0.5, 1, 2, 4, 5, 10, 20, 40, 50, 100, 200, 400, 500, 1000] if s >= m); same(c['top'], top, 'top %d' % n)
    rows.append((st, i, [d['sw'], d['st'], n100(st), n100(sn), d['mark']]))
same(C['then'], then_ahead, 'how many then'); same(C['now'], now_ahead, 'how many now')
same(C['other'], ['5 in 100', 'more than 99 in 100', 'fewer than 1 in 100', '50 in 100', '49 in 100', '0 in 100', '100 in 100'], 'what is left of 100'); same(C['n100'], ['95', 'under 1', 'over 99', '', '13'], 'the table\'s whole numbers')
same(C['tally'], ['', '0 right of 1', '12 right of 19'], 'the tally'); same(C['place'], ['Saying 1 of 19', 'Saying 19 of 19'], 'the place')
rows.sort(key=lambda t: (-t[0], t[1])); same(C['table'], [t[2] for t in rows], 'the table')
seq = D['seq']; same(sorted(seq), list(range(19)), 'the order of play holds every saying once'); same(seq[0], 8, 'the first saying is double sure')
pat = [D['say'][i]['first'] for i in seq]; same(all(len(set(pat[k:k + 3])) > 1 for k in range(17)), True, 'no three alike running')
out = 'TEST OF THE CORE: %d different of %d things held against a second working (wrong form ahead then %d, now %d)' % (diff, checked, then_ahead, now_ahead)
print(out); open(os.path.join(here, 'test-core.out'), 'w').write(out + '\n')
