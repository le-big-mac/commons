#!/usr/bin/env python3
"""Cavendish's sums replayed from the typed print.

  replay.py count   parse the typed files, count what is there, check the typing against a second reading
                    (the machine reading of the 1900 reprint); no sum of his is compared
  replay.py real    the replay itself; refuses unless the sheet is sealed (SEALED-AT beside the sheet)
  replay.py rehearse   the same on a made-up world (CAV_DATA and CAV_OUT must point away from the real folders):
                    no Hutton, no constants, and of the means only differences are printed

Plain Python, one thread, no network. Paths are fixed below.
"""
import sys, os, re, json, math

HOME = os.path.expanduser('~/cavendish')
DATA = os.environ.get('CAV_DATA', os.path.join(HOME, 'data'))     # a made-up world may stand in (rehearse)
OUT = os.environ.get('CAV_OUT', os.path.join(HOME, 'out'))
REPRINT = os.path.join(HOME, 'lit/ia/lawsofgravitatio00mackrich_djvu.txt')

DIV = 10844.0          # his divisor, p. 517
K185 = 185.0           # his 185, p. 519


def secs(t):
    """'hh:mm:ss' or 'hh:mm' (clock) -> seconds; the print's hours 0, 1, 2 are twelve and after."""
    p = [int(x) for x in t.split(':')]
    if len(p) == 2:
        p.append(0)
    h, m, s = p
    if h < 8:
        h += 12
    return h * 3600 + m * 60 + s


def dur(t):
    """'mm:ss' -> seconds."""
    m, s = t.split(':')
    return int(m) * 60 + int(s)


def fmt(s):
    s = int(round(s))
    return '%d:%02d:%02d' % ((s // 3600) % 12 or 12, (s // 60) % 60, s % 60)


def mmss(s):
    s = float(s)
    return "%d'%04.1f\"" % (int(s // 60), s - 60 * int(s // 60))


def read_exp(n):
    """-> dict(n, date, blocks=[dict(state, words, items=[...])], results=[...], notes=[...])"""
    E = dict(n=n, blocks=[], results=[], notes=[])
    page = None
    for raw in open(os.path.join(DATA, 'exp%02d.txt' % n)):
        line = raw.rstrip('\n')
        if not line.strip():
            continue
        w = line.split()
        k = w[0]
        if k == 'EXP':
            assert int(w[1]) == n
            E['date'] = ' '.join(w[2:])
        elif k == 'PAGE':
            page = int(w[1])
        elif k in ('STATE', 'MOVE'):
            E['blocks'].append(dict(state=w[1], words=line.split('"')[1], items=[], page=page))
        elif k == 'NOTE':
            E['notes'].append(line[5:])
        elif k == 'RESULT':
            if w[1] == 'motion':
                a, b = w[2].split('>')
                E['results'].append(dict(kind='motion', a=a, b=b, v=float(w[3]), s=w[3]))
            else:
                st = w[2] if len(w) == 4 else None
                E['results'].append(dict(kind='time', state=st, v=dur(w[-1]), s=w[-1]))
        elif k == 'MISSED':
            E['blocks'][-1]['items'].append(dict(k='MISSED', n=int(w[1]), page=page))
        elif k in ('X', 'REST'):
            it = dict(k=k, v=float(w[1]), s=w[1], page=page)
            i = 2
            if k == 'REST' and i < len(w) and ':' in w[i]:
                it['t'] = secs(w[i]); i += 1
            while i < len(w):
                key, val = w[i], w[i + 1]
                if key == 'R':
                    it['R'] = float(val); it['Rs'] = val
                elif key == 'D':
                    it['D'] = dur(val); it['Ds'] = val
                elif key == 'T':
                    it['t'] = secs(val)
                elif key in ('TA', 'TW'):
                    it[key] = float(val)
                else:
                    raise ValueError(line)
                i += 2
            E['blocks'][-1]['items'].append(it)
        elif k == 'C':
            it = dict(k='C', d1=float(w[1]), t1=secs(w[2]), d2=float(w[3]), t2=secs(w[4]), page=page,
                      s=' '.join(w[1:5]))
            if len(w) > 5:
                assert w[5] == 'M'
                it['M'] = secs(w[6]); it['Ms'] = w[6]
            E['blocks'][-1]['items'].append(it)
        else:
            raise ValueError(line)
    return E


def read_table():
    rows, brace = [], None
    for line in open(os.path.join(DATA, 'table.txt')):
        if line.startswith('#') or not line.strip():
            continue
        w = line.split()
        if w[0] == 'BRACE':
            brace = dict(time=dur(w[2]), corr=dur(w[-1]))
            continue
        rows.append(dict(exp=int(w[0]), move=w[1], mot=float(w[2]), corr=w[3], time=w[4], tcorr=w[5],
                         dens=float(w[6]), s=w[6]))
    assert len(rows) == 29 and brace
    return rows, brace


def read_hutton():
    rows = []
    for line in open(os.path.join(DATA, 'hutton.txt')):
        if line.startswith('#') or not line.strip():
            continue
        w = line.split()
        rows.append(dict(n=int(w[0]), B=float(w[1]), time=dur(w[2]), N=int(w[3]), dens=float(w[4])))
    assert len(rows) == 29
    return rows


# ---------------------------------------------------------------- the reductions

def extremes(block):
    """runs of extremes unbroken by a 'missed': list of lists of (index in items, item)"""
    runs, cur = [], []
    for i, it in enumerate(block['items']):
        if it['k'] == 'X':
            cur.append((i, it))
        elif it['k'] == 'MISSED':
            if cur:
                runs.append(cur)
            cur = []
    if cur:
        runs.append(cur)
    return runs


def rest_points(E):
    """every printed point of rest beside an extreme, with the reckoning from the three extremes about it"""
    res = []
    for bi, b in enumerate(E['blocks']):
        for run in extremes(b):
            for j, (i, it) in enumerate(run):
                if 'R' not in it:
                    continue
                r = dict(exp=E['n'], block=bi, state=b['state'], page=it['page'], x=it['s'], printed=it['R'],
                         Rs=it['Rs'], item=i)
                if 0 < j < len(run) - 1:
                    a, c = run[j - 1][1]['v'], run[j + 1][1]['v']
                    r['abc'] = (a, it['v'], c)
                    r['calc'] = (a + 2 * it['v'] + c) / 4.0
                    r['diff'] = r['printed'] - r['calc']
                res.append(r)
    return res


def fresh_rest(E):
    """for the mended replay: (block, item) -> point of rest reckoned afresh (the printed one where the three
    extremes are not all there)"""
    d = {}
    for r in rest_points(E):
        d[(r['block'], r['item'])] = r.get('calc', r['printed'])
    return d


def middles(E):
    res = []
    for bi, b in enumerate(E['blocks']):
        its = b['items']
        for i, it in enumerate(its):
            if it['k'] != 'C':
                continue
            xb = next((its[j] for j in range(i - 1, -1, -1) if its[j]['k'] in ('X', 'MISSED')), None)
            xa = next((its[j] for j in range(i + 1, len(its)) if its[j]['k'] in ('X', 'MISSED')), None)
            r = dict(exp=E['n'], block=bi, state=b['state'], page=it['page'], pair=it['s'], item=i,
                     printed=it.get('M'), Ms=it.get('Ms'))
            if xb and xa and xb['k'] == 'X' and xa['k'] == 'X':
                m = (xb['v'] + xa['v']) / 2.0
                r['mid'] = m
                r['xs'] = (xb['v'], xa['v'])
                r['calc'] = it['t1'] + (m - it['d1']) * (it['t2'] - it['t1']) / (it['d2'] - it['d1'])
                if r['printed'] is not None:
                    r['diff'] = r['printed'] - r['calc']
            res.append(r)
    return res


def block_R(E, bi, which, fresh=None):
    """the first or last point of rest of a block: (value, how). fresh = dict from fresh_rest for the mended run."""
    b = E['blocks'][bi]
    cands = []
    for i, it in enumerate(b['items']):
        if it['k'] in ('X', 'REST') and 'R' in it:
            v = it['R']
            if fresh is not None and it['k'] == 'X':
                v = fresh[(bi, i)]
            cands.append((v, it['Rs']))
    if not cands:
        # a standing arm with no point of rest printed (experiment VII, midway): its last standing reading
        rs = [it for it in b['items'] if it['k'] == 'REST']
        if rs:
            return rs[-1]['v'], 'standing ' + rs[-1]['s']
        return None, 'none'
    v, s = cands[0] if which == 'first' else cands[-1]
    return v, s


def find_move(E, a, b, nth=0):
    k = 0
    for bi in range(1, len(E['blocks'])):
        if E['blocks'][bi - 1]['state'] == a and E['blocks'][bi]['state'] == b:
            if k == nth:
                return bi - 1, bi
            k += 1
    return None


def motions(E, fresh=None):
    res, seen = [], {}
    for r in E['results']:
        if r['kind'] != 'motion':
            continue
        key = (r['a'], r['b'])
        mv = find_move(E, r['a'], r['b'], seen.get(key, 0))
        seen[key] = seen.get(key, 0) + 1
        o = dict(exp=E['n'], a=r['a'], b=r['b'], printed=r['v'], s=r['s'])
        if mv:
            ra, ha = block_R(E, mv[0], 'last', fresh)
            rb, hb = block_R(E, mv[1], 'first', fresh)
            o.update(blocks=mv, ra=ra, rb=rb, ha=ha, hb=hb)
            if ra is not None and rb is not None:
                o['calc'] = abs(ra - rb)
                o['diff'] = o['printed'] - o['calc']
        res.append(o)
    return res


def times(E, fresh_mid=False):
    res = []
    mids = middles(E)
    for r in E['results']:
        if r['kind'] != 'time':
            continue
        o = dict(exp=E['n'], state=r['state'], printed=r['v'], s=r['s'])
        best = None
        for bi, b in enumerate(E['blocks']):
            if r['state'] and b['state'] != r['state']:
                continue
            ms = [m for m in mids if m['block'] == bi and (m['printed'] is not None)]
            if len(ms) >= 2:
                best = (bi, ms)          # the last block of that state that has two timed middles
        if best:
            bi, ms = best
            b = E['blocks'][bi]
            first, last = ms[0], ms[-1]
            nx = sum(1 for it in b['items'][first['item']:last['item']] if it['k'] == 'X')
            miss = sum(it['n'] for it in b['items'][first['item']:last['item']] if it['k'] == 'MISSED')
            k = nx + miss
            if fresh_mid:
                t0, t1 = first.get('calc', first['printed']), last.get('calc', last['printed'])
            else:
                t0, t1 = first['printed'], last['printed']
            o.update(block=bi, k=k, calc=(t1 - t0) / k, first=first['Ms'], last=last['Ms'])
            o['diff'] = o['printed'] - o['calc']
        res.append(o)
    return res


# ---------------------------------------------------------------- the table

NEAR = {'+': 'positive', '-': 'negative', 'm': 'midway'}


def table_replay(EX, rows, brace, mended=False):
    """each row: B and N as the table uses them, the density from them, and the corrections by the rule.
    mended=True: motions, times and corrections all formed again from freshly reckoned points of rest and
    middles; which time serves which row is kept as the table has it."""
    out = []
    seen = {}
    # the times of each experiment by state, printed and fresh
    for i, r in enumerate(rows):
        E = EX[r['exp']]
        a, b = r['move'].split('>')
        key = (r['exp'], a, b)
        nth = seen.get(key, 0); seen[key] = nth + 1
        near2 = 'm' not in (a, b)
        o = dict(row=i + 1, exp=r['exp'], move=r['move'], printed=r['dens'], s=r['s'])
        fresh = fresh_rest(E) if mended else None
        mv = find_move(E, NEAR[a], NEAR[b], nth)
        # the motion
        mot = r['mot']
        if mended:
            ra, _ = block_R(E, mv[0], 'last', fresh)
            rb, _ = block_R(E, mv[1], 'first', fresh)
            mot = abs(ra - rb)
        o['mot'] = mot
        # the correction of the motion by the rule
        rule = None
        if not near2:
            nb = mv[1] if a == 'm' else mv[0]            # the block with the weights near
            rn, hn = block_R(E, nb, 'first' if a == 'm' else 'last', fresh)
            side = b if a == 'm' else a
            n = (rn - 20.0) if side == '+' else (20.0 - rn)
            rule = mot * (1 - 2 * n / K185)
            o.update(n=n, rn=rn)
        elif r['corr'] not in ('-', '.'):
            rule = mot * (1 - mot / K185)
        o['rule_corr'] = rule
        if r['corr'] not in ('-', '.'):
            o['corr_printed'] = float(r['corr'])
            o['corr_diff'] = float(r['corr']) - rule
        # B as the table uses it
        if mended:
            B = rule if r['corr'] not in ('-', '.') else mot
        else:
            B = float(r['corr']) if r['corr'] not in ('-', '.') else r['mot']
        if near2:
            B = B / 2.0
        # N as the table uses it
        how = None
        if r['tcorr'] == 'B':
            N, how = brace['corr'], 'brace'
        elif r['tcorr'] not in ('-', '.'):
            N, how = dur(r['tcorr']), 'corrected'
        elif r['time'] not in ('-', '.'):
            N, how = dur(r['time']), 'own'
        else:
            other = [q for q in rows if q['exp'] == r['exp'] and q['time'] not in ('-', '.', 'B')]
            N, how = dur(other[0]['time']), 'other row'
        if mended and how in ('own', 'other row'):
            # form the time again from the fresh middles: find the printed time among the experiment's results
            ts = times(E, fresh_mid=True)
            tp = times(E, fresh_mid=False)
            cand = [j for j, t in enumerate(tp) if t['printed'] == N]
            if cand:
                # if two results print the same time, take the one whose state is the row's own near state
                j = cand[0]
                if len(cand) > 1:
                    want = NEAR[b] if not near2 else NEAR[b]
                    jj = [c for c in cand if tp[c]['state'] == want]
                    j = jj[0] if jj else cand[0]
                N = ts[j]['calc']
                o['time_from'] = (tp[j]['state'], tp[j]['s'])
        if mended and how == 'corrected':
            # row 7: the near time less the d/185 part, d the motion midway to near (fresh)
            ts = times(E, fresh_mid=True)
            near_times = [t['calc'] for t in ts if 'calc' in t]
            N = (sum(near_times) / len(near_times)) * (1 - mot / K185)
        o.update(B=B, N=N, how=how, calc=N * N / (DIV * B))
        o['diff'] = o['printed'] - o['calc']
        out.append(o)
    return out


# ---------------------------------------------------------------- the second reading (typing check)

RANGES = None


def reprint_segments():
    """the reprint's machine reading cut at its experiment headings"""
    L = open(REPRINT, encoding='utf-8', errors='replace').read().split('\n')
    heads = [i for i, l in enumerate(L) if re.match(r'^\s*EXPE[RK]IMENT\s+[IVXL1l]+\.?\s', l)]
    end = next(i for i, l in enumerate(L) if 'FROM  THESE  EXPERIMENTS' in l or 'FROM THESE EXPERIMENTS' in l)
    heads = [h for h in heads if 3200 < h < end]
    return L, heads, end


def typing_check(EX, pr):
    L, heads, end = reprint_segments()
    pr('second reading: %d experiment headings found in the reprint (17 wanted)' % len(heads))
    bounds = heads + [end]
    if len(heads) != 17:
        # the reprint's reading of one heading may be broken: cut by what is found, tell it
        pr('  headings at lines: ' + ' '.join(str(h + 1) for h in heads))
    tot = miss = 0
    for n in sorted(EX):
        if len(heads) == 17:
            seg = L[bounds[n - 1]:bounds[n]]
        else:
            seg = L[heads[0]:end]
        toks = set()
        for l in seg:
            for t in re.findall(r'\d+(?:\.\d+)?', l.replace(',', '.')):
                toks.add(t.rstrip('.'))
                if '.' in t:
                    toks.add(t.rstrip('0').rstrip('.'))
        missing = []
        for b in EX[n]['blocks']:
            for it in b['items']:
                if it['k'] in ('X', 'REST'):
                    for key in ('s', 'Rs'):
                        if key in it:
                            tot += 1
                            v = it[key]
                            v2 = v.rstrip('0').rstrip('.') if '.' in v else v
                            if v not in toks and v2 not in toks:
                                # the reprint's reading may have lost the point ("2432" for 24.32): told apart
                                nopoint = v.replace('.', '')
                                near = 'the point lost: ' + nopoint if (nopoint in toks and '.' in v) else 'no like figure'
                                missing.append((it['page'], it['k'], key, v + ' (' + near + ')'))
        miss += len(missing)
        pr('  exp %2d: %s' % (n, 'every extreme and point of rest is in the reprint\'s reading' if not missing else
                              'NOT in the reprint\'s reading: ' + '; '.join('p.%s %s %s' % (p, k, v) for p, k, _, v in missing)))
    pr('second reading: %d typed figures looked for, %d not found' % (tot, miss))


# ---------------------------------------------------------------- modes

def count(pr):
    EX = {n: read_exp(n) for n in range(1, 18)}
    rows, brace = read_table()
    H = read_hutton()
    nR = nRx = nC = nM = nX = nrest = 0
    for n, E in EX.items():
        rp = rest_points(E)
        md = middles(E)
        x = sum(1 for b in E['blocks'] for it in b['items'] if it['k'] == 'X')
        rs = sum(1 for b in E['blocks'] for it in b['items'] if it['k'] == 'REST')
        nX += x; nrest += rs
        nR += len(rp); nRx += sum(1 for r in rp if 'calc' in r)
        nC += len(md); nM += sum(1 for m in md if m['printed'] is not None and 'calc' in m)
        mo = [r for r in E['results'] if r['kind'] == 'motion']
        ti = [r for r in E['results'] if r['kind'] == 'time']
        pr('exp %2d (%s): blocks %s; extremes %d, standing readings %d; points of rest beside an extreme %d '
           '(with three extremes about them %d); timed pairs %d (middle checkable %d); results: %d motions, %d times'
           % (n, E['date'], '/'.join(b['state'][:3] for b in E['blocks']), x, rs, len(rp),
              sum(1 for r in rp if 'calc' in r), len(md),
              sum(1 for m in md if m['printed'] is not None and 'calc' in m), len(mo), len(ti)))
        # every result must find its move or its block
        for r in motions(E):
            assert 'blocks' in r, (n, r)
        for r in times(E):
            assert 'block' in r, (n, r)
    pr('all: extremes %d, standing readings %d, points of rest beside an extreme %d (checkable %d), timed pairs %d '
       '(checkable %d)' % (nX, nrest, nR, nRx, nC, nM))
    pr('table: %d rows; with a corrected motion %d; near to near %d; Hutton rows %d'
       % (len(rows), sum(1 for r in rows if r['corr'] not in ('-', '.')),
          sum(1 for r in rows if 'm' not in r['move']), len(H)))
    # the table's motions must be the experiments' printed results, in order
    k = 0
    for n in range(1, 18):
        ms = [r['v'] for r in EX[n]['results'] if r['kind'] == 'motion']
        tb = [r['mot'] for r in rows if r['exp'] == n]
        pr('  exp %2d: motions at the foot %s ; in the table %s%s' % (n, ms, tb, '' if sorted(ms) == sorted(tb) else '   <-- DIFFER'))
        ts = [r['s'] for r in EX[n]['results'] if r['kind'] == 'time']
        tt = [r['time'] for r in rows if r['exp'] == n]
        pr('          times at the foot %s ; in the table %s' % (ts, tt))
    typing_check(EX, pr)


def real(pr, rehearse=False):
    if rehearse:
        if os.path.realpath(DATA) == os.path.realpath(os.path.join(HOME, 'data')) or \
           os.path.realpath(OUT) == os.path.realpath(os.path.join(HOME, 'out')):
            sys.exit('rehearse wants a made-up world: set CAV_DATA and CAV_OUT')
    elif not os.path.exists(os.path.join(HOME, 'sheet/SEALED-AT')):
        sys.exit('the sheet is not sealed: no replay')
    EX = {n: read_exp(n) for n in range(1, 18)}
    rows, brace = read_table()
    H = read_hutton()
    J = {}

    pr('== K3a. points of rest: printed against (a + 2b + c)/4')
    allr = [r for n in EX for r in rest_points(EX[n])]
    chk = [r for r in allr if 'calc' in r]
    slips = [r for r in chk if abs(r['diff']) > 0.015]
    large = [r for r in chk if abs(r['diff']) > 0.05]
    pr('printed beside an extreme: %d; with three extremes about them: %d; slips (above 0.015): %d; large (above 0.05): %d'
       % (len(allr), len(chk), len(slips), len(large)))
    for r in slips:
        pr('  exp %2d p.%d %-8s extremes %s: printed %s, reckoned %.3f, difference %+.3f%s'
           % (r['exp'], r['page'], r['state'], r['abc'], r['Rs'], r['calc'], r['diff'], '  LARGE' if abs(r['diff']) > 0.05 else ''))
    for r in allr:
        if 'calc' not in r:
            pr('  (not checkable: exp %d p.%d, point of rest %s beside extreme %s)' % (r['exp'], r['page'], r['Rs'], r['x']))
    J['rest'] = dict(printed=len(allr), checkable=len(chk), slips=len(slips), large=len(large),
                     list=[dict(exp=r['exp'], page=r['page'], state=r['state'], abc=r['abc'], printed=r['printed'],
                                calc=r['calc'], diff=r['diff']) for r in slips])

    pr('')
    pr('== K3b. times of the middle: printed against the straight-line reckoning')
    allm = [m for n in EX for m in middles(EX[n])]
    chk = [m for m in allm if 'diff' in m]
    slips = [m for m in chk if abs(m['diff']) > 3]
    pr('timed pairs: %d; checkable: %d; slips (above 3 s): %d' % (len(allm), len(chk), len(slips)))
    hist = {}
    for m in chk:
        k = int(round(m['diff']))
        hist[k] = hist.get(k, 0) + 1
    pr('  differences in whole seconds (printed less reckoned): ' + ' '.join('%+d:%d' % (k, hist[k]) for k in sorted(hist) if abs(k) <= 3))
    for m in slips:
        pr('  exp %2d p.%d %-8s pair %s, extremes %s, middle %.2f: printed %s, reckoned %s, difference %+.0f s'
           % (m['exp'], m['page'], m['state'], m['pair'], m['xs'], m['mid'], m['Ms'], fmt(m['calc']), m['diff']))
    J['mid'] = dict(pairs=len(allm), checkable=len(chk), slips=len(slips),
                    list=[dict(exp=m['exp'], page=m['page'], pair=m['pair'], xs=m['xs'], printed=m['Ms'],
                               calc=m['calc'], diff=m['diff']) for m in slips])

    pr('')
    pr('== K3c. motions of the arm: printed against |last point of rest before the move - first after|')
    allmo = [r for n in EX for r in motions(EX[n])]
    ok = [r for r in allmo if 'diff' in r and abs(r['diff']) <= 0.015]
    pr('printed motions: %d; agree (within 0.015): %d' % (len(allmo), len(ok)))
    for r in allmo:
        pr('  exp %2d %-8s > %-8s: %s less %s = %.2f; printed %s; difference %+.2f%s'
           % (r['exp'], r['a'], r['b'], r['ha'], r['hb'], r['calc'], r['s'], r['diff'], '' if abs(r['diff']) <= 0.015 else '   <--'))
    J['motion'] = dict(n=len(allmo), agree=len(ok), list=[dict(exp=r['exp'], a=r['a'], b=r['b'], ra=r['ra'], rb=r['rb'],
                                                             printed=r['printed'], calc=r['calc'], diff=r['diff']) for r in allmo])

    pr('')
    pr('== K3d. times of one vibration: printed against (last middle - first)/(extremes between)')
    allt = [r for n in EX for r in times(EX[n])]
    ok = [r for r in allt if abs(r['diff']) <= 1.5]
    pr('printed times: %d; agree (within 1.5 s): %d' % (len(allt), len(ok)))
    for r in allt:
        pr('  exp %2d %-8s: (%s - %s)/%d = %s; printed %s; difference %+.1f s%s'
           % (r['exp'], r['state'] or '', r['last'], r['first'], r['k'], mmss(r['calc']), r['s'], r['diff'], '' if abs(r['diff']) <= 1.5 else '   <--'))
    J['time'] = dict(n=len(allt), agree=len(ok), list=[dict(exp=r['exp'], state=r['state'], k=r['k'], printed=r['printed'],
                                                           calc=r['calc'], diff=r['diff']) for r in allt])

    pr('')
    pr('== K1 and K1b. the table: density from its own columns; corrected motion against the rule of p. 519')
    T = table_replay(EX, rows, brace)
    ok = [o for o in T if abs(o['diff']) <= 0.02]
    pr('densities: 29; agree (within 0.02): %d' % len(ok))
    cm = [o for o in T if 'corr_diff' in o]
    okc = [o for o in cm if abs(o['corr_diff']) <= 0.02]
    pr('corrected motions: %d; agree with the rule (within 0.02): %d' % (len(cm), len(okc)))
    for o in T:
        c = ''
        if 'corr_diff' in o:
            c = '; corrected motion printed %.2f, by the rule %.3f (%+.3f)%s' % (o['corr_printed'], o['rule_corr'], o['corr_diff'],
                                                                                 '' if abs(o['corr_diff']) <= 0.02 else ' <--')
            if 'n' in o:
                c += ' [n = %.2f from %.2f]' % (o['n'], o['rn'])
        pr('  row %2d exp %2d %-4s B %.3f N %d (%s): %.3f; printed %s; difference %+.3f%s%s'
           % (o['row'], o['exp'], o['move'], o['B'], o['N'], o['how'], o['calc'], o['s'], o['diff'],
              '' if abs(o['diff']) <= 0.02 else '   <--', c))
    J['table'] = [dict((k, o[k]) for k in ('row', 'exp', 'move', 'B', 'N', 'how', 'calc', 'printed', 'diff', 'rule_corr',
                                             'corr_printed', 'corr_diff', 'n') if k in o) for o in T]

    pr('')
    pr('== K2. the means of the printed densities')
    d = [r['dens'] for r in rows]
    m29 = sum(d) / 29
    d2 = list(d); d2[2] = 5.88
    if rehearse:
        pr('(a made-up world: the means are not printed)')
    else:
        pr('all 29: %.4f; with 5,88 for 4,88: %.4f' % (m29, sum(d2) / 29))
        pr('first six: %.4f; with 5,88: %.4f; last 23: %.4f' % (sum(d[:6]) / 6, sum(d2[:6]) / 6, sum(d[6:]) / 23))
        sd = math.sqrt(sum((x - m29) ** 2 for x in d) / 28)
        pr('spread of the 29 (standard deviation) %.3f; of their mean %.3f; greatest %.2f, least %.2f' % (sd, sd / math.sqrt(29), max(d), min(d)))
        J['means'] = dict(all=m29, with588=sum(d2) / 29, first6=sum(d[:6]) / 6, first6_588=sum(d2[:6]) / 6, last23=sum(d[6:]) / 23)

    pr('')
    if not rehearse:
        pr('== K4. Hutton\'s table')
        for c in (10844.0, 10847.0):
            ok = [h for h in H if abs(h['dens'] - h['N'] ** 2 / (c * h['B'])) <= 0.015]
            pr('K4a with divisor %d: agree (within 0.015) %d of 29' % (c, len(ok)))
        for h in H:
            pr('  no. %2d: N %d B %.2f: %.3f (10844) %.3f (10847); his %.2f; Cavendish\'s %s'
               % (h['n'], h['N'], h['B'], h['N'] ** 2 / (10844.0 * h['B']), h['N'] ** 2 / (10847.0 * h['B']), h['dens'], rows[h['n'] - 1]['s']))
        pr('his means: first six %.3f; other 23 %.3f; all 29 %.3f' % (sum(h['dens'] for h in H[:6]) / 6, sum(h['dens'] for h in H[6:]) / 23,
                                                                  sum(h['dens'] for h in H) / 29))
        pr('K4b. his corrected motions against Baily\'s account (186.5; n = 20 less the motion)')
        nb = 0; lst = []
        for i, r in enumerate(rows):
            if r['corr'] in ('-', '.'):
                continue
            a, b = r['move'].split('>')
            if 'm' in (a, b):
                calc = r['mot'] * (1 - 2 * (20 - r['mot']) / 186.5)
            else:
                calc = r['mot'] * (1 - r['mot'] / 186.5) / 2
            dd = H[i]['B'] - calc
            nb += abs(dd) <= 0.02
            lst.append(dict(row=i + 1, his=H[i]['B'], calc=calc, diff=dd))
            pr('  no. %2d %-4s Cavendish\'s motion %.2f: by Baily\'s account %.3f; Hutton prints %.2f; difference %+.3f%s'
               % (i + 1, r['move'], r['mot'], calc, H[i]['B'], dd, '' if abs(dd) <= 0.02 else '   <--'))
        pr('K4b: agree (within 0.02) %d of %d' % (nb, len(lst)))
        J['hutton'] = dict(k4b=lst, k4b_agree=nb)

        pr('')
        pr('== K5 (seen; not scored). the constants from his printed dimensions')
        ratio = 10.64 * 0.9779 * (6 / 8.85) ** 2
        c1 = 41800000.0 / ratio
        f818 = 38.3 * 20 * 39.14 / 36.65
        pr('41,800,000 / (10.64 x .9779 x (6/8.85)^2) = %.0f (he prints 8,739,000; Hutton 8,740,000)' % c1)
        pr('38.3 x 20 x 39.14 / 36.65 = %.2f (he prints 818)' % f818)
        pr('the first over 818: %.1f; his 8,739,000 over 818: %.1f (he prints 10683; Hutton and Mackenzie 10685)' % (c1 / 818, 8739000 / 818.0))
        pr('times 1.0353/1.0199: from 10683 %.1f; from 10685 %.1f (he prints 10844; Hutton 10847; Mackenzie 10846)'
           % (10683 * 1.0353 / 1.0199, 10685 * 1.0353 / 1.0199))
        pr('20 x 38.3 x 8.85 / 36.65 = %.2f; with 36.35 = %.2f (he prints 185; Hutton 186.5)' % (20 * 38.3 * 8.85 / 36.65, 20 * 38.3 * 8.85 / 36.35))
        J['constants'] = dict(c1=c1, f818=f818)

        pr('')

    pr('== K7. the mended mean')
    TM = table_replay(EX, rows, brace, mended=True)
    mm = sum(o['calc'] for o in TM) / 29
    if rehearse:
        worst = max(TM, key=lambda o: abs(o['calc'] - o['printed']))
        pr('mended mean less the mean of the printed densities: %+.4f; the row furthest from its print: row %d by %+.3f'
           % (mm - m29, worst['row'], worst['calc'] - worst['printed']))
    else:
        for o, p in zip(TM, T):
            pr('  row %2d exp %2d %-4s motion %.3f (printed %.2f) B %.3f N %.1f: %.3f; printed %s; by the table\'s own columns %.3f'
               % (o['row'], o['exp'], o['move'], o['mot'], rows[o['row'] - 1]['mot'], o['B'], o['N'], o['calc'], o['s'], p['calc']))
        pr('mended mean of the 29: %.4f (printed densities average %.4f; difference %+.4f)' % (mm, m29, mm - m29))
        pr('mended: first six %.4f; last 23 %.4f' % (sum(o['calc'] for o in TM[:6]) / 6, sum(o['calc'] for o in TM[6:]) / 23))
    J['mended'] = dict(mean=mm, rows=[dict(row=o['row'], mot=o['mot'], B=o['B'], N=o['N'], calc=o['calc']) for o in TM])
    json.dump(J, open(os.path.join(OUT, 'real.json'), 'w'), indent=1)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    if mode not in ('count', 'real', 'rehearse'):
        sys.exit(__doc__)
    lines = []

    def pr(s=''):
        print(s)
        lines.append(s)
    if mode == 'count':
        count(pr)
    else:
        real(pr, rehearse=(mode == 'rehearse'))
    open(os.path.join(OUT, mode + '.out'), 'w').write('\n'.join(lines) + '\n')


if __name__ == '__main__':
    main()
