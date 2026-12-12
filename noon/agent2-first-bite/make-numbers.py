"""make-numbers.py [final] : every figure of the write-up and of the page, worked out from the boxes' print-outs.
Writes census.tsv (all bars), numbers.json ({"N": figures as text, "T": tables as markdown}) and prints a few lines.
Without "final" it takes whatever boxes have ended (for drafts); with "final" every box must be there and the
sheet's score (sheet/score-final.out) must exist."""
import glob, hashlib, json, math, os, re, subprocess, sys
U = '/home/agent2/chomp/'
sys.path.insert(0, U); sys.path.insert(0, U + 'sheet')
import census, looks, score

final = len(sys.argv) > 1 and sys.argv[1] == 'final'
BEFORE, SEALED = score.PRESEAL_BOXES, score.SEALED_BOXES
KILLED = ['10x55']        # killed by the account's memory cap; by the first sheet's rule not run again
THIRD = ['10x52']         # the third sheet's box
assert all(not os.path.exists(U + 'out/bars-%s.txt' % b) for b in KILLED)
WANTED = BEFORE + [b for b in SEALED if b not in KILLED] + THIRD
files = [U + 'out/bars-%s.txt' % b for b in WANTED if os.path.exists(U + 'out/bars-%s.txt' % b)]
done = [re.search(r'bars-(\d+x\d+)', f).group(1) for f in files]
assert not final or done == WANTED, 'boxes missing: %s' % [b for b in WANTED if b not in done]
table, seen = census.gather(files)
bad = census.checks(table)
assert not bad, bad
with open(U + 'census.tsv', 'w') as f:
    f.write('rows\tcolumns\tregion\tcopies\tbites\twhere\n')
    for (a, b) in sorted(table):
        if a >= 2:
            f.write('%d\t%d\t%s\t%d\t%d\t%s\n' % (a, b, census.region(a, b), seen[(a, b)], len(table[(a, b)]), ' '.join('%d,%d' % c for c in table[(a, b)])))
paper = score.read_paper(U + 'paper-census.tsv')

N, T = {}, {}
def c(n): return '{:,}'.format(n)
def put(k, v): assert k not in N, k; N[k] = v if isinstance(v, str) else c(v)
WORDS = ['none', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty']
def word(n): return WORDS[n] if n < len(WORDS) else str(n)
def bites_words(cells): return '; '.join('row %d, column %d' % x for x in cells)

bars = dict((k, v) for k, v in table.items() if k[0] >= 2)
reg = dict((k, census.region(*k)) for k in bars)
multi = sorted(k for k in bars if len(bars[k]) > 1)
put('BOXES', len(done)); put('BOXES_SEALED', sum(1 for b in done if b in SEALED)); put('BOXES_BEFORE', sum(1 for b in done if b in BEFORE))
put('BOXES_SEALED_WORD', word(sum(1 for b in done if b in SEALED)))
in_boxes = {}
for f in files:
    for (a, b) in census.read_bars(f):
        in_boxes.setdefault((a, b) if a <= b else (b, a), set()).add(f)
put('BARS', len(bars)); put('BARS_SEVERAL', sum(1 for k in bars if len(in_boxes[k]) > 1))
for name in ('proved', 'old', 'grey', 'new'):
    ks = [k for k in bars if reg[k] == name]
    put(name.upper() + '_BARS', len(ks)); put(name.upper() + '_MULTI', sum(1 for k in ks if len(bars[k]) > 1))
new6 = [k for k in bars if reg[k] == 'new' and k[0] >= 6]
put('NEW6_BARS', len(new6)); put('NEW6_MULTI', sum(1 for k in new6 if len(bars[k]) > 1))
put('MULTI_ALL', len(multi)); put('TRIPLES', sum(1 for k in multi if len(bars[k]) == 3)); put('QUADS', sum(1 for k in multi if len(bars[k]) >= 4))
assert all(len(bars[k]) <= 3 for k in bars)

# by number of rows: the unbroken run of columns from the square on
by = {}
for a in sorted(set(k[0] for k in bars)):
    run = []
    b = a
    while (a, b) in bars:
        run.append(b); b += 1
    if not run:
        continue
    by[a] = run
    put('R%d_TO' % a, run[-1]); put('R%d_BARS' % a, len(run))
    m = [b for b in run if len(bars[(a, b)]) > 1]
    put('R%d_MULTI' % a, len(m))
    put('R%d_NEW_BARS' % a, sum(1 for b in run if reg[(a, b)] == 'new'))
    put('R%d_NEW_MULTI' % a, sum(1 for b in run if reg[(a, b)] == 'new' and len(bars[(a, b)]) > 1))
rows_t = ['| rows | columns counted | bars | with more than one winning first bite | which (new ones in bold, those of the column of 20 in brackets) |', '|---|---|---|---|---|']
for a in sorted(by):
    run = by[a]
    m = [b for b in run if len(bars[(a, b)]) > 1]
    def show(b):
        r = reg[(a, b)]
        s = '%d by %d' % (a, b) + (' (three)' if len(bars[(a, b)]) == 3 else '')
        return '**%s**' % s if r == 'new' else '[%s]' % s if r == 'grey' else s
    rows_t.append('| %d | %d to %s | %s | %s | %s |' % (a, run[0], c(run[-1]), c(len(run)), len(m), ', '.join(show(b) for b in m) or 'none'))
T['BYROWS'] = '\n'.join(rows_t)
assert sum(len(by[a]) for a in by) == len(bars), 'the table by rows does not hold every bar'

def multi_table(keys, head):
    out = ['| bar | %s |' % head, '|---|---|']
    for k in keys:
        out.append('| %d by %d | %s |' % (k[0], k[1], bites_words(bars[k])))
    return '\n'.join(out)
T['MULTI_NEW'] = multi_table([k for k in multi if reg[k] == 'new'], 'winning first bites')
T['MULTI_GREY'] = multi_table([k for k in multi if reg[k] == 'grey'], 'winning first bites')
T['MULTI_OLD'] = multi_table([k for k in multi if reg[k] == 'old'], 'winning first bites (as published; the same in my count)')
old_multi = [k for k in multi if reg[k] == 'old']
if final or all(score.covered(k[0], k[1], done) for k in paper):
    assert sorted(old_multi) == sorted(k for k in paper if len(paper[k]) > 1) and all(bars[k] == paper[k] for k in old_multi), 'the paper\'s table and my count differ'
    assert all(len(bars[k]) == 1 for k in paper if len(paper[k]) <= 1)
    put('PAPER_AGREE_BARS', len(paper)); put('PAPER_AGREE_MULTI', len(old_multi))
put('NEW_MULTI_LIST', ', '.join('%d by %d' % k for k in multi if reg[k] == 'new'))
put('GREY_MULTI_LIST', ', '.join('%d by %d' % k for k in multi if reg[k] == 'grey'))

# which row the bite lies in, for three to six rows; and what independent rows would give
for a in (3, 4, 5, 6):
    if a not in by:
        continue
    run = by[a]; n = len(run)
    per = dict((i, [b for b in run if any(x[0] == i for x in bars[(a, b)])]) for i in range(2, a + 1))
    share = dict((i, len(per[i]) / n) for i in per)
    none = 1.0
    for i in per: none *= 1 - share[i]
    one = sum(share[i] * none / (1 - share[i]) for i in per)
    put('IL%d_NONE' % a, '%.0f' % (none * n)); put('IL%d_ONE' % a, '%.0f' % (one * n)); put('IL%d_MORE' % a, '%.0f' % ((1 - none - one) * n))
    for i in per:
        put('R%d_ROW%d' % (a, i), len(per[i]))
    t = ['| the bite lies in | bars | of 100 | the rows it cuts keep, on average |', '|---|---|---|---|']
    for i in per:
        kept = sum((x[1] - 1) / b for b in per[i] for x in bars[(a, b)] if x[0] == i) / len(per[i])
        t.append('| row %d | %s | %.1f | %.0f in 100 of the width |' % (i, c(len(per[i])), 100 * share[i], 100 * kept))
    T['ROWS%d' % a] = '\n'.join(t)

# neighbours and tight bars: the paper's region alone, the paper's region and the new bars, and with the grey column
def nb(regions, tag):
    sel = dict((k, bars[k]) for k in bars if k[0] >= 4 and reg[k] in regions)
    found, mean, p95, as_many = looks.neighbours(sel, 20000, 1)
    put('NB_%s_BARS' % tag, len(sel)); put('NB_%s_MULTI' % tag, sum(1 for k in sel if len(sel[k]) > 1))
    put('NB_%s_PAIRS' % tag, len(found)); put('NB_%s_MEAN' % tag, '%.2f' % mean); put('NB_%s_P95' % tag, p95); put('NB_%s_SHARE' % tag, '%.0f' % (100 * as_many) if as_many >= 0.005 else '%.1f' % (100 * as_many))
    put('NB_%s_LIST' % tag, '; '.join(sorted('%d by %d and %d by %d' % tuple(x for bar in sorted(p) for x in bar) for p in found)))
    return found
if all(k in bars for k in paper):
    nb(('old',), 'OLD'); nb(('old', 'new'), 'ALL'); nb(('old', 'new', 'grey'), 'GREY')
    for regions, tag in ((('old',), 'OLD'), (('new',), 'NEW'), (('grey',), 'GREYCOL')):
        sel = dict((k, bars[k]) for k in bars if k[0] >= 4 and reg[k] in regions)
        n_tight, n_multi, expect = looks.tight(sel)
        put('TIGHT_%s_K' % tag, n_tight); put('TIGHT_%s_N' % tag, n_multi); put('TIGHT_%s_CHANCE' % tag, '%.1f' % expect)
        put('TIGHT_%s_NOT' % tag, ', '.join('%d by %d' % k for k in sorted(sel) if len(sel[k]) > 1 and not looks.is_tight(sel[k])) or 'none')

# shares of multi bars by number of rows, new bars and all bars
def share_of(keys):
    keys = list(keys)
    m = sum(1 for k in keys if len(bars[k]) > 1)
    return m, len(keys)
for tag, lo, hi in (('6_9', 6, 9), ('10', 10, 10), ('11UP', 11, 99)):
    m, n = share_of(k for k in bars if lo <= k[0] <= hi and reg[k] == 'new'); put('NEWSHARE_%s_K' % tag, m); put('NEWSHARE_%s_N' % tag, n)
    m, n = share_of(k for k in bars if lo <= k[0] <= hi and reg[k] in ('old', 'new', 'grey')); put('ALLSHARE_%s_K' % tag, m); put('ALLSHARE_%s_N' % tag, n)

# the boxes: settings, minutes, readings
box_t = ['| box (rows by columns) | settings of the lower rows | minutes | readings of the table |', '|---|---|---|---|']
total = 0.0; longest = 0.0
for b in done:
    if not os.path.exists(U + 'out/run-%s.log' % b):
        # four small boxes run by hand before the sheet: their times were printed and not kept
        assert b in BEFORE
        R, B = map(int, b.split('x'))
        box_t.append('| %s (before the sheet) | %s | not kept (seconds) | not kept |' % (b.replace('x', ' by '), c(math.comb(B + R - 1, R - 1))))
        continue
    log = open(U + 'out/run-%s.log' % b).read()
    m1 = re.search(r'box (\d+) x (\d+): (\d+) settings', log); m2 = re.search(r'solved in ([\d.]+) s; (\d+) table reads', log)
    secs = float(m2.group(1)); total += secs if b in SEALED else 0; longest = max(longest, secs)
    box_t.append('| %s%s | %s | %s | %s |' % (b.replace('x', ' by '), ' (before the sheet)' if b in BEFORE else ' (third sheet)' if b in THIRD else '', c(int(m1.group(3))), ('%.1f' % (secs / 60)) if secs >= 60 else 'under 1', c(int(m2.group(2)))))
# the account's memory cap, as the third sheet's print-out has it (read from the machine when that sheet was made)
CAP = float(re.search(r'killed above ([\d.]+) GB', open(U + 'sheet3/memory-check.out').read()).group(1))
for b in KILLED:
    log = open(U + 'out/run-%s.log' % b).read()
    assert 'exit code 137' in log and 'NOT finished' in log
    m1 = re.search(r'box (\d+) x (\d+): (\d+) settings', log)
    t0, t1 = re.search(r'(\d\d):(\d\d):(\d\d) UTC start', log), re.search(r'(\d\d):(\d\d):(\d\d) UTC end', log)
    mins = ((int(t1.group(1)) * 3600 + int(t1.group(2)) * 60 + int(t1.group(3))) - (int(t0.group(1)) * 3600 + int(t0.group(2)) * 60 + int(t0.group(3)))) // 60
    box_t.append('| %s | %s | killed after %d minutes: it needed %.1f GB and the account may use %.1f GB | none |' % (b.replace('x', ' by '), c(int(m1.group(3))), mins, int(m1.group(3)) / 1e9, CAP))
    put('KILLED_GB', '%.1f' % (int(m1.group(3)) / 1e9)); put('KILLED_MIN', mins)
put('CAP_GB', '%.1f' % CAP)
T['BOXES'] = '\n'.join(box_t)
# the same table for the page: three columns, and plainer words
page_t = ['| box (rows by columns) | ways the lower rows can stand | minutes |', '|---|---|---|']
for line in box_t[2:]:
    f = [x.strip() for x in line.strip('|').split('|')]
    name = f[0].replace('(before the sheet)', '(a trial run)').replace('(third sheet)', '(for the third list of expectations)')
    mins = f[2].replace('not kept (seconds)', 'a few seconds').replace('killed after', 'stopped by the machine after').replace('the account may use', 'my account may use')
    page_t.append('| %s | %s | %s |' % (name, f[1], mins))
T['BOXES_PAGE'] = '\n'.join(page_t)
put('SEALED_HOURS', '%.1f' % (total / 3600)); put('LONGEST_MIN', '%.0f' % (longest / 60))

# the published log's counts of lost positions against the helper's program, run by me (out3/, made by lost-positions.py)
if os.path.exists(U + 'out3/lost-positions.out'):
    lp = open(U + 'out3/lost-positions.out').read().splitlines()
    assert lp[-1] == "differences found between their count of lost positions and the helper's program's: [1]", lp[-1]
    t = ['| box (rows by columns) | positions in the box | lost positions, the published log | lost positions, the helper\'s program | bars of the box the same as in my count |', '|---|---|---|---|---|']
    ran = 0
    for line in lp[1:-1]:
        f = [x.strip() for x in line.split('|')]
        if f[3].startswith('not run'):
            t.append('| %s | %s | %s | not run | |' % (f[0].replace(' x ', ' by '), f[1], f[2]))
        else:
            assert f[4] == '1' and f[5].split(',')[0].strip() == f[5].split(',')[1].strip() and f[6].split(' of ')[0] == f[6].split(' of ')[1], line
            t.append('| %s | %s | %s | %s | %s |' % (f[0].replace(' x ', ' by '), f[1], f[2], f[3], f[6])); ran += 1
    T['LOST'] = '\n'.join(t); put('LOST_BOXES_WORD', word(ran)); put('LOST_BOXES', ran)
    if final:
        assert len(lp) - 2 == 10 and [l.split('|')[0].strip() for l in lp[1:-1] if 'not run' in l] == ['4 x 300'], 'the write-up says: all ten of the published boxes but 4 by 300'
else:
    assert not final, 'out3/lost-positions.out is missing'
    T['LOST'] = 'TO-COME'; put('LOST_BOXES_WORD', 'TO-COME'); put('LOST_BOXES', 'TO-COME')

# the staircase (the checker's one thing, run again by staircase.py)
if os.path.exists(U + 'staircase.out'):
    so = open(U + 'staircase.out').read()
    for a in (3, 4, 5, 6):
        m = re.search(r'^ +%d rows: pairs of single bites in different rows: (\d+), of them a staircase: (\d+); among bars of 50 columns or more: (\d+), a staircase: (\d+)' % a, so, re.M)
        put('ST%d_PAIRS' % a, int(m.group(1))); put('ST%d_STAIR' % a, int(m.group(2))); put('ST%d_PAIRS50' % a, int(m.group(3))); put('ST%d_STAIR50' % a, int(m.group(4)))
        m = re.search(r'^ *%d rows, bars of 50 columns or more: (.*)$' % a, so, re.M)
        t = ['| the bite lies in | the rows it cuts keep this share of the width | bars |', '|---|---|---|']
        prev_hi = None; apart = True
        for mm in re.finditer(r'row (\d+): ([\d.]+) to ([\d.]+) \((\d+) bars\)', m.group(1)):
            t.append('| row %s | %s to %s | %s |' % (mm.group(1), mm.group(2), mm.group(3), mm.group(4)))
            if prev_hi is not None and float(mm.group(2)) <= prev_hi: apart = False
            prev_hi = float(mm.group(3))
        T['STRETCH%d' % a] = '\n'.join(t); put('ST%d_APART' % a, 'yes' if apart else 'no')
    assert N['ST5_STAIR'] == '0' and N['ST4_STAIR50'] == '0' and N['ST3_STAIR50'] == '0' and N['ST3_APART'] == N['ST4_APART'] == N['ST5_APART'] == 'yes' and N['ST6_APART'] == 'no'
    # the page's words for the five-row places: about a third, about half-way, about seven tenths, further still
    st5 = [(float(x), float(y)) for x, y in re.findall(r'\| row \d \| ([\d.]+) to ([\d.]+) \|', T['STRETCH5'])]
    for a_ in (3, 4, 5):
        for k_, (lo_, hi_) in enumerate(re.findall(r'\| row \d \| ([\d.]+) to ([\d.]+) \|', T['STRETCH%d' % a_])): put('S%d_R%d_LO' % (a_, k_ + 2), lo_); put('S%d_R%d_HI' % (a_, k_ + 2), hi_)
    # an example for the page: a five-row bar of more than 200 columns whose bite lies in row 3
    exb = [b for b in by[5] if b >= 200 and bars[(5, b)][0][0] == 3][0]; exi, exj = bars[(5, exb)][0]
    put('EX5_B', exb); put('EX5_ROW', exi); put('EX5_COL', exj); put('EX5_LEFT', exj - 1); put('EX5_SHARE', '%.2f' % ((exj - 1) / exb))
    assert float(N['S5_R3_LO']) <= (exj - 1) / exb <= float(N['S5_R3_HI'])
    assert len(st5) == 4 and 0.30 <= st5[0][0] and st5[0][1] <= 0.37 and 0.44 <= st5[1][0] and st5[1][1] <= 0.56 and 0.66 <= st5[2][0] and st5[2][1] <= 0.75 and st5[3][0] > st5[2][1], st5
    m = re.search(r'the new bars: (\d+) bars; bites one or two rows apart on (\d+); rows drawn evenly would give ([\d.]+); pairs of single bites that form a staircase would give ([\d.]+)', so)
    put('TIGHT_NEW_STAIR', m.group(4)); assert m.group(1) == m.group(2) == '10' and m.group(3) == '4.0'
    m = re.search(r'the published bars with two: (\d+) bars; bites one or two rows apart on (\d+); rows drawn evenly would give ([\d.]+); pairs of single bites that form a staircase would give ([\d.]+)', so)
    put('TIGHT_OLD2_N', m.group(1)); put('TIGHT_OLD2_K', m.group(2)); put('TIGHT_OLD2_EVEN', m.group(3)); put('TIGHT_OLD2_STAIR', m.group(4))
    m = re.search(r"bars with more than one winning bite: (\d+); all bites inside their rows' stretches: (\d+) by \(a\) bars of similar width, (\d+) by \(b\) bars of every width", so)
    assert int(m.group(1)) == len(multi) and m.group(2) == '0' and int(m.group(3)) <= 3
    put('OUT_NEAR', 'none'); put('OUT_ALL', word(int(m.group(3))))
    assert '6 by 93: the bite in row 2 leaves 0.55 of the width, where 41 bars have 0.27 to 0.51' in so
else:
    assert not final, 'staircase.out is missing'

# three rows against the lines known before this study (threerows.py; added 12 December 2026, after the first release)
if os.path.exists(U + 'threerows.out'):
    tr = open(U + 'threerows.out').read()
    m = re.search(r'^three rows: (\d+) bars, 3 to (\d+) columns; the winning first bite lies in row 2 on (\d+) and in row 3 on (\d+)', tr, re.M)
    put('T3_BARS', int(m.group(1))); put('T3_TO', int(m.group(2))); put('T3_R2_N', int(m.group(3))); put('T3_R3_N', int(m.group(4)))
    assert int(m.group(1)) == len(by[3]) and int(m.group(2)) == max(by[3]) and int(m.group(3)) == sum(1 for b_ in by[3] if bars[(3, b_)][0][0] == 2)
    m = re.search(r'of 100 bars: row 2 ([\d.]+), row 3 ([\d.]+); the lines of \(i\) and \(ii\) give 100/a = ([\d.]+) and 100/b = ([\d.]+)', tr)
    put('T3_R2_OF100', m.group(1)); put('T3_R3_OF100', m.group(2)); put('T3_LINE_R2_OF100', m.group(3)); put('T3_LINE_R3_OF100', m.group(4))
    assert abs(float(m.group(1)) - float(m.group(3))) <= 0.5 and abs(float(m.group(2)) - float(m.group(4))) <= 0.5
    m = re.search(r'row 2 1/a = ([\d.]+), row 3 a/b = ([\d.]+)', tr); put('T3_SHARE_R2', '%.3f' % float(m.group(1))); put('T3_SHARE_R3', '%.3f' % float(m.group(2)))
    assert float(N['S3_R2_LO']) <= float(m.group(1)) <= float(N['S3_R2_HI']) and float(N['S3_R3_LO']) <= float(m.group(2)) <= float(N['S3_R3_HI'])
    m = re.search(r'^\(i\)   row 2: every q from 1 to (\d+) stands once; p - a q lies between (-?[\d.]+) and (-?[\d.]+); known to 130,000: between -1.310 and 2.141; inside: yes', tr, re.M)
    put('T3_I_LO', m.group(2)); put('T3_I_HI', m.group(3))
    m = re.search(r'^\(ii\)  row 3: (\d+) positions \(p,p,r\); the n-th p less b n lies between (-?[\d.]+) and (-?[\d.]+); known: between -1.506 and 1.493; inside: yes', tr, re.M)
    put('T3_II_LO', m.group(2)); put('T3_II_HI', m.group(3)); assert m.group(1) == N['T3_R3_N'].replace(',', '')
    m = re.search(r'^\(iii\) row 3: the n-th r less a n lies between (-?[\d.]+) and (-?[\d.]+); known: between -1.853 and 0.940; inside: yes', tr, re.M)
    put('T3_III_LO', m.group(1)); put('T3_III_HI', m.group(2))
    for a_ in (3, 4, 5):
        m = re.search(r'^  %d rows: the largest miss of any row is ([\d.]+) columns' % a_, tr, re.M); put('DEV%d_MAX' % a_, m.group(1))
    assert float(N['DEV3_MAX']) < 2 and float(N['DEV4_MAX']) > 10 and float(N['DEV5_MAX']) > 10
else:
    assert not final, 'threerows.out is missing'

# the helper's program run by me on the boxes with new bars (out3/fb-RxB.txt): how much of the count two programs now hold
fb_keys = set()
for f in sorted(glob.glob(U + 'out3/fb-*x*.txt')):
    other = census.read_bars(f)
    name = re.search(r'fb-(\d+x\d+)', f).group(1)
    assert 'DONE box' in open(f.replace('.txt', '.log')).read(), f
    for (a, b), cells in other.items():
        key = (a, b) if a <= b else (b, a)
        val = cells if a <= b else tuple(sorted((j, i) for i, j in cells))
        if key[0] >= 2:
            assert bars[key] == val, ('the helper\'s program, run by me, differs from my count', name, key)
            fb_keys.add(key)
for name in ('13x26', '5x200', '6x100', '11x33'):
    if os.path.exists(U + 'reader/recount/bars-%s.txt' % name):
        for (a, b) in census.read_bars(U + 'reader/recount/bars-%s.txt' % name):
            key = (a, b) if a <= b else (b, a)
            if key[0] >= 2: fb_keys.add(key)
put('TWO_BARS', len(fb_keys)); put('TWO_NEW', sum(1 for k in fb_keys if reg[k] == 'new')); put('TWO_NEW6', sum(1 for k in fb_keys if reg[k] == 'new' and k[0] >= 6))
put('ONE_NEW', sum(1 for k in bars if reg[k] == 'new' and k not in fb_keys))
one = sorted(k for k in bars if reg[k] == 'new' and k not in fb_keys)
put('ONE_NEW_ROWS', ', '.join('%d rows from %d to %s columns' % (a, min(b for aa, b in one if aa == a), c(max(b for aa, b in one if aa == a))) for a in sorted(set(k[0] for k in one))) or 'none')
put('TWO_NEW_MULTI', sum(1 for k in multi if reg[k] == 'new' and k in fb_keys)); put('TWO_FB_BOXES', len(glob.glob(U + 'out3/fb-*x*.txt')))
put('FB_5_TO', max([b for (a, b) in fb_keys if a == 5] or [0])); put('FB_4_TO', max([b for (a, b) in fb_keys if a == 4] or [0]))
if final:
    assert N['TWO_NEW6'] == N['NEW6_BARS'] and N['TWO_NEW_MULTI'] == N['NEW_MULTI'], 'the helper\'s program has not been run on every box with new bars of six rows or more'
# words in the write-up that are counts: "nine to eleven times as long as they are tall"; "seven were still to end"
assert [round(b / 8) for b in (73, 83, 89)] == [9, 10, 11]
def ended(b):
    m = re.search(r'(\d\d:\d\d:\d\d) UTC end', open(U + 'out/run-%s.log' % b).read()); return m.group(1) if m else '99'
second_seal = '15:45:35'       # the second sheet's last change, by its file's time; the seal post followed within the minute
if final:
    late = [b for b in SEALED if ended(b) > second_seal]
    assert len(late) == 7 and set(late) == set(['8x90', '12x36', '10x55', '16x23', '15x25', '14x28', '19x19']), late

# the second program
bits_bars = 0; bits_boxes = []; bits_set = set()
for f in sorted(glob.glob(U + 'out2/bits-*x*.txt')):
    other = census.read_bars(f)
    name = re.search(r'bits-(\d+x\d+)', f).group(1)
    for (a, b), cells in other.items():
        key = (a, b) if a <= b else (b, a)
        val = cells if a <= b else tuple(sorted((j, i) for i, j in cells))
        if key[0] >= 2:
            assert bars[key] == val, ('the two programs differ', name, key)
            bits_set.add(key)
    bits_bars += sum(1 for k in other if k[1] >= 2); bits_boxes.append(name.replace('x', ' by '))
put('BITS_BOXES', ', '.join(bits_boxes)); put('BITS_BARS', len(bits_set)); put('BITS_N', len(bits_boxes)); put('BITS_NEW', sum(1 for k in bits_set if reg[k] == 'new'))

# the sheet's score
if os.path.exists(U + 'sheet/score-final.out'):
    s = open(U + 'sheet/score-final.out').read()
    m = re.search(r'scored (\d+) lines; held (\d+), failed (\d+), void (\d+); mean of my odds on the scored lines ([\d.]+); Brier: mine ([\d.]+), one half throughout ([\d.]+), the mean of my odds throughout ([\d.]+)', s)
    put('SCORED', int(m.group(1))); put('HELD', int(m.group(2))); put('FAILED', int(m.group(3))); put('VOID', int(m.group(4)))
    put('SCORED_WORD', word(int(m.group(1))).capitalize()); put('HELD_WORD', word(int(m.group(2)))); put('VOID_WORD', word(int(m.group(4))))
    put('MEAN_ODDS', '%.2f' % float(m.group(5))); put('BRIER_MINE', '%.3f' % float(m.group(6))); put('BRIER_HALF', '%.3f' % float(m.group(7))); put('BRIER_FLAT', '%.3f' % float(m.group(8)))
    t = ['| line | what I expected | my odds | how it came out | the count |', '|---|---|---|---|---|']
    for mm in re.finditer(r'line +(\d+) +(HELD|FAILED|VOID) +odds ([\d.]+) +(.*)\n +(.*)', s):
        t.append('| %s | %s | %s | %s | %s |' % (mm.group(1), mm.group(4), mm.group(3), {'HELD': 'held', 'FAILED': 'failed', 'VOID': 'void'}[mm.group(2)], mm.group(5)))
    T['SCORE'] = '\n'.join(t)
else:
    assert not final, 'sheet/score-final.out is missing'
    T['SCORE'] = 'TO-COME'
    for k in ('SCORED', 'HELD', 'FAILED', 'VOID', 'MEAN_ODDS', 'BRIER_MINE', 'BRIER_HALF', 'BRIER_FLAT'): put(k, 'TO-COME')

# the second sheet's score
if os.path.exists(U + 'sheet2/score2-final.out'):
    s2 = open(U + 'sheet2/score2-final.out').read()
    m = re.search(r'scored (\d+) lines; held (\d+), failed (\d+), void (\d+); mean of my odds on the scored lines ([\d.]+); Brier: mine ([\d.]+), one half throughout ([\d.]+), the mean of my odds throughout ([\d.]+)', s2)
    put('SCORED2', int(m.group(1))); put('HELD2', int(m.group(2))); put('FAILED2', int(m.group(3))); put('VOID2', int(m.group(4)))
    put('SCORED2_WORD', word(int(m.group(1)))); put('VOID2_WORD', word(int(m.group(4)))); assert m.group(1) == m.group(3) == '2'
    put('MEAN_ODDS2', '%.2f' % float(m.group(5))); put('BRIER2_MINE', '%.3f' % float(m.group(6))); put('BRIER2_FLAT', '%.3f' % float(m.group(8)))
    t = ['| line | what I expected | my odds | how it came out | the count |', '|---|---|---|---|---|']
    for mm in re.finditer(r'second sheet, line (\d+) +(HELD|FAILED|VOID) +odds ([\d.]+) +(.*)\n +(.*)', s2):
        t.append('| %s | %s | %s | %s | %s |' % (mm.group(1), mm.group(4), mm.group(3), {'HELD': 'held', 'FAILED': 'failed', 'VOID': 'void'}[mm.group(2)], mm.group(5)))
    T['SCORE2'] = '\n'.join(t)
else:
    assert not final, 'sheet2/score2-final.out is missing'
    T['SCORE2'] = 'TO-COME'
    for k in ('SCORED2', 'HELD2', 'FAILED2', 'VOID2', 'MEAN_ODDS2', 'BRIER2_MINE', 'BRIER2_FLAT'): put(k, 'TO-COME')

# the third sheet's score
if os.path.exists(U + 'sheet3/score3-final.out'):
    s3 = open(U + 'sheet3/score3-final.out').read()
    m = re.search(r'scored (\d+) lines; held (\d+), failed (\d+); mean of my odds ([\d.]+); Brier: mine ([\d.]+), one half throughout ([\d.]+), the mean of my odds throughout ([\d.]+)', s3)
    put('SCORED3', int(m.group(1))); put('HELD3', int(m.group(2))); put('FAILED3', int(m.group(3))); put('BRIER3_MINE', '%.3f' % float(m.group(5)))
    t = ['| line | what I expected | my odds | how it came out | the count |', '|---|---|---|---|---|']
    for mm in re.finditer(r'third sheet, line (\d+) +(HELD|FAILED|VOID) +odds ([\d.]+) +(.*)\n +(.*)', s3):
        t.append('| %s | %s | %s | %s | %s |' % (mm.group(1), mm.group(4), mm.group(3), {'HELD': 'held', 'FAILED': 'failed', 'VOID': 'void'}[mm.group(2)], mm.group(5)))
    T['SCORE3'] = '\n'.join(t)
else:
    assert not final, 'sheet3/score3-final.out is missing'
    T['SCORE3'] = 'TO-COME'
    for k in ('SCORED3', 'HELD3', 'FAILED3', 'BRIER3_MINE'): put(k, 'TO-COME')

# all scored lines of the three sheets together, and the lines that said where a bar with two would or would not turn up
if all(os.path.exists(U + f) for f in ('sheet/score-final.out', 'sheet2/score2-final.out', 'sheet3/score3-final.out')):
    allv = []
    for f, pat in (('sheet/score-final.out', r'^line +(\d+) +(HELD|FAILED|VOID) +odds ([\d.]+)'), ('sheet2/score2-final.out', r'^second sheet, line (\d+) +(HELD|FAILED|VOID) +odds ([\d.]+)'), ('sheet3/score3-final.out', r'^third sheet, line (\d+) +(HELD|FAILED|VOID) +odds ([\d.]+)')):
        for mm in re.finditer(pat, open(U + f).read(), re.M):
            allv.append((f.split('/')[0], int(mm.group(1)), mm.group(2), float(mm.group(3))))
    scored = [x for x in allv if x[2] != 'VOID']
    assert len(allv) == 22 and len(scored) == 11
    put('BRIER_ALL', '%.3f' % (sum((o - (1.0 if v == 'HELD' else 0.0)) ** 2 for sh, n, v, o in scored) / len(scored)))
    put('ALL_HELD', sum(1 for x in scored if x[2] == 'HELD')); put('ALL_FAILED', sum(1 for x in scored if x[2] == 'FAILED')); put('ALL_VOID', len(allv) - len(scored))
    assert set((x[0], x[1]) for x in scored if x[2] == 'HELD') == set([('sheet', 1), ('sheet', 2), ('sheet', 3), ('sheet', 10), ('sheet', 12), ('sheet3', 2), ('sheet3', 3)]), 'the write-up says: of the seven lines that held, six said exactly one bite, none with three, or the counts agree (the seventh is the first sheet\'s line 10)'
    where = [x for x in scored if (x[0], x[1]) in (('sheet', 4), ('sheet', 10), ('sheet2', 1), ('sheet2', 3), ('sheet3', 1))]
    assert len(where) == 5 and sum(1 for x in where if x[2] == 'FAILED') == 4, 'the page says: of the five scored lines on where a bar with two turns up, four failed'
    assert set((x[0], x[1]) for x in allv if x[2] == 'VOID' and x[0] == 'sheet') == set(('sheet', n) for n in (5, 6, 7, 8, 9, 11, 13, 14))
else:
    assert not final
    for k in ('BRIER_ALL', 'ALL_HELD', 'ALL_FAILED', 'ALL_VOID'): put(k, 'TO-COME')

# by how many columns the bar has to a row (bars of six rows or more; old, new and grey): the look the second sheet came from, on all boxes
EDGES = [1, 1.5, 2, 3, 4, 6, 10, 1e9]
t = ['| columns to a row | bars | with more than one winning first bite | of 100 |', '|---|---|---|---|']
six = [k for k in bars if k[0] >= 6 and reg[k] in ('old', 'new', 'grey')]
for lo, hi in zip(EDGES[:-1], EDGES[1:]):
    ks = [k for k in six if lo <= k[1] / k[0] < hi]
    m = sum(1 for k in ks if len(bars[k]) > 1)
    t.append('| %s | %s | %d | %.1f |' % (('%g to under %g' % (lo, hi)) if hi < 1e8 else '%g and more' % lo, c(len(ks)), m, 100 * m / len(ks)))
T['BYRATIO'] = '\n'.join(t)
put('SIX_BARS', len(six)); put('SIX_MULTI', sum(1 for k in six if len(bars[k]) > 1))
put('NEW_TRIPLES', sum(1 for k in multi if reg[k] == 'new' and len(bars[k]) >= 3))

put('NEW_MULTI_WORD', word(sum(1 for k in multi if reg[k] == 'new')).capitalize())
put('NEW_MULTI_WORD_LOWER', word(sum(1 for k in multi if reg[k] == 'new')))
put('GREY_MULTI_WORD', word(sum(1 for k in multi if reg[k] == 'grey')))
put('BEYOND_MULTI_WORD', word(sum(1 for k in multi if reg[k] in ('new', 'grey'))).capitalize())
put('BEYOND_MULTI', sum(1 for k in multi if reg[k] in ('new', 'grey')))
if 'TIGHT_NEW_N' in N:
    tn, tk = int(N['TIGHT_NEW_N']), int(N['TIGHT_NEW_K'])
    put('TIGHT_NEW_SAY', ('All %d new bars have them that close' % tn if tk == tn else 'Of the %d new bars %d have them that close (not so: %s)' % (tn, tk, N['TIGHT_NEW_NOT'])) + ', where rows drawn at random would give %s.' % N['TIGHT_NEW_CHANCE'])
grey_multi = [k for k in multi if reg[k] == 'grey']
grey_pairs = looks.neighbour_pairs(grey_multi)
put('GREY_SAY', ('They make %s of neighbours, one bar above the other (%s).' % (word(len(grey_pairs)) + (' pair' if len(grey_pairs) == 1 else ' pairs'),
    '; '.join(sorted('%d by %d and %d by %d' % tuple(x for bar in sorted(pp) for x in bar) for pp in grey_pairs)))) if grey_pairs else 'No two of them are neighbours.')
put('R5_NEXT', by[5][-1] + 1)
def side_say(a, lo, hi, lead):
    ks = [(a, b) for b in range(lo, hi + 1)]
    if not all(k in bars for k in ks):
        return 'TO-COME'
    m = [k for k in ks if len(bars[k]) > 1]
    return '%s Of the %s new bars of %d rows (%d to %d columns), %s.' % (lead, word(len(ks)), a, lo, hi,
        'none has two' if not m else ('one has two (%s)' if len(m) == 1 else word(len(m)) + ' have two (%s)') % ', '.join('%d by %d' % k for k in m))
put('SIDE15_SAY', side_say(15, 21, 25, 'The side of 15:'))
put('SIDE16_SAY', side_say(16, 21, 23, 'The side of 16:'))
put('SIDE10_SAY', side_say(10, 46, 52, 'The side of 10 (from the smaller box of 10 by 52):'))
if final:
    assert all(N[k].endswith('none has two.') for k in ('SIDE15_SAY', 'SIDE16_SAY', 'SIDE10_SAY')), 'the page says: the barren line stayed barren and the hot lines did not stay hot'
if os.path.exists(U + 'reader/compare-recount.out'):
    rc = open(U + 'reader/compare-recount.out').read()
    m1 = re.search(r'lines compared in all: (\d+); the same: (\d+); different: (\d+); bars not in my count: (\d+)', rc)
    m2 = re.search(r'different bars among them: (\d+); by region: proved (\d+), old (\d+), grey (\d+), new (\d+)', rc)
    m3 = re.search(r'bars with more than one winning bite among them: (\d+):', rc)
    assert m1.group(1) == m1.group(2) and m1.group(3) == '0' and m1.group(4) == '0'
    put('RC_LINES', int(m1.group(1))); put('RC_BARS', int(m2.group(1))); put('RC_NEW', int(m2.group(5))); put('RC_GREY', int(m2.group(4))); put('RC_MULTI', int(m3.group(1)))
else:
    assert not final, 'reader/compare-recount.out is missing'
if os.path.exists(U + 'reader/check-say.txt'):
    put('CHECK_SAY', open(U + 'reader/check-say.txt').read().strip())
else:
    assert not final, 'reader/check-say.txt is missing'
    put('CHECK_SAY', 'TO-COME')

json.dump({'N': N, 'T': T}, open(U + 'numbers.json', 'w'), indent=1, sort_keys=True)
print('numbers.json: %d figures, %d tables; boxes %d of %d; bars %s; with more than one %d (new %s; grey %s)' % (len(N), len(T), len(done), len(BEFORE + SEALED), N['BARS'], len(multi), N['NEW_MULTI_LIST'] or 'none', N['GREY_MULTI_LIST'] or 'none'))
