#!/usr/bin/env python3
"""Hutton's sums for Schehallien (Phil. Trans. 1778, pp. 759-777; Tracts 1812, vol. 2, pp. 44-60) made again
from the typed tables.

usage: replay.py count      what is typed: tables, rows, cells; NOTHING added up
       replay.py compare    the two prints side by side, figure by figure; nothing added up
       replay.py real       the replay on data/ (refuses unless sheet/SEALED-AT exists)
       replay.py rehearse   the same on a made-up print: SCH_DATA=folder SCH_OUT=folder

A CHECK is one comparison of a printed figure with what the figures before it give. Stages of checks:
 R  a radius as printed against the ring's number        A  a row of altitudes added (A1: rows of one entry)
 B  the sum divided by the exact radius                  C  the column of quotients added
 Drow a row of differences added (Drow1: one difference: cannot fail)
 Dcol the column of sums of differences added, against EITHER printed total (the foot or the line below)
 Dfoot the foot against the line                         E  tangents less either printed total against the sines
 E0 a table with no differences (one figure serves)     F  the collection
 H  each slide-rule difference against the exact one.
A check that holds a STARRED figure (not surely read from the scan) is NOT JUDGED and counted apart.
Failed checks that one wrong figure explains are joined: what is counted for the lines is WRONG FIGURES.
(check-self-73, findings 1, 2, 3, 6, 13, 15, 16, 18, 19, 23.)
"""
import os, sys, json, math

HOME = os.path.expanduser('~/schehallien/')
DATA = os.environ.get('SCH_DATA', HOME + 'data/')
OUT = os.environ.get('SCH_OUT', HOME + 'out/')
PRINTS = (('a1778', 'the print of 1778'), ('b1812', 'the reprint of 1812'))
ORDER = ('R', 'A', 'A1', 'B', 'C', 'Drow', 'Drow1', 'Dcol', 'Dfoot', 'E', 'E0', 'F')
NAMES = dict(R='R  radii as printed', A='A  row sums (rows of two or more entries)', A1='A  rows of one entry (a misprint only)', B='B  divisions',
             C='C  columns of quotients', Drow='D  rows of differences (two or more)', Drow1='D  rows of one difference (cannot fail)',
             Dcol='D  column of sums of differences (either total)', Dfoot='D  the foot against the line below', E='E  tangents less differences',
             E0='E  tables with no differences', F='F  the collection (seen before the sheet)')
L = []


def pr(s=''):
    print(s); L.append(s)


def radius(k):
    """the middle of ring k: rings are 666 2/3 feet broad"""
    return (2 * k - 1) * 1000.0 / 3.0


def thou(s):
    """a printed sum of tangents or of differences, in thousandths; None for an empty cell"""
    s = s.strip()
    if s in ('', '-'):
        return None
    if s.startswith('-'):                          # only a made-up collection can come out below nought
        return -thou(s[1:])
    if '.' in s:
        return int(round(float(s if not s.startswith('.') else '0' + s) * 1000))
    return int(s)


def cell(s):
    s = s.strip()
    if s in ('', '-'):
        return None
    s = s.replace('_', ' ')
    if ' ' in s:                                   # "12 1/2"
        w, f = s.split(); n, d = f.split('/'); return int(w) + int(n) / float(d)
    return int(s)


def fig(s, conv, where, P, face):
    """a typed figure -> (value, starred). "V*" or "V*ALT": not surely read; V is how the other print has it, ALT the
    other reading I thought possible. face=True takes ALT (the print read on its face)."""
    s = s.strip()
    if '*' not in s:
        return conv(s), False
    v, alt = s.split('*', 1)
    P['stars'].append(dict(where=where, set_down=v, other_reading=alt or None))
    return conv(alt if (face and alt) else v), (not face)      # read on its face, a starred figure is judged like any other


def read_print(folder, face=False):
    P = dict(alt={}, sum={}, collect=None, missing=[], folder=folder, stars=[])
    for n in range(1, 17):
        for kind in ('alt', 'sum'):
            p = '%s%s/%s-%02d.txt' % (DATA, folder, kind, n)
            if not os.path.exists(p):
                P['missing'].append('%s-%02d' % (kind, n)); continue
            T = dict(title='', page='', rows={}, order=[], tot={})
            tag = '%s-%02d' % (kind, n)
            for line in open(p, encoding='utf-8'):
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                if line.startswith('TITLE'):
                    T['title'] = line[5:].strip()
                elif line.startswith('PAGE'):
                    T['page'] = line[4:].strip()
                elif line.startswith(('TOTAL tang', 'TOTAL diff', 'FOOT diff')):
                    w = line.split(); name = {'TOTAL tang': 'tang', 'TOTAL diff': 'line', 'FOOT diff': 'foot'}[' '.join(w[:2])]
                    T['tot'][name] = fig(w[2], thou, '%s %s' % (tag, name), P, face)
                elif line.startswith('SINES'):
                    T['tot']['sines'] = fig(line.split()[1], thou, tag + ' sines', P, face)
                elif line.startswith('R '):
                    parts = [x.strip() for x in line[2:].split('|')]
                    k = int(parts[0])
                    if kind == 'alt':
                        c = [fig(x, cell, '%s ring %d col %d' % (tag, k, j + 1), P, face) for j, x in enumerate(parts[1].split())]
                        assert len(c) == 12, (p, line)
                        T['rows'][k] = dict(a=[x[0] for x in c], astar=[x[1] for x in c], radius=parts[2])
                    else:
                        d = [fig(x, cell, '%s ring %d difference %d' % (tag, k, j + 1), P, face) for j, x in enumerate(parts[4].split())]
                        assert len(d) == 12, (p, line)
                        S = fig(parts[2], cell, '%s ring %d sum of perpendiculars' % (tag, k), P, face)
                        Tq = fig(parts[3], thou, '%s ring %d quotient' % (tag, k), P, face)
                        D = fig(parts[5], thou, '%s ring %d sum of differences' % (tag, k), P, face)
                        T['rows'][k] = dict(radius=parts[1], S=S[0], Sstar=S[1], T=Tq[0], Tstar=Tq[1], Traw=parts[3], d=[x[0] for x in d], dstar=[x[1] for x in d],
                                            D=D[0], Dstar=D[1], Draw=parts[5])
                    assert k not in T['order'], (p, 'ring twice', k)
                    T['order'].append(k)
                else:
                    raise SystemExit('not understood in %s: %s' % (p, line))
            P[kind][n] = T
    p = '%s%s/collect.txt' % (DATA, folder)
    if os.path.exists(p):
        C = dict(rows={}, sums={})
        for line in open(p, encoding='utf-8'):
            w = line.split()
            if not w or w[0].startswith('#'):
                continue
            if w[0] == 'C':
                C['rows'][int(w[1])] = dict(v=thou(w[2]), sign=w[3], obs=w[4])
            elif w[0] in ('SUM', 'EFF', 'BOTH'):
                C['sums'][' '.join(w[:-1])] = thou(w[-1])
        P['collect'] = C
    else:
        P['missing'].append('collect')
    return P


def tot(S, name):
    return S['tot'].get(name, (None, False))


def count(P, name):
    pr('== %s: what is typed (nothing added up)' % name)
    if P['missing']:
        pr('   missing: ' + ' '.join(P['missing']))
    na = nr = nd = ns = n1 = 0
    for n in sorted(P['alt']):
        T = P['alt'][n]; S = P['sum'].get(n)
        filled = sum(1 for k in T['order'] for c in T['rows'][k]['a'] if c is not None)
        one = sum(1 for k in T['order'] if sum(1 for c in T['rows'][k]['a'] if c is not None) == 1)
        srows = len(S['order']) if S else 0
        dif = sum(1 for k in S['order'] for c in S['rows'][k]['d'] if c is not None) if S else 0
        both = sorted(set(T['order']) ^ set(S['order'])) if S else []
        pr('   table %2d (p. %s / %s): rings %2d, altitudes %3d, rows of one entry %2d; sum rows %2d, differences %3d%s'
           % (n, T['page'], S['page'] if S else '-', len(T['order']), filled, one, srows, dif, ('; rings in one table only: %s' % both) if both else ''))
        na += filled; nr += len(T['order']); nd += dif; ns += srows; n1 += one
    pr('   in all: %d rings in the altitude tables (%d of one entry), %d altitudes; %d rows in the sum tables, %d differences' % (nr, n1, na, ns, nd))
    if P['collect']:
        pr('   the collection: %d sums carried, %d sums and differences' % (len(P['collect']['rows']), len(P['collect']['sums'])))
    nrad = sum(1 for kind in ('alt', 'sum') for t in P[kind].values() for k in t['order'] if t['rows'][k]['radius'].endswith('*'))
    pr('   figures not surely read from the scan (starred, set down as the other print has them): %d; radii set down from the ring\'s number (cut short in the print or the scan): %d' % (len(P['stars']), nrad))
    for x in P['stars']:
        pr('      %s: set down %s%s' % (x['where'], x['set_down'], ('; the other reading I thought possible: ' + x['other_reading']) if x['other_reading'] else '; no other reading named'))
    return dict(rings=nr, one=n1, alts=na, sumrows=ns, diffs=nd, stars=len(P['stars']), radii_hidden=nrad)


def exact_diff(a, r):
    return 1000.0 * (a / r - a / math.hypot(a, r))


def klass(d, a, r):
    """a printed difference d (thousandths) against the exact one for altitude a at radius r"""
    if not a or a <= 0:
        return 'off'
    e = exact_diff(a, r)
    if abs(d - e) <= 0.5 + 0.10 * e:
        return 'agrees'
    if abs(d - e) <= 0.5 + 0.25 * e:
        return 'wide'
    return 'off'


def qclass(printed, exact):
    """a printed quotient in thousandths against the exact one (float thousandths)"""
    if printed == int(round(exact)) or printed == int(math.floor(exact + 1e-9)):
        return 'agrees'
    if abs(printed - exact) < 1.5:
        return 'a unit off'
    return 'off'


def supported(ra, rs, r, gap):
    """each change of ONE cell by the gap that the cell's own printed difference speaks to.
    'supported': the printed difference is OFF with the printed altitude and AGREES with the changed one.
    'contradicted': the cell has no printed difference and the changed altitude would call for one of 1.5 or more."""
    sup = []; contra = 0
    for j in range(12):
        a0 = ra['a'][j] or 0; a1 = a0 + gap
        if a1 < 0 or (a0 == 0 and a1 == 0):
            continue
        dj = rs['d'][j]
        if dj is not None:
            if klass(dj, a0, r) == 'off' and a1 > 0 and klass(dj, a1, r) == 'agrees':
                sup.append(dict(col=j + 1, printed=ra['a'][j], changed=a1, diff=dj, exact_printed=round(exact_diff(a0, r), 2) if a0 else None, exact_changed=round(exact_diff(a1, r), 2)))
        elif a1 > 0 and exact_diff(a1, r) >= 1.5:
            contra += 1
    return sup, contra


def replay(P, name):
    recs = []                                       # every check
    J = dict(checks=recs)

    def rec(stage, table, ring, cls, **kw):
        recs.append(dict(stage=stage, table=table, ring=ring, cls=cls, **kw))

    H = dict(agrees=0, wide=0, off=0, blank_right=0, blank_edge=0, left_out=0, orphan=0, starred=0, big_n=0, big_agree=0, small_off=0)
    Hlist = []; ratios = []; sp = se_all = se_printed = 0.0
    nodiff = dict(tables=[], cells=0, sum_exact=0.0, max_exact=0.0, over15=0)
    X = {}; parts = {}; lonely = 0
    for n in range(1, 17):
        A = P['alt'].get(n); S = P['sum'].get(n)
        if A is None or S is None:
            pr('table %d: not whole (a file is missing)' % n); continue
        has_diffs = any(d is not None for k in S['order'] for d in S['rows'][k]['d'])
        if not has_diffs:
            nodiff['tables'].append(n)
        x1 = x2 = x3 = 0.0; sd = 0; p3 = p4 = p5 = 0.0
        addsup = []                                 # rows that add up, for the chance rate of the "supported" test
        for k in sorted(set(A['order']) | set(S['order'])):
            r = radius(k); ra = A['rows'].get(k); rs = S['rows'].get(k)
            for rr, wh in ((ra, 'altitude'), (rs, 'sum')):
                if rr is None:
                    continue
                if rr['radius'].endswith('*'):
                    rec('R', n, k, 'starred', what='radius in the %s table' % wh); continue
                want = ['%d' % round(r)]
                if abs(r - int(r) - 1 / 3.0) < 0.01:
                    want.append('%d 1/3' % int(r))
                if abs(r - int(r) - 2 / 3.0) < 0.01:
                    want.append('%d 2/3' % int(r))
                rec('R', n, k, 'agrees' if rr['radius'] in want else 'off', what='radius in the %s table' % wh, printed=rr['radius'], mine=want[-1])
            if ra is None or rs is None:
                lonely += 1
                rec('A', n, k, 'off', what='ring in the %s table only' % ('altitude' if rs is None else 'sum'), printed=None, mine=None, gap=None)
                continue
            cells = [c for c in ra['a'] if c is not None]
            mine = sum(cells); Sp = rs['S']
            stA = 'A1' if len(cells) <= 1 else 'A'
            starA = any(ra['astar']) or rs['Sstar']
            okA = Sp is not None and abs(mine - Sp) < 1e-9
            e = dict(what='the altitudes of the row added', printed=Sp, mine=mine, gap=(Sp - mine) if Sp is not None else None)
            if not okA and not starA and Sp is not None:
                sup, contra = supported(ra, rs, r, Sp - mine)
                e['supported_changes'] = sup; e['cells_contradicted_by_a_blank'] = contra
                e['cells_with_a_difference'] = sum(1 for d in rs['d'] if d is not None)
            rec(stA, n, k, 'starred' if starA else 'agrees' if okA else 'off', **e)
            if okA and not starA and len(cells) >= 2:
                addsup.append((ra, rs, r))
            # B
            if Sp is not None and rs['T'] is not None:
                exact = 1000.0 * Sp / r
                qb = qclass(rs['T'], exact)
                try:
                    pradius = cell(rs['radius'].rstrip('*'))
                    with_pr = round(Sp / pradius, 4)
                except Exception:
                    with_pr = None
                rec('B', n, k, 'starred' if (rs['Sstar'] or rs['Tstar']) else qb, what='sum of perpendiculars / exact radius', printed=rs['Traw'], mine=round(Sp / r, 4),
                    err=rs['T'] - int(round(exact)), fits_my_sum=qclass(rs['T'], 1000.0 * mine / r) == 'agrees', from_my_sum=round(mine / r, 4), with_printed_radius=with_pr,
                    fits_printed_radius=(with_pr is not None and qclass(rs['T'], 1000.0 * with_pr) == 'agrees'))
            elif Sp is not None or rs['T'] is not None:
                rec('B', n, k, 'off', what='sum or quotient wanting', printed='%s / %s' % (Sp, rs['Traw']), mine=None, err=None, fits_my_sum=False)
            if Sp is not None:
                x1 += Sp / r
            x2 += sum(c / r for c in cells); x3 += sum(c / math.hypot(c, r) for c in cells)
            # D row
            ds = [d for d in rs['d'] if d is not None]
            if ds or rs['D'] is not None:
                starD = any(rs['dstar']) or rs['Dstar']
                okD = rs['D'] is not None and sum(ds) == rs['D']
                rec('Drow1' if len(ds) == 1 else 'Drow', n, k, 'starred' if starD else 'agrees' if okD else 'off', what='the differences of the row added', printed=rs['Draw'], mine=sum(ds),
                    err=(rs['D'] - sum(ds)) if rs['D'] is not None else None)
            sd += sum(ds)
            # H
            for j in range(12):
                a = ra['a'][j]; d = rs['d'][j]
                if a is None and d is None:
                    continue
                if a is None:
                    H['orphan'] += 1; Hlist.append(dict(table=n, ring=k, col=j + 1, alt=None, printed=d, exact=None, cls='orphan')); sp += d; continue
                ex = exact_diff(a, r) if a > 0 else 0.0
                if not has_diffs:
                    nodiff['cells'] += 1; nodiff['sum_exact'] += ex; nodiff['max_exact'] = max(nodiff['max_exact'], ex); nodiff['over15'] += ex >= 1.5
                    p4 += ex; continue
                se_all += ex
                if ra['astar'][j] or rs['dstar'][j]:
                    H['starred'] += 1
                    if d is not None:
                        sp += d; se_printed += ex; p5 += ex - d
                    else:
                        p3 += ex
                    continue
                if d is None:
                    p3 += ex
                    H['blank_right' if ex < 0.5 else 'blank_edge' if ex < 1.5 else 'left_out'] += 1
                    if ex >= 1.5:
                        Hlist.append(dict(table=n, ring=k, col=j + 1, alt=a, printed=None, exact=round(ex, 2), cls='left out'))
                else:
                    sp += d; se_printed += ex; p5 += ex - d
                    c = klass(d, a, r); H[c] += 1
                    if d >= 10:
                        H['big_n'] += 1; H['big_agree'] += (c == 'agrees')
                        if ex > 0:
                            ratios.append(d / ex)
                        if c != 'agrees':
                            Hlist.append(dict(table=n, ring=k, col=j + 1, alt=a, printed=d, exact=round(ex, 2), cls=c))
                    elif c == 'off':
                        H['small_off'] += 1
                        Hlist.append(dict(table=n, ring=k, col=j + 1, alt=a, printed=d, exact=round(ex, 2), cls='off (under 10)'))
        # the chance rate of "supported": the same gap laid on the rows of this table that add up
        for e in recs:
            if e['table'] == n and e['stage'] in ('A', 'A1') and e['cls'] == 'off' and e.get('gap') is not None:
                hits = sum(1 for (xa, xs, xr) in addsup if supported(xa, xs, xr, e['gap'])[0])
                e['chance'] = dict(rows=len(addsup), with_a_supported_change=hits)
        # C
        Ts = [S['rows'][k] for k in S['order']]
        Tsum = sum(x['T'] for x in Ts if x['T'] is not None); tt, tts = tot(S, 'tang')
        rec('C', n, None, 'starred' if (tts or any(x['Tstar'] for x in Ts)) else 'agrees' if (tt is not None and Tsum == tt) else 'off',
            what='the column of quotients added', printed=tt, mine=Tsum, gap=(tt - Tsum) if tt is not None else None)
        # D column, foot, E
        Dsum = sum(x['D'] for x in Ts if x['D'] is not None)
        line, ls = tot(S, 'line'); foot, fs = tot(S, 'foot'); sines, ss = tot(S, 'sines')
        totals = [(v, st, nm) for (v, st, nm) in ((line, ls, 'the line'), (foot, fs, 'the foot')) if v is not None]
        sure = [t for t in totals if not t[1]]
        if totals or Dsum:
            if any(x['Dstar'] for x in Ts) or (totals and not sure):
                cls = 'starred'
            else:
                cls = 'agrees' if any(Dsum == t[0] for t in sure) else 'off'
            rec('Dcol', n, None, cls, what='the column of sums of differences added (against either printed total)', printed='/'.join(str(t[0]) for t in totals) or None, mine=Dsum,
                gap=(sure[0][0] - Dsum) if sure else None)
        if line is not None and foot is not None:
            rec('Dfoot', n, None, 'starred' if (ls or fs) else 'agrees' if line == foot else 'off', what='the foot of the column against the line below', printed=foot, mine=line)
        if sines is not None and tt is not None:
            if not totals:
                rec('E0', n, None, 'starred' if (ss or tts) else 'agrees' if tt == sines else 'off', what='no differences: the sines are the tangents', printed=sines, mine=tt)
            else:
                use = sure or totals
                fit = [t[2] for t in use if tt - t[0] == sines]
                rec('E', n, None, 'starred' if (ss or tts or not sure) else 'agrees' if fit else 'off', what='tangents less the total of differences', printed=sines,
                    mine=tt - use[0][0], gap=sines - (tt - use[0][0]), fits_with=fit)
        X[n] = dict(X1=x1 - sd / 1000.0, X2=x2 - sd / 1000.0, X3=x3, printed=(sines or 0) / 1000.0)
        parts[n] = dict(blanks=p3 / 1000.0, no_differences=p4 / 1000.0, rule=p5 / 1000.0)
    # F the collection
    C = P['collect']; X0 = None; signs = {}
    if C:
        for n, row in sorted(C['rows'].items()):
            signs[n] = (1 if row['sign'] == 'A' else -1)
            s = P['sum'].get(n); v, st = tot(s, 'sines') if s else (None, False)
            rec('F', n, None, 'starred' if st else 'agrees' if v == row['v'] else 'off', what='sum of sines carried to the collection', printed=row['v'], mine=v)
        for obs in 'OP':
            sa = sum(r['v'] for r in C['rows'].values() if r['obs'] == obs and r['sign'] == 'A'); sn = sum(r['v'] for r in C['rows'].values() if r['obs'] == obs and r['sign'] == 'N')
            for lab, mine in (('SUM %s A' % obs, sa), ('SUM %s N' % obs, sn), ('EFF %s' % obs, C['sums'].get('SUM %s A' % obs, 0) - C['sums'].get('SUM %s N' % obs, 0))):
                rec('F', None, None, 'agrees' if C['sums'].get(lab) == mine else 'off', what='collection: ' + lab, printed=C['sums'].get(lab), mine=mine)
        mine = C['sums'].get('EFF O', 0) + C['sums'].get('EFF P', 0)
        rec('F', None, None, 'agrees' if C['sums'].get('BOTH') == mine else 'off', what='collection: both', printed=C['sums'].get('BOTH'), mine=mine)
        X0 = C['sums'].get('BOTH', 0) / 1000.0
    # ---- failed checks joined into wrong figures
    bad = [e for e in recs if e['cls'] == 'off' and e['stage'] != 'R']
    par = list(range(len(bad)))

    def find(i):
        while par[i] != i:
            par[i] = par[par[i]]; i = par[i]
        return i

    def join(i, j, why):
        bad[j].setdefault('joined', []).append(why); par[find(j)] = find(i)

    idx = {(e['stage'], e['table'], e['ring']): i for i, e in enumerate(bad)}
    for i, e in enumerate(bad):
        if e['stage'] == 'B' and e.get('fits_my_sum'):
            for st in ('A', 'A1'):
                if (st, e['table'], e['ring']) in idx:
                    join(idx[(st, e['table'], e['ring'])], i, 'the quotient fits my own sum: the printed SUM is the wrong figure, the division is right')
    for n in range(1, 17):
        bs = [i for i, e in enumerate(bad) if e['stage'] == 'B' and e['table'] == n and e.get('err') is not None]
        for st in ('C', 'E'):
            if (st, n, None) in idx and bs:
                g = bad[idx[(st, n, None)]].get('gap')
                if st == 'E' and ('C', n, None) in idx:
                    continue
                if g is not None and g == -sum(bad[i]['err'] for i in bs):
                    for i in bs:
                        join(i, idx[(st, n, None)], 'explained by the wrong quotient(s) of this table, which the total does not follow')
                else:
                    for i in bs:
                        if g is not None and g == -bad[i]['err']:
                            join(i, idx[(st, n, None)], 'explained by the wrong quotient of ring %s, which the total does not follow' % bad[i]['ring'])
        dsr = [i for i, e in enumerate(bad) if e['stage'] in ('Drow', 'Drow1') and e['table'] == n and e.get('err') is not None]
        if ('Dcol', n, None) in idx and dsr:
            g = bad[idx[('Dcol', n, None)]].get('gap')
            if g is not None and g == -sum(bad[i]['err'] for i in dsr):
                for i in dsr:
                    join(i, idx[('Dcol', n, None)], 'explained by the wrong row sum(s) of differences, which the total does not follow')
            else:
                for i in dsr:
                    if g is not None and g == -bad[i]['err']:
                        join(i, idx[('Dcol', n, None)], 'explained by the wrong row sum of ring %s' % bad[i]['ring'])
    groups = {}
    for i in range(len(bad)):
        groups.setdefault(find(i), []).append(i)
    wrong = []
    for g in groups.values():
        g.sort(key=lambda i: ORDER.index(bad[i]['stage']))
        first = bad[g[0]]
        wrong.append(dict(stage=first['stage'], table=first['table'], ring=first['ring'], checks=[(bad[i]['stage'], bad[i]['table'], bad[i]['ring']) for i in g],
                          by_printed_radius=bool(first['stage'] == 'B' and first.get('fits_printed_radius'))))
    wrong.sort(key=lambda w: (ORDER.index(w['stage']), w['table'] or 0, w['ring'] or 0))
    nw = lambda sts: sum(1 for w in wrong if w['stage'] in sts)
    J['wrong_figures'] = wrong
    J['counts'] = dict(A=nw(('A',)), A1=nw(('A1',)), B=nw(('B',)), B_by_printed_radius=sum(1 for w in wrong if w['by_printed_radius']), CDE=nw(('C', 'Drow', 'Drow1', 'Dcol', 'Dfoot', 'E', 'E0')), F=nw(('F',)),
                       A_to_E=nw(('A', 'A1', 'B', 'C', 'Drow', 'Drow1', 'Dcol', 'Dfoot', 'E', 'E0')))
    # ---- print
    pr(''); pr('==== %s' % name)
    pr('stage                                                judged  agree  a unit off  off   not judged (a starred figure)')
    st = {}
    for s in ORDER:
        rs_ = [e for e in recs if e['stage'] == s]
        st[s] = dict(n=sum(1 for e in rs_ if e['cls'] != 'starred'), agree=sum(1 for e in rs_ if e['cls'] == 'agrees'), unit=sum(1 for e in rs_ if e['cls'] == 'a unit off'),
                     off=sum(1 for e in rs_ if e['cls'] == 'off'), starred=sum(1 for e in rs_ if e['cls'] == 'starred'))
        pr('  %-50s %5d  %5d  %5d  %7d  %5d' % (NAMES[s], st[s]['n'], st[s]['agree'], st[s]['unit'], st[s]['off'], st[s]['starred']))
    J['stages'] = st
    pr('every check that is not "agrees" (R, radii, apart at the end):')
    shown = 0
    for e in recs:
        if e['cls'] in ('agrees',) or e['stage'] == 'R' or (e['cls'] == 'starred'):
            continue
        shown += 1
        extra = ''
        if e['stage'] in ('A', 'A1') and e.get('gap') is not None:
            sup = e.get('supported_changes', [])
            extra = '  gap %s. One-cell changes the cell\'s own difference supports: %s; cells whose blank contradicts the change: %s; cells with a difference: %s. The same gap laid on the %s rows of this table that add up: %s show a supported change.' % (
                e['gap'], '; '.join('col %d: %s -> %s (difference %s; exact %s -> %s)' % (s['col'], s['printed'], s['changed'], s['diff'], s['exact_printed'], s['exact_changed']) for s in sup) or 'none',
                e.get('cells_contradicted_by_a_blank'), e.get('cells_with_a_difference'), e.get('chance', {}).get('rows'), e.get('chance', {}).get('with_a_supported_change'))
        if e['stage'] == 'B':
            extra = '  [%s]; his quotient fits my own sum (%s): %s; fits the printed radius (%s): %s' % (e['cls'], e.get('from_my_sum'), e.get('fits_my_sum'), e.get('with_printed_radius'), e.get('fits_printed_radius'))
        if e.get('joined'):
            extra += '  JOINED: ' + '; '.join(e['joined'])
        pr('  %-5s table %s ring %s: %s: printed %s, mine %s%s' % (e['stage'], e['table'], e['ring'], e['what'], e['printed'], e['mine'], extra))
    if not shown:
        pr('  none')
    nj = [e for e in recs if e['cls'] == 'starred' and e['stage'] != 'R']
    if nj:
        pr('checks not judged because they hold a starred figure: %d' % len(nj))
        for e in nj:
            pr('  %-5s table %s ring %s: %s' % (e['stage'], e['table'], e['ring'], e['what']))
    pr('WRONG FIGURES (failed checks joined where one figure explains them): %d in stages A to E (A %d, rows of one entry %d, B %d of which %d fit the printed radius, C/D/E %d); in the collection %d'
       % (J['counts']['A_to_E'], J['counts']['A'], J['counts']['A1'], J['counts']['B'], J['counts']['B_by_printed_radius'], J['counts']['CDE'], J['counts']['F']))
    for w in wrong:
        pr('  %s table %s ring %s%s' % (w['stage'], w['table'], w['ring'], ('  (with %s)' % ', '.join('%s' % (c[0],) for c in w['checks'][1:])) if len(w['checks']) > 1 else ''))
    badR = [e for e in recs if e['stage'] == 'R' and e['cls'] == 'off']
    for e in badR:
        pr('  R     table %s ring %s: %s: printed %s, the ring gives %s' % (e['table'], e['ring'], e['what'], e['printed'], e['mine']))
    # H
    share = H['big_agree'] / H['big_n'] if H['big_n'] else float('nan')
    ratios.sort(); med = ratios[len(ratios) // 2] if ratios else float('nan')
    pr('H  the slide-rule differences (the %d tables that have any): printed ones: agree %d, wide %d, off %d (of them under 10: %d); blank cells: rightly blank %d, at the edge %d, left out %d; orphans %d; not judged (starred) %d'
       % (16 - len(nodiff['tables']), H['agrees'], H['wide'], H['off'], H['small_off'], H['blank_right'], H['blank_edge'], H['left_out'], H['orphan'], H['starred']))
    pr('   of %d printed differences of 10 or more, %d agree (%.3f); the middle ratio printed/exact among them %.3f' % (H['big_n'], H['big_agree'], share, med))
    pr('   added without sign: printed %.3f; exact over the cells that have a printed one %.3f; exact over every cell with an altitude %.3f' % (sp / 1000.0, se_printed / 1000.0, se_all / 1000.0))
    pr('   tables printed with no differences at all %s: %d cells, exact differences added %.4f, the largest %.2f thousandths, %d of 1.5 or more (his choice of method, not cells left out)'
       % (nodiff['tables'], nodiff['cells'], nodiff['sum_exact'] / 1000.0, nodiff['max_exact'], nodiff['over15']))
    for h in Hlist:
        pr('   %-14s table %d ring %d col %d: altitude %s, printed %s, exact %s' % (h['cls'], h['table'], h['ring'], h['col'], h['alt'], h['printed'], h['exact']))
    J['H'] = dict(H, share=share, median=med, sum_printed=sp / 1000.0, sum_exact_printed_cells=se_printed / 1000.0, sum_exact_all=se_all / 1000.0, nodiff=nodiff, list=Hlist)
    # X
    if C and len(signs) == 16 and len(X) == 16:
        if lonely:
            pr('THE ANSWER IS NOT TOLD: %d ring(s) stand in one table only; mend the typing first' % lonely)
        else:
            tx = {lab: sum(signs[n] * X[n][lab] for n in X) for lab in ('X1', 'X2', 'X3')}
            xo = sum(signs[n] * X[n]['X3'] for n in X if C['rows'][n]['obs'] == 'O')
            pr('the answer made again (sum of the sines for both observatories, signs as in his collection):')
            pr('   X0 his printed figure                                        %.3f' % X0)
            pr('   X1 from his printed sums of perpendiculars, his differences  %.3f  (%+.3f per cent)' % (tx['X1'], 100 * (tx['X1'] / X0 - 1)))
            pr('   X2 from the altitudes, his differences                       %.3f  (%+.3f per cent)' % (tx['X2'], 100 * (tx['X2'] / X0 - 1)))
            pr('   X3 from the altitudes, exact sines                           %.3f  (%+.3f per cent)' % (tx['X3'], 100 * (tx['X3'] / X0 - 1)))
            pr('   for O alone: X3 %.3f (printed %.3f); for P alone: X3 %.3f (printed %.3f)' % (xo, C['sums'].get('EFF O', 0) / 1000.0, tx['X3'] - xo, C['sums'].get('EFF P', 0) / 1000.0))
            ratio = 87522720.0 / (tx['X3'] * 500.0 / 9.0)
            pr('   Earth to hill at equal density, made again: %.0f to 1 (his 9933); 17804 against it: %.4f (his 17804/9933 = %.4f)' % (ratio, 17804.0 / ratio, 17804.0 / 9933.0))
            coll = X0 - sum(signs[n] * X[n]['printed'] for n in X)
            pr('   X0 less X3 in parts, each with the collection\'s sign (a part above nought makes HIS figure the larger); a sixth part, the collection itself (X0 less the sixteen printed sums with their signs): %+.4f' % coll)
            pr('     table sign  printed   arithmetic   rows that do   blank     no differ-  his rule less    X0 less X3')
            pr('                           and rounding not add up     cells     ences       the exact')
            T5 = [0.0] * 5
            bt = {}
            for n in range(1, 17):
                s = signs[n]; p = [s * (X[n]['printed'] - X[n]['X1']), s * (X[n]['X1'] - X[n]['X2']), s * parts[n]['blanks'], s * parts[n]['no_differences'], s * parts[n]['rule']]
                for i in range(5):
                    T5[i] += p[i]
                pr('     %2d    %s   %8.3f   %+8.4f     %+8.4f     %+8.4f  %+8.4f    %+8.4f       %+8.4f' % (n, '+' if s > 0 else '-', X[n]['printed'], p[0], p[1], p[2], p[3], p[4], sum(p)))
                bt[str(n)] = dict(sign=s, printed=X[n]['printed'], X1=X[n]['X1'], X2=X[n]['X2'], X3=X[n]['X3'], parts=p)
            pr('     all                   %+8.4f     %+8.4f     %+8.4f  %+8.4f    %+8.4f       %+8.4f   (with the collection\'s %+.4f: %+.4f; X0 - X3 = %+.4f)'
               % (T5[0], T5[1], T5[2], T5[3], T5[4], sum(T5), coll, sum(T5) + coll, X0 - tx['X3']))
            J['X'] = dict(X0=X0, X1=tx['X1'], X2=tx['X2'], X3=tx['X3'], X3_O=xo, X3_P=tx['X3'] - xo, ratio=ratio, dens=17804.0 / ratio, parts=T5 + [coll], by_table=bt)
    return J


def compare(Pa, Pb):
    """the two prints set side by side, figure by figure (from the data, after my decisions on the typings).
    A starred figure is set down as the other print has it and so is never a difference; such places are counted."""
    pr(''); pr('==== the two prints side by side')
    D = []; n = 0; ns = 0
    for kind in ('alt', 'sum'):
        for t in range(1, 17):
            A = Pa[kind].get(t); B = Pb[kind].get(t)
            if A is None or B is None:
                continue
            for k in sorted(set(A['order']) | set(B['order'])):
                ra = A['rows'].get(k); rb = B['rows'].get(k)
                if ra is None or rb is None:
                    D.append(dict(kind=kind, table=t, ring=k, what='ring in one print only', a='row' if ra else '-', b='row' if rb else '-')); continue
                if kind == 'alt':
                    pairs = [('col %d' % (j + 1), ra['a'][j], rb['a'][j], ra['astar'][j] or rb['astar'][j]) for j in range(12)]
                else:
                    pairs = [('sum of perp.', ra['S'], rb['S'], ra['Sstar'] or rb['Sstar']), ('quotient', ra['T'], rb['T'], ra['Tstar'] or rb['Tstar'])] + \
                            [('diff %d' % (j + 1), ra['d'][j], rb['d'][j], ra['dstar'][j] or rb['dstar'][j]) for j in range(12)] + [('sum of diff.', ra['D'], rb['D'], ra['Dstar'] or rb['Dstar'])]
                if not (ra['radius'].endswith('*') or rb['radius'].endswith('*')):
                    pairs.append(('radius', ra['radius'], rb['radius'], False))
                for what, x, y, st in pairs:
                    n += 1; ns += st
                    if x != y:
                        D.append(dict(kind=kind, table=t, ring=k, what=what, a=x, b=y))
            if kind == 'sum':
                for what in ('tang', 'line', 'foot', 'sines'):
                    x, xs = tot(A, what); y, ys = tot(B, what); n += 1; ns += (xs or ys)
                    if x != y:
                        D.append(dict(kind=kind, table=t, ring=None, what=what, a=x, b=y))
    pr('figures set side by side: %d (of them %d starred in one print or the other, which cannot differ); differing: %d' % (n, ns, len(D)))
    for d in D:
        pr('   %s table %d ring %s, %s: 1778 %s, 1812 %s' % (d['kind'], d['table'], d['ring'], d['what'], d['a'], d['b']))
    return dict(n=n, starred=ns, differ=D)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'count'
    P = {key: read_print(key) for key, _ in PRINTS}
    if mode == 'count':
        J = {key: count(P[key], name) for key, name in PRINTS}
        both = set(x['where'] for x in P['a1778']['stars']) & set(x['where'] for x in P['b1812']['stars'])
        pr('places starred in BOTH prints: %d %s' % (len(both), sorted(both) if both else ''))
        open(OUT + 'count.out', 'w').write('\n'.join(L) + '\n'); json.dump(J, open(OUT + 'count.json', 'w'), indent=1)
        return
    if mode == 'compare':
        J = compare(P['a1778'], P['b1812'])
        open(OUT + 'compare.out', 'w').write('\n'.join(L) + '\n'); json.dump(J, open(OUT + 'compare.json', 'w'), indent=1)
        return
    if mode == 'real':
        if not os.path.exists(HOME + 'sheet/SEALED-AT'):
            raise SystemExit('not sealed: sheet/SEALED-AT is wanting')
        if 'SCH_DATA' in os.environ:
            raise SystemExit('real mode reads data/ only')
    elif mode == 'rehearse':
        if 'SCH_DATA' not in os.environ or 'SCH_OUT' not in os.environ:
            raise SystemExit('rehearse needs SCH_DATA and SCH_OUT')
    else:
        raise SystemExit(__doc__)
    J = {}
    for key, name in PRINTS:
        count(P[key], name)
        J[key] = replay(P[key], name)
        if P[key]['stars']:
            pr(''); pr('---- the same print with every starred figure read as it stands on its face (the other reading, where I named one)')
            J[key + '_face'] = replay(read_print(key, face=True), name + ', starred figures on their face')
    J['compare'] = compare(P['a1778'], P['b1812'])
    tag = 'real' if mode == 'real' else 'rehearse'
    open(OUT + tag + '.out', 'w').write('\n'.join(L) + '\n'); json.dump(J, open(OUT + tag + '.json', 'w'), indent=1, default=str)


if __name__ == '__main__':
    main()
