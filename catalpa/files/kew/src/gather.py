#!/usr/bin/env python3
"""gather.py: the two typings of each page of Auwers's first table (PDF 666 to 671) and of his equations of condition (PDF 674 to 676)
compared figure by figure; rows held to their own arithmetic (observed less reckoned = B.-R.). Writes type/compare.out, and, when no
figure is open, data/table1.tsv and data/eq.tsv. Remarks are kept from the first typing (they are not compared as figures).
usage: gather.py"""
import os, re, sys
H = os.path.expanduser; HH = H('~/kew/'); out = []
def P(s=''): out.append(s)
def num(t):
    """a figure of seconds as printed: sign, optional minutes, seconds with decimals; a footnote mark is dropped. None if empty or unread"""
    t = t.replace('*', '').replace("''", '').replace('"', '').replace(' ', '').replace('−', '-').replace('—', '-')
    if t in ('', '-') or '?' in t: return None
    m = re.fullmatch(r"([-+]?)(?:(\d+)')?(\d+(?:\.\d+)?)", t)
    if not m: return 'BAD'
    v = (int(m.group(2)) * 60 if m.group(2) else 0) + float(m.group(3))
    return -v if m.group(1) == '-' else v
def rows(desk):
    L = []
    for line in open(HH + 'desks/' + desk + '/reply.txt', encoding='utf-8', errors='replace'):
        c = [x.strip() for x in line.rstrip('\n').split('|')]
        if c[0] in ('R', 'HEAD'): L.append(c)
    return L
MON = {'Jan': 1, 'Febr': 2, 'Feb': 2, 'März': 3, 'Maerz': 3, 'Marz': 3, 'April': 4, 'Mai': 5, 'Juni': 6, 'Juli': 7, 'Aug': 8, 'Sept': 9, 'Oct': 10, 'Nov': 11, 'Dec': 12, 'Januar': 1, 'Februar': 2, 'August': 8, 'September': 9, 'October': 10, 'November': 11, 'December': 12, 'Decemb': 12, 'Novemb': 11, 'Octob': 10}
def mon(t): return MON.get(t.strip('.').strip(), None)
STAR = lambda t: ('G' if 'Drac' in t else 'TP' if 'Pers' in t else 'C35' if 'Camel' in t else 'AU' if 'Urs' in t else 'S1' if '51' in t and '2115' in t else 'S2' if '2141' in t else t)
open_ = 0
# ---- table 1
T1 = []; y = mo = st = dd = None; ditto = 0
for page in range(666, 672):
    a, b = rows('t%da' % page), rows('t%db' % page)
    if len(a) != len(b): P('TABLE p. %d: %d and %d lines: OPEN' % (page, len(a), len(b))); open_ += 1; continue
    nd = 0
    for i, (ra, rb) in enumerate(zip(a, b)):
        # two things of form that are not figures: a full stop after the day; and the year 1869 of the page's running head, which one typist
        # took for the table's year on PDF 667 (the table's years are 1725 to 1727)
        yr = lambda t: '-' if t.strip() == '1869' else t.strip()
        fa = [yr(ra[1]), ra[2], ra[3].replace('*', '').rstrip('.'), ra[4]] + [num(x) for x in ra[5:8]]; fb = [yr(rb[1]), rb[2], rb[3].replace('*', '').rstrip('.'), rb[4]] + [num(x) for x in rb[5:8]]
        ka = [fa[0], mon(fa[1]) if fa[1] != '-' else None, fa[2], (STAR(fa[3]) if fa[3] not in ('"', '„', '»', '-') else '"')] + fa[4:]; kb = [fb[0], mon(fb[1]) if fb[1] != '-' else None, fb[2], (STAR(fb[3]) if fb[3] not in ('"', '„', '»', '-') else '"')] + fb[4:]
        if ka != kb or 'BAD' in ka: nd += 1; open_ += 1; P('TABLE p. %d line %d: the typings differ or cannot be read: %s || %s' % (page, i + 1, ' | '.join(ra[1:8]), ' | '.join(rb[1:8])))
        if ka[0] != '-': y = int(ka[0])
        if ka[1] is not None: mo = ka[1]
        if ka[3] != '"': st = ka[3]
        # a stroke in the column of the day is the print's "the same day as the line above" (22 to 24 April 1726: three stars a night): carried down
        if ka[2] != '-': dd = ka[2]
        else: ditto += 1
        T1.append(dict(page=page, line=i + 1, y=y, m=mo, d=dd, star=st, beob=ka[4], ber=ka[5], br=ka[6], rem=ra[8] if len(ra) > 8 else '-'))
    P('TABLE p. %d: %d lines, figures that differ %d' % (page, len(a), nd))
P('TABLE: %d rows have a stroke for the day (the day of the line above carried down)' % ditto)
bad = 0
for r in T1:
    if r['beob'] is not None and r['ber'] is not None and r['br'] is not None and abs(r['beob'] - r['ber'] - r['br']) > 0.0151:
        bad += 1; P('TABLE arithmetic: p. %d line %d (%s %d %d %s): observed %.2f less reckoned %.2f is %.2f, printed B.-R. %.2f' % (r['page'], r['line'], r['star'], r['y'], r['m'], r['d'], r['beob'], r['ber'], r['beob'] - r['ber'], r['br']))
import collections
P('TABLE: %d rows; by star %s; rows with all three figures %d, of them not adding up %d' % (len(T1), dict(collections.Counter(r['star'] for r in T1)), sum(r['beob'] is not None and r['ber'] is not None and r['br'] is not None for r in T1), bad))
# ---- the equations
EQ = []; y = mo = st = None
for page in range(674, 677):
    a, b = rows('e%da' % page), rows('e%db' % page)
    if len(a) != len(b): P('EQUATIONS p. %d: %d and %d lines: OPEN' % (page, len(a), len(b))); open_ += 1; continue
    nd = 0; k = 0
    for ra, rb in zip(a, b):
        if ra[0] == 'HEAD' or rb[0] == 'HEAD':
            if ra[0] != rb[0]: open_ += 1; P('EQUATIONS p. %d: a heading in one typing only: OPEN' % page)
            st = STAR(ra[1]); y = mo = None; continue
        k += 1; fa = [ra[1], mon(ra[2]) if ra[2] != '-' else None, ra[3]] + [num(x) for x in ra[4:8]] + [ra[8]]; fb = [rb[1], mon(rb[2]) if rb[2] != '-' else None, rb[3]] + [num(x) for x in rb[4:8]] + [rb[8]]
        if fa != fb or 'BAD' in fa: nd += 1; open_ += 1; P('EQUATIONS p. %d line %d: the typings differ or cannot be read: %s || %s' % (page, k, ' | '.join(ra[1:]), ' | '.join(rb[1:])))
        if fa[0] != '-': y = int(fa[0])
        if fa[1] is not None: mo = fa[1]
        w = {'1': 1.0, '1/2': 0.5, '1/4': 0.25, '0': 0.0, '-': 1.0, '3/4': 0.75}.get(fa[7], None)
        if w is None: open_ += 1; P('EQUATIONS p. %d line %d: a weight I cannot read: %s' % (page, k, fa[7]))
        EQ.append(dict(page=page, line=k, star=st, y=y, m=mo, d=fa[2], n=fa[3], b=fa[4], c=fa[5], tau=fa[6], w=w, wtxt=fa[7]))
    P('EQUATIONS p. %d: %d lines, figures that differ %d' % (page, k, nd))
P('EQUATIONS: %d rows; by star %s; weights %s' % (len(EQ), dict(collections.Counter(r['star'] for r in EQ)), dict(collections.Counter(r['wtxt'] for r in EQ))))
# ---- the two tables against each other: the equations' n against the table's B.-R., star by star in order
for S in ('G', 'C35', 'AU'):
    t = [r for r in T1 if r['star'] == S and r['br'] is not None]; e = [r for r in EQ if r['star'] == S]
    if len(t) != len(e): P('JOIN %s: %d rows of the table with a B.-R., %d equations: not joined by count' % (S, len(t), len(e))); continue
    dn = [e_['n'] - t_['br'] for t_, e_ in zip(t, e)]; days = sum(1 for t_, e_ in zip(t, e) if str(t_['d']) != str(e_['d']) or t_['m'] != e_['m'])
    for t_, e_ in zip(t, e):
        if abs(e_['n'] - t_['br']) > 0.045: P('   JOIN %s: the table %d %d %s B.-R. %+.2f (observed %s, reckoned %s) against the equation %d %d %s n %+.2f' % (S, t_['y'], t_['m'], t_['d'], t_['br'], t_['beob'], t_['ber'], e_['y'], e_['m'], e_['d'], e_['n']))
    P('JOIN %s: %d rows; n less B.-R.: from %+.3f to %+.3f; the day differs between the table and the equations in %d rows' % (S, len(t), min(dn), max(dn), days))
P('OPEN FIGURES: %d' % open_)
os.makedirs(HH + 'type', exist_ok=True); open(HH + 'type/compare.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
if open_ == 0:
    f = lambda v: '' if v is None else ('%.3f' % v)
    with open(HH + 'data/table1.tsv', 'w') as o:
        o.write('# Auwers 1869, his first table of the Kew observations (printed pp. 618 to 623): PDF page, line, year, month, day as printed (old style; "partly civil"), star (G gamma Draconis, TP tau Persei, C35 35 Camelopardi, AU the star in Ursa Major, S1 and S2 the two small stars), southern distance observed, reckoned, B.-R. (seconds at 16.973 to the turn), remarks\n')
        for r in T1: o.write('\t'.join([str(r['page']), str(r['line']), str(r['y']), str(r['m']), str(r['d']), r['star'], f(r['beob']), f(r['ber']), f(r['br']), r['rem']]) + '\n')
    with open(HH + 'data/eq.tsv', 'w') as o:
        o.write('# Auwers 1869, his equations of condition (printed pp. 626 to 628): PDF page, line, star, year, month, day (old style, "all by astronomical reckoning"), n, b, c, tau, weight\n')
        for r in EQ: o.write('\t'.join([str(r['page']), str(r['line']), r['star'], str(r['y']), str(r['m']), str(r['d']), f(r['n']), f(r['b']), f(r['c']), f(r['tau']), '%.2f' % r['w']]) + '\n')
    print('written: data/table1.tsv, data/eq.tsv')
