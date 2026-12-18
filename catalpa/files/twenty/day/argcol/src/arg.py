#!/usr/bin/env python3
"""arg.py: on which rows of Bradley's printed reduction (Rigaud 1832, eleven stars, PDF pages 432 to 468) does the printed Argument of
Aberration stand a degree behind the printed Sun's Longitude?

The typing: one fresh typist a page typed, for every line, the Mean Dist., the Argument of Aberration and the Sun's Longitude from the
page's pictures (~/argcol/desks/aNNN/reply.txt). The Sun's Longitude and the Mean Dist. were typed twice before, for the two earlier studies
(~/wansted/data/reduction.tsv, ~/wansted/two/data/reduction2.tsv): they are the check of this typing, row by row.

Everything is reckoned in degrees and minutes within a sign (the last two numbers of a cell): whether the argument is 60 minutes behind
does not need the signs, and a sign that the page does not print on a line is never filled in.
  d = (Sun - Argument) modulo 30 degrees, in minutes. For each star and side of its mark, c = the commonest d. Then a row is
  'exact' if d = c, 'a degree behind' if d = c + 60, 'a minute off' if d is within one minute of either, 'other' else.
Rows are joined to the register's sorting (~/register/out/mane.tsv) as in ~/register/after/abcol2.py, and to what his aberration column
asks (abcol2.out, its ROW lines).

usage: arg.py check     made-up typings with a planted pattern, misreadings and missing lines: the program must find what was planted
       arg.py real      the real typings (refuses unless the sheet is sealed); prints the report and the sheet's lines"""
import os, sys, re, math, random, difflib, hashlib, collections
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
H = os.path.expanduser; HH = H('~/argcol/')
sys.path.insert(0, H('~/busch/rest/src')); import rest as R
sys.path.insert(0, H('~/wansted/two/src')); import two
W = two.W; stars = W.stars
ORDER = ['G', 'B', 'AC', 'BC', 'CA', 'AP', 'TP', 'C35', 'GU', 'EU', 'HU']
NAME = {'G': 'gamma Draconis', 'B': 'beta Draconis', 'AC': 'alpha Cassiopeiae', 'BC': 'beta Cassiopeiae', 'CA': 'Capella', 'AP': 'alpha Persei', 'TP': 'tau Persei', 'C35': '35 Camelopardalis', 'GU': 'gamma Ursae Majoris', 'EU': 'epsilon Ursae Majoris', 'HU': 'eta Ursae Majoris'}

def greg(jd):
    z = int(jd + 0.5); a = int((z - 1867216.25) / 36524.25); a = z + 1 + a - a // 4; b = a + 1524; c = int((b - 122.1) / 365.25); dd = int(365.25 * c); e = int((b - dd) / 30.6001)
    day = b - dd - int(30.6001 * e); m = e - 1 if e < 14 else e - 13; y = c - 4716 if m > 2 else c - 4715
    return y, m, day

def rows():
    """every dated line of the eleven tables in the order of the print, with its class by the register and what his aberration asks"""
    names = R.load_names(); cat = R.stars.load_bsc(); HR = {}
    for T in names:
        try: HR[R.cat_star(cat, names[T][1])['hr']] = T
        except Exception: pass
    CL = {}
    for line in open(H('~/register/out/mane.tsv')):
        if line.startswith('#'): continue
        T, y, m, d, h, c = line.rstrip('\n').split('\t'); CL.setdefault((T, int(y), int(m), int(d)), c)
    AB = {}
    for line in open(H('~/register/after/out/abcol2.out')):
        if line.startswith('ROW\t'):
            c = line.rstrip('\n').split('\t'); AB[(c[1], int(c[2]), int(c[3]), int(c[4]))] = (c[11], float(c[10]))
    D1 = two.load_first(); D2 = two.load2(); out = []
    GROUP = {'first': 'begins a date', 'mane': 'begins a date', 'night': 'continues a night', 'unsure': 'not sorted', 'unjoined': 'not sorted', 'evening': 'not sorted'}
    for T in ORDER:
        st = W.star(T)
        for r in (D1[T] if T in 'GB' else D2[T]):
            ins = W.instants(st, r['y'], r['m'], r['d']); hour = ((ins[0] + 0.5 + stars.LON / 360.0) % 1.0) * 24.0
            c = CL.get((HR.get(st.get('hr')),) + greg(stars.jd_of(r['y'], r['m'], r['d'] + W.OS)))
            if hour < 2.5: g = 'after midnight, before 2.5 h'
            elif hour >= 12.0: g = 'afternoon and evening'
            else: g = 'no row of Busch' if c is None else GROUP[c.rstrip('*+')]
            out.append(dict(T=T, page=r['page'], line=r['line'], y=r['y'], m=r['m'], d=r['d'], marks=r['marks'], mean=r.get('mean'), aber=r.get('aber'), sa=r.get('sa'), sun=r.get('sun'), side=r['side'], hour=hour, g=g,
                            ab=AB.get((T, r['y'], r['m'], r['d']), ('-', 0.0))))
    return out

def parse_reply(text):
    """the typist's lines: (mean as text, [numbers of the argument], [numbers of the Sun]); NEWTABLE lines are kept as marks"""
    out = []
    for line in text.splitlines():
        line = line.strip()
        if line.startswith('NEWTABLE'): out.append(('NEWTABLE',)); continue
        if not line.startswith('R'): continue
        c = [x.strip() for x in line.split('|')]
        if len(c) < 4: continue
        nums = lambda t: [x for x in re.findall(r'[\d?]+', t)]
        out.append((c[1].replace('.', ','), nums(c[2]), nums(c[3])))
    return out

def dm(nums):
    """degrees and minutes within the sign: the last two numbers; None if they cannot be read"""
    if len(nums) < 2 or '?' in nums[-1] or '?' in nums[-2]: return None
    d, m = int(nums[-2]), int(nums[-1])
    return d * 60 + m if d < 30 and m < 60 else None

def join(page_rows, typed):
    """the typist's lines laid along the page's rows by their Mean Dist. (both in the order of the page)"""
    a = ['%.1f' % r['mean'] if r['mean'] is not None else '-' for r in page_rows]; b = [t[0].replace(',', '.') if t[0] not in ('-', '') else '-' for t in typed]
    pairs = {}
    if len(a) == len(b):
        for i in range(len(a)): pairs[i] = i
        return pairs, 'by count'
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            for k in range(i2 - i1): pairs[i1 + k] = j1 + k
        elif tag == 'replace' and i2 - i1 == j2 - j1:
            for k in range(i2 - i1): pairs[i1 + k] = j1 + k
    return pairs, 'by the Mean Dist. (%d lines typed for %d rows)' % (len(b), len(a))

def classify(RW, replies):
    """adds to each row: sun_ok (the typist's Sun equals the Sun typed before, to the minute, within the sign), d, and its kind"""
    notes = []
    for page in sorted(set(r['page'] for r in RW)):
        pr = [r for r in RW if r['page'] == page]
        typed = [t for t in parse_reply(replies.get(page, '')) if t[0] != 'NEWTABLE']
        pairs, how = join(pr, typed); notes.append((page, len(pr), len(typed), len(pairs), how))
        for i, r in enumerate(pr):
            r['typed'] = None; r['sun_ok'] = None; r['dmin'] = None
            if i not in pairs: continue
            t = typed[pairs[i]]; r['typed'] = t; a, s = dm(t[1]), dm(t[2])
            if r['sun'] is not None and s is not None: r['sun_ok'] = (s == int(round(r['sun'] * 60)) % 1800)
            if a is not None and s is not None: r['dmin'] = (s - a) % 1800
    CONST = {}
    for T in ORDER:
        for side in sorted(set(r['side'] for r in RW if r['T'] == T)):
            v = [r['dmin'] for r in RW if r['T'] == T and r['side'] == side and r['dmin'] is not None and r['sun_ok']]
            if not v: continue
            cnt = collections.Counter(v); best = max(cnt, key=lambda k: (cnt[k] + cnt[(k + 60) % 1800], cnt[k]))
            # of a pair 60 minutes apart the constant is the smaller one's partner: exact rows have d = c, rows a degree behind d = c + 60
            if cnt[(best - 60) % 1800] > 0 and cnt[(best - 60) % 1800] + cnt[best] >= cnt[best] + cnt[(best + 60) % 1800]: best = (best - 60) % 1800
            CONST[(T, side)] = best
    for r in RW:
        c = CONST.get((r['T'], r['side'])); r['kind'] = None
        if r['dmin'] is None or c is None: continue
        e = (r['dmin'] - c) % 1800
        r['kind'] = 'exact' if e == 0 else 'a degree behind' if e == 60 else 'a minute off exact' if e in (1, 1799) else 'a minute off a degree' if e in (59, 61) else 'other'
    return notes, CONST

def report(RW, notes, CONST, out):
    P = lambda s='': out.append(s)
    P('PAGES: page, rows of the earlier typing, lines typed now, lines joined, how')
    for n in notes: P('   %d  %3d  %3d  %3d  %s' % n)
    tot = len(RW); joined = [r for r in RW if r['typed'] is not None]; sun = [r for r in joined if r['sun_ok'] is not None]; ok = [r for r in sun if r['sun_ok']]
    kinds = collections.Counter(r['kind'] for r in RW)
    P('ROWS %d; joined to a typed line %d; with a Sun in both typings %d, of them the same to the minute %d' % (tot, len(joined), len(sun), len(ok)))
    P('KINDS over all rows: ' + '; '.join('%s %d' % (k, kinds[k]) for k in ('exact', 'a degree behind', 'a minute off exact', 'a minute off a degree', 'other', None)))
    good = [r for r in RW if r['kind'] in ('exact', 'a degree behind')]
    Rr = dict(gate_sun=len(ok) / max(1, len(sun)), gate_kind=len(good) / float(tot))
    P('GATE: the Sun the same in %.3f of the rows that have it twice; exact or a degree behind in %.3f of all rows' % (Rr['gate_sun'], Rr['gate_kind']))
    P('THE CONSTANTS (Sun less Argument within the sign, degrees and minutes): ' + '; '.join('%s %+d: %d %02d' % (T, side, c // 60, c % 60) for (T, side), c in sorted(CONST.items(), key=lambda kv: (ORDER.index(kv[0][0]), kv[0][1]))))
    P('BY STAR AND CLASS (rows whose kind is exact or a degree behind): class: a degree behind / exact')
    G = ['begins a date', 'continues a night', 'not sorted', 'no row of Busch', 'after midnight, before 2.5 h', 'afternoon and evening']
    tab = {}
    for r in good: tab.setdefault((r['T'], r['g']), [0, 0])[0 if r['kind'] == 'a degree behind' else 1] += 1
    for T in ORDER: P('   %-22s ' % NAME[T] + ' | '.join('%s %d/%d' % (g, tab.get((T, g), [0, 0])[0], tab.get((T, g), [0, 0])[1]) for g in G))
    P('BY PAGE: a degree behind among rows that begin a date / all such rows read; and among all other rows')
    for page in sorted(set(r['page'] for r in RW)):
        a = [r for r in good if r['page'] == page and r['g'] == 'begins a date']; b = [r for r in good if r['page'] == page and r['g'] != 'begins a date']
        P('   %d (%s): %d / %d; %d / %d' % (page, ', '.join(sorted(set(r['T'] for r in RW if r['page'] == page), key=ORDER.index)), sum(r['kind'] == 'a degree behind' for r in a), len(a), sum(r['kind'] == 'a degree behind' for r in b), len(b)))
    def share(sel):
        sel = [r for r in sel if r['kind'] in ('exact', 'a degree behind')]
        return (sum(r['kind'] == 'a degree behind' for r in sel), len(sel))
    Rr['L1'] = share([r for r in RW if r['T'] == 'G' and r['page'] != 433 and r['g'] == 'begins a date'])
    Rr['L2'] = share([r for r in RW if r['T'] == 'B' and r['g'] == 'begins a date'])
    Rr['L3'] = share([r for r in RW if r['T'] not in 'GB' and r['g'] == 'begins a date'])
    behind = [r for r in good if r['kind'] == 'a degree behind']
    Rr['L4'] = (sum(r['g'] in ('continues a night', 'after midnight, before 2.5 h', 'afternoon and evening') for r in behind), len(behind))
    # L5: the unsorted morning rows of the stars whose table carries the degree (more than half of its rows that begin a date): the degree against what his aberration asks
    carry = [T for T in ORDER if (lambda s: s[1] > 0 and s[0] > 0.5 * s[1])(share([r for r in RW if r['T'] == T and r['g'] == 'begins a date']))]
    l5 = [r for r in good if r['T'] in carry and r['g'] in ('not sorted', 'no row of Busch') and r['ab'][0] in ('civil', 'after')]
    Rr['L5'] = (sum((r['kind'] == 'a degree behind') == (r['ab'][0] == 'civil') for r in l5), len(l5)); Rr['carry'] = carry
    P('THE STARS WHOSE TABLE CARRIES THE DEGREE on more than half of its rows that begin a date: %s' % (', '.join(NAME[T] for T in carry) or 'none'))
    P('ROWS A DEGREE BEHIND that do not begin a date (%d of %d):' % (len([r for r in behind if r['g'] != 'begins a date']), len(behind)))
    for r in behind:
        if r['g'] != 'begins a date': P('   %-3s %d %2d %2d  %4.1f h  %-28s marks %-8s his aberration asks: %s' % (r['T'], r['y'], r['m'], r['d'], r['hour'], r['g'], r['marks'], r['ab'][0]))
    P('ROWS THAT BEGIN A DATE AND ARE EXACT, on the stars that carry the degree:')
    for r in good:
        if r['T'] in carry and r['g'] == 'begins a date' and r['kind'] == 'exact': P('   %-3s %d %2d %2d  %4.1f h  marks %-8s his aberration asks: %s' % (r['T'], r['y'], r['m'], r['d'], r['hour'], r['marks'], r['ab'][0]))
    P('ROWS OF ANOTHER KIND, or with the Sun not the same in the two typings (to be read on the scan):')
    for r in RW:
        if r['typed'] is not None and (r['kind'] not in ('exact', 'a degree behind') or r['sun_ok'] is False):
            P('   %-3s p. %d line %s  %d %2d %2d: typed %s | %s; the Sun typed before %s; kind %s' % (r['T'], r['page'], r['line'], r['y'], r['m'], r['d'], ' '.join(r['typed'][1]), ' '.join(r['typed'][2]), ('%.2f' % r['sun']) if r['sun'] is not None else '-', r['kind']))
    # L6: where the printed argument is exact on a row that begins a date, does his aberration answer to the argument as printed or to a degree less?
    # his aberration = A sin(argument) + B cos(argument), fitted for each star and side on the afternoon and evening rows with the Sun typed before (as in the checker's form)
    l6 = [0, 0, 0]
    for (T, side), c in CONST.items():
        ev = [r for r in RW if r['T'] == T and r['side'] == side and r['g'] == 'afternoon and evening' and r['aber'] is not None and r['sa'] is not None and r['sun'] is not None]
        if len(ev) < 8: continue
        f = lambda r, back=0.0: (math.cos(math.radians(r['sun'] - back)), math.sin(math.radians(r['sun'] - back)))
        co, res, _ = W.lsq([list(f(r)) for r in ev], [-r['side'] * r['sa'] * r['aber'] for r in ev]); keep = [r for r, v in zip(ev, res) if abs(v) < 0.3]
        co, res, _ = W.lsq([list(f(r)) for r in keep], [-r['side'] * r['sa'] * r['aber'] for r in keep])
        for r in RW:
            if r['T'] == T and r['side'] == side and r['g'] == 'begins a date' and r['kind'] == 'exact' and r['aber'] is not None and r['sa'] is not None and r['sun'] is not None:
                his = -r['side'] * r['sa'] * r['aber']; p0 = sum(a * b for a, b in zip(co, f(r))); p1 = sum(a * b for a, b in zip(co, f(r, 1.0)))
                if abs(p0 - p1) >= 0.15:
                    l6[0] += 1; l6[1] += abs(his - p1) < abs(his - p0); l6[2] += abs(his - p0) < abs(his - p1)
    Rr['L6'] = tuple(l6)
    P('ROWS THAT BEGIN A DATE WITH THE ARGUMENT EXACT, where a degree changes his aberration by 0.15 or more: %d; his aberration nearer a degree less than the printed Sun gives %d, nearer the printed Sun %d' % tuple(l6))
    return Rr

def lines(Rr, out):
    P = lambda s: out.append(s)
    def line(tag, held, text): P('   %-3s %s   %s' % (tag, 'HOLDS' if held else 'FAILS', text))
    fr = lambda s: (s[0] / float(s[1])) if s[1] else float('nan')
    g = Rr['gate_sun'] >= 0.97 and Rr['gate_kind'] >= 0.95
    line('G', g, 'the Sun the same in %.3f of rows (asked 0.97 or more); exact or a degree behind in %.3f of all rows (asked 0.95 or more)' % (Rr['gate_sun'], Rr['gate_kind']))
    line('L1', fr(Rr['L1']) >= 0.80, 'gamma Draconis beyond the page of 1727-28: a degree behind on %d of %d rows that begin a date (asked: 80 in 100 or more)' % Rr['L1'])
    line('L2', fr(Rr['L2']) >= 0.80, 'beta Draconis: %d of %d (asked: 80 in 100 or more)' % Rr['L2'])
    line('L3', fr(Rr['L3']) < 0.10, 'the nine other stars: %d of %d (asked: fewer than 10 in 100)' % Rr['L3'])
    line('L4', Rr['L4'][1] > 0 and fr(Rr['L4']) <= 0.03, 'rows a degree behind that continue a night, or are of the small hours, the afternoon or the evening: %d of %d (asked: 3 in 100 or fewer; at least one row a degree behind)' % Rr['L4'])
    line('L5', Rr['L5'][1] >= 5 and fr(Rr['L5']) >= 0.90, 'unsorted morning rows of the stars that carry the degree: the print agrees with what his aberration asks in %d of %d (asked: 90 in 100 or more, of at least 5)' % Rr['L5'])
    line('L6', Rr['L6'][0] >= 10 and Rr['L6'][1] >= 0.85 * Rr['L6'][0], 'rows that begin a date with the argument exact: his aberration nearer a degree less in %d of %d (asked: 85 in 100 or more, of at least 10)' % (Rr['L6'][1], Rr['L6'][0]))
    return g

def fmt(v, three):
    d, m = (v // 60) % 30, v % 60
    return ('%d %d %d' % ((v // 1800) % 12, d, m)) if three else '%d %d' % (d, m)

def made_up(RW, rng, stars_with=('G', 'B'), misread=0.01, drop=0):
    """typings made from the Sun typed before: the argument = Sun - a constant for the star, a degree less on the rows that begin a date in
    the stars named and on a few planted exceptions; some digits misread; a line dropped on some pages"""
    C = {T: rng.randrange(0, 360 * 60) for T in ORDER}; replies = {}; planted = {}
    for page in sorted(set(r['page'] for r in RW)):
        pr = [r for r in RW if r['page'] == page]; L = []; skip = set(rng.sample(range(len(pr)), drop)) if drop and len(pr) > 10 and rng.random() < 0.3 else set()
        for i, r in enumerate(pr):
            if i in skip: continue
            if r['sun'] is None: L.append('R | %s | - | -' % ('%.1f' % r['mean']).replace('.', ',') if r['mean'] is not None else 'R | - | - | -'); continue
            s = int(round(r['sun'] * 60)); back = 60 if (r['T'] in stars_with and r['g'] == 'begins a date') else 0
            if r['T'] in stars_with and r['g'] == 'continues a night' and rng.random() < 0.02: back = 60
            a = (s - C[r['T']] - back) % 21600; planted[(r['T'], r['page'], r['line'])] = back
            if rng.random() < misread: a = (a + rng.choice([1, 10, 3, -2])) % 21600; planted[(r['T'], r['page'], r['line'])] = None
            L.append('R | %s | %s | %s' % (('%.1f' % r['mean']).replace('.', ',') if r['mean'] is not None else '-', fmt(a, i == 0 or rng.random() < 0.1), fmt(s, i == 0 or rng.random() < 0.1)))
        replies[page] = '\n'.join(L) + '\n'
    return replies, planted

def check():
    rng = random.Random(1727); RW = rows(); ok = True; out = []
    out.append('rows %d in %d stars on %d pages; classes: %s' % (len(RW), len(set(r['T'] for r in RW)), len(set(r['page'] for r in RW)), dict(collections.Counter(r['g'] for r in RW))))
    for label, kw in (('the degree on gamma and beta Draconis, clean', dict(misread=0.0)), ('the same with one digit in a hundred misread and lines dropped', dict(misread=0.01, drop=1)), ('no star carries it', dict(stars_with=(), misread=0.005)), ('every star carries it', dict(stars_with=tuple(ORDER), misread=0.005))):
        replies, planted = made_up(RW, rng, **kw); RW2 = [dict(r) for r in RW]; notes, CONST = classify(RW2, replies); o2 = []; Rr = report(RW2, notes, CONST, o2)
        wrong = sum(1 for r in RW2 if r['kind'] in ('exact', 'a degree behind') and planted.get((r['T'], r['page'], r['line'])) is not None and (r['kind'] == 'a degree behind') != (planted[(r['T'], r['page'], r['line'])] == 60))
        unread = sum(1 for r in RW2 if planted.get((r['T'], r['page'], r['line'])) is not None and r['kind'] not in ('exact', 'a degree behind'))
        out.append('MADE-UP: %s: rows read against what was planted: wrong %d; planted and not read %d; gate %.3f and %.3f; stars found to carry the degree: %s; L1 %s L2 %s L3 %s L4 %s' % (label, wrong, unread, Rr['gate_sun'], Rr['gate_kind'], ' '.join(Rr['carry']) or 'none', Rr['L1'], Rr['L2'], Rr['L3'], Rr['L4']))
        want = list(kw.get('stars_with', ('G', 'B')))
        ok &= wrong == 0 and sorted(Rr['carry']) == sorted(want) and unread <= (60 if kw.get('drop') else 30)
    out.append('check %s' % ('passed' if ok else 'FAILED'))
    open(HH + 'out/check.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out)); return ok

def sealed():
    f = HH + 'sheet/SHA256SUMS'
    if not (os.path.exists(f) and os.path.exists(HH + 'sheet/SEALED')): return False
    for line in open(f):
        h, p = line.split(None, 1); p = p.strip(); p = p if p.startswith('/') else os.path.join(HH, p)
        if not os.path.exists(p) or hashlib.sha256(open(p, 'rb').read()).hexdigest() != h: print('changed since the seal:', p); return False
    return True

def real():
    assert sealed(), 'the seal does not hold: no reckoning on the real typings'
    RW = rows(); replies = {}
    for page in sorted(set(r['page'] for r in RW)):
        f = HH + 'desks/a%d/reply.txt' % page
        if os.path.exists(f): replies[page] = open(f, encoding='utf-8', errors='replace').read()
    out = ['THE ARGUMENT OF ABERRATION IN BRADLEY\'S PRINTED REDUCTION, THE REAL RUN (sealed %s); pages with a typing: %d of %d' % (open(HH + 'sheet/SEALED').read().strip(), len(replies), len(set(r['page'] for r in RW)))]
    notes, CONST = classify(RW, replies); Rr = report(RW, notes, CONST, out); out.append('THE LINES OF THE SHEET:'); lines(Rr, out)
    open(HH + 'out/run.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))

if __name__ == '__main__':
    if sys.argv[1:] == ['check']: sys.exit(0 if check() else 1)
    elif sys.argv[1:] == ['real']: real()
    else: sys.exit(__doc__)
