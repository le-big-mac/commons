#!/usr/bin/env python3
"""Gather the typists' replies for Bradley's reduction of gamma and beta Draconis (Rigaud 1832, pp. 302-315 = PDF 432-445; each page typed
twice), compare them cell by cell, hold every line to its own arithmetic, and write the data file.
   reduced   = measured x 33.62 / 34                         (to the tenth)
   corrected = reduced -/+ precession +/- aberration         (the signs stand at the head of the columns and where they change)
   mean      = corrected -/+ nutation
usage: gatherw.py      writes type/typed/DESK.tsv, type/compare.out, and (when nothing is open) data/reduction.tsv"""
import os, re, html, sys, itertools
H = os.path.expanduser('~/wansted/')
PAGES = list(range(432, 446))
DESKS = {p: ['p%da' % p, 'p%db' % p] for p in PAGES}; DESKS[434] = ['pilot434', 'p434b']
MONTHS = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6, 'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12}
COLS = ['year', 'month', 'day', 'marks', 'measured', 'reduced', 'precession', 'aberration', 'corrected', 'nutation', 'mean', 'sun']

def clean(x):
    return x.strip().replace('—', '-').replace('−', '-').replace('–', '-')

def rows(desk):
    """the typed lines of a desk: ('R', 12 cells) and ('STAR', name) where a heading names a star"""
    f = H + 'type/desks/%s/reply.txt' % desk
    if not os.path.exists(f): return None
    s = html.unescape(open(f, encoding='utf-8').read())
    if 'BEGIN' not in s or 'END' not in s: return None
    i = s.index('BEGIN'); j = s.rindex('END')
    out = []
    for line in s[i:j].split('\n'):
        c = [clean(x) for x in line.split('|')]
        if c[0] == 'HEAD' and len(c) == 2:
            m = re.search(r'(\S+)\s+Draconis\s+(south|north)\s+of', c[1])
            if m: out.append(('STAR', {'γ': 'G', 'β': 'B'}.get(m.group(1)[0], '?' + m.group(1)), m.group(2)))
            elif re.search(r'(Cassiope|Capella|Persei|Urs)', c[1]) and re.search(r'(south|north)\s+of', c[1]): out.append(('STAR', 'X', ''))
        if c[0] != 'R': continue
        assert len(c) == 13, (desk, line)
        out.append(('R', c[1:]))
    open(H + 'type/typed/%s.tsv' % desk, 'w').write(''.join('\t'.join(r[1]) + '\n' if r[0] == 'R' else '# ' + ' '.join(r[1:]) + '\n' for r in out))
    return out

def num(x):
    """a typed figure of seconds: (value or None, sign as typed or '')"""
    if x in ('-', ''): return None, ''
    if '?' in x: return None, '?'
    m = re.fullmatch(r'([+-]?)\s*(\d+)(?:[,.](\d))?', x)
    if not m: return None, '!'
    return float(m.group(2) + '.' + (m.group(3) or '0')), m.group(1)

DEC = {}
f = H + 'type/decisions.tsv'
if os.path.exists(f):
    for line in open(f, encoding='utf-8'):
        if line.strip() and not line.startswith('#'):
            p, k, col, v, why = line.rstrip('\n').split('\t'); DEC[(int(p), int(k), col)] = v
out = []; data = []; opens = 0; star = None; side = None; state = {'year': None, 'month': None, 'sign': None}; done = True; nrows = 0; ndiff = 0; narith = 0
for p in PAGES:
    R = [rows(d) for d in DESKS[p]]
    if any(r is None for r in R):
        out.append('PAGE %d: typings in hand %d of 2' % (p, sum(r is not None for r in R))); done = False
        if all(r is None for r in R): continue
    have = [r for r in R if r is not None]
    kinds = [[x[0] for x in r] for r in have]
    if len(have) == 2 and kinds[0] != kinds[1]:
        out.append('PAGE %d: the two typings do not have the same lines (%d and %d R lines; headings %s and %s): OPEN' % (p, kinds[0].count('R'), kinds[1].count('R'), [x[1:] for x in have[0] if x[0] == 'STAR'], [x[1:] for x in have[1] if x[0] == 'STAR'])); opens += 1; done = False; continue
    k = 0; sgn = {'precession': None, 'aberration': None, 'nutation': None}
    for i, x in enumerate(have[0]):
        if x[0] == 'STAR':
            star, side = x[1], x[2]; out.append('PAGE %d: heading of star %s (%s of its mark)' % (p, star, side)); continue
        k += 1; nrows += 1; cells = {}
        for ci, col in enumerate(COLS):
            vs = [r[i][1][ci] for r in have]
            if (p, k, col) in DEC: cells[col] = DEC[(p, k, col)]; continue
            if len(set(vs)) == 1 and '?' not in vs[0]: cells[col] = vs[0]
            else: cells[col] = vs; ndiff += 1
        # the line's own arithmetic, tried on every choice where the typings differ
        choices = [cells[c] if isinstance(cells[c], list) else [cells[c]] for c in COLS]
        good = []
        for combo in itertools.product(*choices):
            c = dict(zip(COLS, combo)); v = {q: num(c[q]) for q in ('measured', 'reduced', 'precession', 'aberration', 'corrected', 'nutation', 'mean')}
            if any(v[q][0] is None for q in ('measured', 'corrected', 'mean', 'precession', 'aberration', 'nutation')): continue
            red = v['reduced'][0] if v['reduced'][0] is not None else round(v['measured'][0] * 33.62 / 34, 1)
            ok1 = v['reduced'][0] is None or abs(v['reduced'][0] - v['measured'][0] * 33.62 / 34) <= 0.151
            fits = [(sp, sa, sn) for sp in (-1, 1) for sa in (-1, 1) for sn in (-1, 1)
                    if abs(red + sp * v['precession'][0] + sa * v['aberration'][0] - v['corrected'][0]) <= 0.151 and abs(v['corrected'][0] + sn * v['nutation'][0] - v['mean'][0]) <= 0.151]
            if ok1 and fits: good.append((combo, fits))
        if len(good) == 1 or (len(good) > 1 and len({g[0] for g in good}) == 1):
            combo, fits = good[0]; c = dict(zip(COLS, combo)); narith += 1; flag = ''
        else:
            # no choice (or more than one) satisfies the arithmetic
            if any(isinstance(cells[q], list) for q in COLS):
                out.append('  page %d line %2d: typings differ and the arithmetic does not decide: %s  OPEN' % (p, k, '; '.join('%s %s' % (q, ' / '.join(cells[q])) for q in COLS if isinstance(cells[q], list)))); opens += 1; continue
            c = cells; fits = []
            v = {q: num(c[q])[0] for q in ('measured', 'reduced', 'precession', 'aberration', 'corrected', 'nutation', 'mean')}
            if all(v[q] is None for q in v): out.append('  page %d line %2d: a line with no figures of seconds (dropped)' % (p, k)); continue
            if v['mean'] is None or v['corrected'] is None:
                # he left the line unfinished (on p. 311 one such line carries the word "er." beside its date)
                out.append('  page %d line %2d: a line he left without its mean distance (kept, flagged, not used in any fit): %s' % (p, k, ' | '.join(c[q] for q in COLS)))
                if c['year'] not in ('-', ''): state['year'] = int(re.sub(r'\D', '', c['year']))
                if c['month'] not in ('-', ''): state['month'] = MONTHS[c['month'][:3].lower()]
                sun = [int(t) for t in c['sun'].split()] if re.fullmatch(r'[\d ]+', c['sun']) else None
                if sun and len(sun) == 3: state['sign'] = sun[0]; sun = sun[1:]
                sl = (state['sign'] * 30 + sun[0] + sun[1] / 60.0) if (sun and len(sun) == 2 and state['sign'] is not None) else None
                data.append((star, side, p, k, state['year'], state['month'], c['day'], c['marks'], v['measured'], v['reduced'], v['precession'], sgn['precession'], v['aberration'], sgn['aberration'], v['corrected'], v['nutation'], sgn['nutation'], v['mean'], sl, 'UNFINISHED')); continue
            # which link of the chain is broken? (both typings agree: the print itself, or his arithmetic)
            link1 = v['reduced'] is None or abs(v['reduced'] - v['measured'] * 33.62 / 34) <= 0.151
            f2r = [(sp, sa) for sp in (-1, 1) for sa in (-1, 1) if v['reduced'] is not None and abs(v['reduced'] + sp * v['precession'] + sa * v['aberration'] - v['corrected']) <= 0.151]
            f2m = [(sp, sa) for sp in (-1, 1) for sa in (-1, 1) if abs(round(v['measured'] * 33.62 / 34, 1) + sp * v['precession'] + sa * v['aberration'] - v['corrected']) <= 0.151]
            f3 = [sn for sn in (-1, 1) if abs(v['corrected'] + sn * v['nutation'] - v['mean']) <= 0.151]
            if not link1 and f2r and not f2m: flag = 'REDUCED-NOT-FROM-MEASURED'  # his next step goes on from the reduced figure, but it is not the measured one times 33.62/34: which of the two is wrong the line cannot tell
            elif not link1 and f2m and not f2r: flag = 'REDUCED-MISPRINTED'      # his next step goes on from the measured figure rightly reduced
            elif link1 and not f2r: flag = 'CORRECTED-OFF'
            elif link1 and f2r and not f3: flag = 'MEAN-OFF'
            else: flag = 'CHAIN-BROKEN'
            fits = [(sp, sa, sn) for (sp, sa) in (f2r or f2m) for sn in (f3 or [])]
            out.append('  page %d line %2d: both typings agree and the line does not obey its own arithmetic (%s): %s' % (p, k, flag, ' | '.join(c[q] for q in COLS)))
        if c['year'] not in ('-', ''): state['year'] = int(re.sub(r'\D', '', c['year']))
        if c['month'] not in ('-', ''):
            mm = MONTHS.get(c['month'][:3].lower()); assert mm, (p, k, c['month']); state['month'] = mm
        sun = [int(t) for t in c['sun'].split()] if re.fullmatch(r'[\d ]+', c['sun']) else None
        if sun and len(sun) == 3: state['sign'] = sun[0]; sun = sun[1:]
        sl = (state['sign'] * 30 + sun[0] + sun[1] / 60.0) if (sun and len(sun) == 2 and state['sign'] is not None) else None
        if fits:
            # the signs: keep the one in force unless this line can only be read another way
            for name, idx in (('precession', 0), ('aberration', 1), ('nutation', 2)):
                poss = {f_[idx] for f_ in fits}
                if sgn[name] in poss: pass
                elif len(poss) == 1: sgn[name] = poss.pop()
                else: sgn[name] = None
        v = {q: num(c[q])[0] for q in ('measured', 'reduced', 'precession', 'aberration', 'corrected', 'nutation', 'mean')}
        data.append((star, side, p, k, state['year'], state['month'], c['day'], c['marks'], v['measured'], v['reduced'], v['precession'], sgn['precession'], v['aberration'], sgn['aberration'], v['corrected'], v['nutation'], sgn['nutation'], v['mean'], sl, flag))
    out.append('PAGE %d: %d lines' % (p, k))
out.append('lines %d; cells where the two typings differ %d; lines that obey their own arithmetic %d; decided by the file of decisions %d; open %d' % (nrows, ndiff, narith, len(DEC), opens))
open(H + 'type/compare.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(l for l in out if 'OPEN' in l or l.startswith('lines') or 'in hand' in l or 'does not obey' in l or 'heading' in l or 'dropped' in l or 'left without' in l))
if done and opens == 0:
    with open(H + 'data/reduction.tsv', 'w') as g:
        g.write('# Bradley\'s reduction as Rigaud printed it: star (G gamma, B beta Draconis), side of its mark, PDF page, line, year, month, day (old style), marks, measured, reduced, precession, its sign in the line\'s arithmetic, aberration, its sign, corrected, nutation, its sign, mean, Sun\'s longitude in degrees, flag\n')
        for r in data: g.write('\t'.join('' if x is None else str(x) for x in r) + '\n')
    print('written data/reduction.tsv:', len(data), 'lines')
