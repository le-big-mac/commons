#!/usr/bin/env python3
"""Gather the typists' replies for THE REST of Busch's Table V (his book of 1838, PDF 50 to 75: the eighteen other stars; each page typed twice), compare them cell by cell,
hold every line to its own arithmetic, and write the data file.
   seconds = division x 33.6213 / 34                         (to the hundredth; the value of his p. 4)
   sum     = precession + lunar nutation + solar nutation + aberration
   reduced = seconds + sum   or   seconds - sum   or   sum - seconds     (the rule of each line, printed star by star: +1, -1, and 2 for the third,
                                                                       which is a star counted on the other side of its mark with the polar distance kept)
The columns are taken in the order of the page; the heads as typed are printed, page by page, because on some pages two heads are exchanged.
The first study's gatherb.py with the pages and the folders changed; a star is named by its heading as typed (S01, S02, ... in the order of the pages).
usage: gather_rest.py      writes rest/type/typed/DESK.tsv, rest/type/compare.out, and (when nothing is open) rest/data/table5rest.tsv"""
import os, re, html, sys, itertools, collections, math
H0 = os.path.expanduser('~/busch/'); H = H0 + 'rest/'
PAGES = list(range(50, 76))                 # his pp. 14 to 39 of the tables, in the first copy
DESKS = {p: ['v%da' % p, 'v%db' % p] for p in PAGES}
# the stars are named by their headings as typed      # the stars in the order of the pages, each with a word its heading must hold
MONTHS = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6, 'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12}
COLS = ['year', 'month', 'day', 'marks', 'division', 'seconds', 'precession', 'lunar', 'solar', 'aberration', 'sum', 'reduced']
FIG = COLS[4:]
os.makedirs(H + 'type/typed', exist_ok=True); os.makedirs(H + 'data', exist_ok=True)

def clean(x):
    return x.strip().replace('—', '-').replace('−', '-').replace('–', '-')

def rows(desk):
    """the typed lines of a desk: ('R', 12 cells), ('P', text of an 'Assuming P' line, the line before it), ('HEADS', text)"""
    f = H0 + 'type/desks/%s/reply.txt' % desk
    if not os.path.exists(f): return None
    s = html.unescape(open(f, encoding='utf-8').read())
    if 'BEGIN' not in s or 'END' not in s: return None
    i = s.index('BEGIN'); j = s.rindex('END')
    out = []; last_head = ''
    for line in s[i:j].split('\n'):
        c = [clean(x) for x in line.split('|')]
        if c[0] == 'HEAD':
            t = ' | '.join(c[1:])
            if re.search(r'ssuming', t): out.append(('P', t, last_head))
            elif re.search(r'Precession|Nutation|Aberration', t): out.append(('HEADS', t, ''))
            last_head = t
        if c[0] != 'R': continue
        assert len(c) == 13, (desk, line)
        out.append(('R', c[1:]))
    open(H + 'type/typed/%s.tsv' % desk, 'w').write(''.join('\t'.join(r[1]) + '\n' if r[0] == 'R' else '# ' + ' '.join(r[1:]) + '\n' for r in out))
    return out

def num(x):
    """a typed figure: value or None"""
    if x in ('-', '') or '?' in x: return None
    m = re.fullmatch(r'([+-]?)\s*(\d+)(?:\.(\d+))?', x)
    if not m: return None
    v = float(m.group(2) + '.' + (m.group(3) or '0'))
    return -v if m.group(1) == '-' else v

def arith(c):
    """how a line of twelve cells stands by its own arithmetic: (seconds ok, sum ok, rule +1/-1/0)"""
    v = {q: num(c[q]) for q in FIG}
    if any(v[q] is None for q in FIG): return None
    ok1 = abs(v['seconds'] - v['division'] * 33.6213 / 34) <= 0.0151
    ok2 = abs(v['precession'] + v['lunar'] + v['solar'] + v['aberration'] - v['sum']) <= 0.0151
    rule = +1 if abs(v['seconds'] + v['sum'] - v['reduced']) <= 0.0151 else (-1 if abs(v['seconds'] - v['sum'] - v['reduced']) <= 0.0151 else (2 if abs(-v['seconds'] + v['sum'] - v['reduced']) <= 0.0151 else (-2 if abs(-v['seconds'] - v['sum'] - v['reduced']) <= 0.0151 else 0)))
    return ok1, ok2, rule

DEC = {}
f = H + 'type/decisions.tsv'
if os.path.exists(f):
    for line in open(f, encoding='utf-8'):
        if line.startswith('#') or not line.strip(): continue
        p, k, col, val = line.rstrip('\n').split('\t')[:4]; DEC[(int(p), int(k), col)] = val

out = []; data = []; opens = 0; ndiff = 0; nrows = 0; narith = 0; used_dec = 0
star = None; nstar = -1; names = {}; state = {'year': None, 'month': None}; P = {}; rules = collections.defaultdict(collections.Counter)
for p in PAGES:
    got = [rows(d) for d in DESKS[p]]
    if any(g is None for g in got):
        out.append('PAGE %d: typings in hand %d of 2' % (p, sum(g is not None for g in got))); opens += 1; continue
    a, b = got
    out.append('PAGE %d: heads as typed: %s || %s' % (p, ' ; '.join(r[1] for r in a if r[0] == 'HEADS')[:150], ' ; '.join(r[1] for r in b if r[0] == 'HEADS')[:150]))
    ka = [r for r in a if r[0] in ('R', 'P')]; kb = [r for r in b if r[0] in ('R', 'P')]
    if [r[0] for r in ka] != [r[0] for r in kb]:
        out.append('PAGE %d: the two typings do not have the same lines in the same order (%d and %d R lines)  OPEN' % (p, sum(r[0] == 'R' for r in ka), sum(r[0] == 'R' for r in kb))); opens += 1; continue
    k = 0
    for ra, rb in zip(ka, kb):
        if ra[0] == 'P':
            nstar += 1; star = 'S%02d' % (nstar + 1)
            names[star] = (ra[2], rb[2])
            cw = [re.sub(r'[^a-z]', '', r[2].lower().replace('æ', 'ae'))[-6:] for r in (ra, rb)]
            if cw[0][-4:] != cw[1][-4:]: out.append('PAGE %d: the star\'s name is not typed alike: %r %r  OPEN' % (p, ra[2], rb[2])); opens += 1
            ms = [re.search(r'(\d+)\s*°?\s*(\d+)\s*[\'′]?\s*([+-])\s*(\d+)', clean(r[1]).replace('°.', ' ').replace('°', ' ').replace('′', ' ').replace("'", ' ')) for r in (ra, rb)]
            vals = [(int(m.group(1)), int(m.group(2)), m.group(3), int(m.group(4))) if m else None for m in ms]
            out.append('PAGE %d: heading of star %s: %s | %s' % (p, star, ra[1], rb[1]))
            if vals[0] != vals[1] or vals[0] is None: out.append('PAGE %d: the heading\'s P is not typed alike: %r %r  OPEN' % (p, ra[1], rb[1])); opens += 1
            P[star] = vals[0]; state = {'year': None, 'month': None}
            continue
        k += 1; nrows += 1
        ca = dict(zip(COLS, ra[1])); cb = dict(zip(COLS, rb[1])); c = dict(ca); bad = False
        diffs = [q for q in COLS if ca[q] != cb[q]]; ndiff += len(diffs)
        if diffs:
            # the line's own arithmetic may decide: every choice among the differing cells is tried
            good = []
            for pick in itertools.product((0, 1), repeat=len(diffs)):
                t = dict(ca)
                for q, w in zip(diffs, pick): t[q] = (ca, cb)[w][q]
                r = arith(t)
                if r and r[0] and r[1] and r[2] != 0: good.append(t)
            figs = [q for q in diffs if q in FIG]
            if len(good) == 1 and all(q in FIG for q in diffs):
                c = good[0]; out.append('  page %d line %2d: typings differ in %s (%s); the line\'s arithmetic decides' % (p, k, ', '.join(diffs), '; '.join('%s / %s' % (ca[q], cb[q]) for q in diffs)))
            else:
                for q in diffs:
                    if (p, k, q) in DEC: c[q] = DEC[(p, k, q)]; used_dec += 1; out.append('  page %d line %2d: %s decided by the file of decisions: %s (typed %s / %s)' % (p, k, q, c[q], ca[q], cb[q]))
                    elif len(good) == 1: c[q] = good[0][q]
                    else: out.append('  page %d line %2d: typings differ and the arithmetic does not decide: %s %s / %s  OPEN' % (p, k, q, ca[q], cb[q])); opens += 1; bad = True
        for q in COLS:
            if (p, k, q) in DEC and c[q] != DEC[(p, k, q)] and q not in diffs: c[q] = DEC[(p, k, q)]; used_dec += 1; out.append('  page %d line %2d: %s set by the file of decisions: %s' % (p, k, q, c[q]))
        if c['year'] not in ('-', ''): state['year'] = int(re.sub(r'\D', '', c['year']))
        if c['month'] not in ('-', ''): state['month'] = MONTHS[c['month'].lower()[:3]]
        r = arith(c); flag = ''
        if r is None:
            if not bad: out.append('  page %d line %2d: a figure is missing or unread: %s  OPEN' % (p, k, ' | '.join(c[q] for q in COLS))); opens += 1
            continue
        if r[0] and r[1] and r[2] != 0: narith += 1
        else:
            flag = ' '.join(w for w, okk in (('SECONDS-OFF', r[0]), ('SUM-OFF', r[1]), ('REDUCED-OFF', r[2] != 0)) if not okk)
            out.append('  page %d line %2d: both typings agree (or are decided) and the line does not obey its own arithmetic (%s): %s' % (p, k, flag, ' | '.join(c[q] for q in COLS)))
        rules[star][r[2]] += 1
        data.append((star, p, k, state['year'], state['month'], int(re.sub(r'\D', '', c['day'])), c['marks']) + tuple(num(c[q]) for q in FIG) + (r[2], flag))
# HIS OWN CORRECTIONS (his p. 56): applied to the lines they name, each told
MON = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6, 'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12}
CCOL = {'red. to 1730': 14, 'seconds': 8, 'division': 7, 'aberration': 12, 'precession': 9, 'sum': 13, 'sol. nut': 11, 'sol. nut.': 11, 'lun. nut': 10, 'lun. nut.': 10}
fc = H0 + 'data/corrections.tsv'; ncorr = 0
if os.path.exists(fc):
    for line in open(fc, encoding='utf-8'):
        if line.startswith('#') or not line.strip(): continue
        pg, what, col, wrong, right = line.rstrip('\n').split('\t')
        pg = int(pg)
        if not 14 <= pg <= 39: continue
        m = re.fullmatch(r'(\d{4})\s+([A-Za-z]+)\.?\s*(\d+)', what.strip())
        if m:
            y, mo, d = int(m.group(1)), MON[m.group(2).lower()[:3]], int(m.group(3)); j = CCOL[col.strip().lower()]
            hits = [i for i, r in enumerate(data) if r[1] - 36 == pg and (r[3], r[4], r[5]) == (y, mo, d) and r[j] is not None and abs(abs(r[j]) - float(wrong)) < 0.0051]
            if len(hits) != 1: out.append('  his correction "p. %d, %s, %s, for %s read %s": %d lines answer to it  NOT APPLIED' % (pg, what, col, wrong, right, len(hits))); continue
            r = list(data[hits[0]]); r[j] = math.copysign(float(right), r[j]) if r[j] != 0 else float(right)
        else:
            m2 = re.fullmatch(r'(\d{4})', what.strip()); mw = re.fullmatch(r'([A-Za-z]+)\.?\s*(\d+)', wrong.strip().rstrip('.')); mr = re.fullmatch(r'([A-Za-z]+)\.?\s*(\d+)', right.strip().rstrip('.'))
            if not (m2 and mw and mr): out.append('  his correction "p. %d, %s, %s, for %s read %s" is not of a line\'s figure or date  NOT APPLIED' % (pg, what, col, wrong, right)); continue
            y = int(m2.group(1)); hits = [i for i, r in enumerate(data) if r[1] - 36 == pg and (r[3], r[4], r[5]) == (y, MON[mw.group(1).lower()[:3]], int(mw.group(2)))]
            if len(hits) != 1: out.append('  his correction "p. %d, %s, day, for %s read %s": %d lines answer to it  NOT APPLIED' % (pg, what, wrong, right, len(hits))); continue
            r = list(data[hits[0]]); r[4], r[5] = MON[mr.group(1).lower()[:3]], int(mr.group(2))
        v = dict(zip(FIG, r[7:15]))
        ok1 = abs(v['seconds'] - v['division'] * 33.6213 / 34) <= 0.0151; ok2 = abs(v['precession'] + v['lunar'] + v['solar'] + v['aberration'] - v['sum']) <= 0.0151
        rule = +1 if abs(v['seconds'] + v['sum'] - v['reduced']) <= 0.0151 else (-1 if abs(v['seconds'] - v['sum'] - v['reduced']) <= 0.0151 else (2 if abs(-v['seconds'] + v['sum'] - v['reduced']) <= 0.0151 else (-2 if abs(-v['seconds'] - v['sum'] - v['reduced']) <= 0.0151 else 0)))
        was = data[hits[0]][16]; r[15] = rule; r[16] = ' '.join(w for w, okk in (('SECONDS-OFF', ok1), ('SUM-OFF', ok2), ('REDUCED-OFF', rule != 0)) if not okk)
        data[hits[0]] = tuple(r); ncorr += 1
        out.append('  his correction "p. %d, %s, %s, for %s read %s" applied to %s page %d line %d: the line was %s and is now %s' % (pg, what, col, wrong, right, r[0], r[1], r[2], was or 'in order', r[16] or 'in order'))
    out.append('his corrections applied: %d' % ncorr)
out.append('the rule of the last column, star by star (+1 seconds plus sum, -1 seconds less sum, 2 sum less seconds, -2 minus seconds less sum, 0 none of them): ' + '; '.join('%s %s' % (s, dict(rules[s])) for s in rules))
out.append('the headings: ' + '; '.join('%s [%s] P = %d %d\' %s %d"' % ((s, names[s][0]) + P[s]) for s in P if P[s]))
big = collections.defaultdict(float)
for r in data: big[r[1]] = max(big[r[1]], abs(r[11]))
out.append('the largest figure in the column taken as solar nutation, page by page (it never passes 0.6 if the column is the solar one): ' + ' '.join('%d:%.2f' % (p, big[p]) for p in sorted(big)))
out.append('marks typed beside a date or a figure: ' + repr(dict(collections.Counter(r[6] for r in data))))
out.append('lines %d; cells where the two typings differ %d; lines that obey their own arithmetic %d; decided by the file of decisions %d; open %d' % (nrows, ndiff, narith, used_dec, opens))
open(H + 'type/compare.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(l[:230] for l in out if 'OPEN' in l or l.startswith('lines') or 'in hand' in l or 'does not obey' in l or 'heading' in l or 'rule of' in l or 'marks typed' in l or 'heads as typed' in l or 'largest figure' in l or 'his correction' in l))
if opens == 0:
    with open(H + 'data/table5rest.tsv', 'w') as g:
        g.write('# Busch 1838, Table V, PDF 50-75, typed twice: star (S01 ... in the order of the pages; their names in the third line), PDF page, line, year, month, day (as printed), marks, division, seconds, precession, lunar nutation, solar nutation, aberration, sum, reduced to 1730, rule (+1: reduced = seconds + sum; -1: seconds - sum; 2: sum - seconds; -2: - seconds - sum; 0 none of them), flags\n')
        g.write('# headings: ' + '; '.join('%s P = %d %d\' %s %d"' % ((s,) + P[s]) for s in P) + '\n')
        g.write('# names: ' + '; '.join('%s = %s' % (s, names[s][0]) for s in P) + '\n')
        for r in data: g.write('\t'.join('' if x is None else str(x) for x in r) + '\n')
    print('written rest/data/table5rest.tsv:', len(data), 'lines')
