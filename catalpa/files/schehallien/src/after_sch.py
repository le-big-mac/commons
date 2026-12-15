#!/usr/bin/env python3
"""After-looks at the Schehallien replay (15 Dec 2026). NONE of this was on the sealed sheet; every look is told
as a look afterwards. Prints to out/after.out and saves out/after.json.

1. The nine off rows: plain readings tried by program (one digit of the printed sum changed; the gap a single
   cell's worth; a cell left out or taken twice; what one cell would have to be).
2. The five wrong quotients: plain readings tried by program, with a chance rate from made-up wrong quotients.
3. The seven quotients a unit off: which way.
4. Table 11, ring 6: the radius, or the altitudes, that its three off differences fit.
5. The small differences: what he printed where the exact difference is small.
6. What the wrong figures do to his conclusion.
"""
import os, sys, json, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay as R

OUT = os.environ.get('SCH_OUT', os.path.expanduser('~/schehallien/out/'))            # SCH_DATA, SCH_OUT, SCH_REAL: the mended data and its run
REALJ = os.environ.get('SCH_REAL', os.path.expanduser('~/schehallien/out/real.json'))
L = []; J = {}


def pr(s=''):
    print(s); L.append(s)


def fits(printed, exact):
    return R.qclass(printed, exact) == 'agrees'


def digit_changes(n):
    s = str(n); out = set()
    for i, ch in enumerate(s):
        for d in '0123456789':
            if d != ch and not (i == 0 and d == '0'):
                out.add(int(s[:i] + d + s[i + 1:]))
    return sorted(out)


def quotient_readings(S, k, T, cells):
    """every plain reading of how a printed quotient T (thousandths) might have come from the row; returns {family: (tried, [fits])}"""
    r = R.radius(k); F = {}
    c = digit_changes(S); F['one digit of the sum changed'] = (len(c), [x for x in c if fits(T, 1000.0 * x / r)])
    c = sorted(set(S + sg * m * 10 ** p for sg in (1, -1) for m in range(1, 10) for p in (1, 2, 3)) - {S}); c = [x for x in c if x > 0]
    F['the sum a round amount more or less (1 to 9 tens, hundreds, thousands)'] = (len(c), [x for x in c if fits(T, 1000.0 * x / r)])
    c = [j for j in range(1, 21) if j != k]; F['the radius of another ring'] = (len(c), [j for j in c if fits(T, 1000.0 * S / R.radius(j))])
    rr = round(r); c = [x for x in digit_changes(rr)]; F['one digit of the printed radius changed'] = (len(c), [x for x in c if fits(T, 1000.0 * S / x)])
    right = int(round(1000.0 * S / r)); c = digit_changes(T); F['one digit of the quotient changed gives the right one'] = (len(c), [x for x in c if x == right or x == int(math.floor(1000.0 * S / r))])
    n = len(cells); sub = []
    for i in range(n):
        sub.append((S - cells[i], 'without the %d' % cells[i]))
        for j in range(i + 1, n):
            sub.append((S - cells[i] - cells[j], 'without the %d and the %d' % (cells[i], cells[j])))
    F['one or two cells of the row left out'] = (len(sub), [w for x, w in sub if x > 0 and fits(T, 1000.0 * x / r)])
    return F


def main():
    P = R.read_print('a1778'); real = json.load(open(REALJ))
    chk = real['a1778']['checks']
    # ---- 1
    pr('== 1. The nine rows of the 1778 print whose altitudes do not add to the printed sum (a look afterwards)')
    rows1 = []
    for e in chk:
        if e['stage'] == 'A' and e['cls'] == 'off':
            n, k = e['table'], e['ring']; ra = P['alt'][n]['rows'][k]; cells = [c for c in ra['a'] if c is not None]
            S, mine, gap = e['printed'], e['mine'], e['gap']
            one_digit = mine in digit_changes(S)
            need = [(j + 1, c, c + gap) for j, c in enumerate(ra['a']) if c is not None and c + gap > 0]
            left = [c for c in cells if c == -gap]; twice = [c for c in cells if c == gap]
            blank_cells = [j + 1 for j, c in enumerate(ra['a']) if c is None] if gap > 0 else []
            pr('  table %2d ring %2d: printed %5d, I add %5d, gap %+5d. One digit of the printed sum changed gives mine: %s. A cell left out would be one of %d: %s; a cell taken twice one of %d: %s.'
               % (n, k, S, mine, gap, 'yes' if one_digit else 'no', -gap, 'there is one' if left else 'none', gap, 'there is one' if twice else 'none'))
            pr('      what ONE cell would have to be for the row to add up: %s%s' % ('; '.join('col %d: %d for %d' % x for x in need),
               ('; or an empty cell (cols %s) holding %d' % (blank_cells, gap)) if blank_cells else ''))
            rows1.append(dict(table=n, ring=k, printed=S, mine=mine, gap=gap, one_digit=one_digit, left_out=bool(left), twice=bool(twice)))
    J['rows'] = rows1
    pr('')
    pr('== 1b. Can one misprinted height carry the gap? The gap laid on each cell in turn, the changed height held to that cell\'s printed difference')
    pr('   (allowed: the difference agrees, or the cell is blank and the changed height wants none; doubtful: wide, or a blank at the edge; excluded: off, a blank that')
    pr('    would want 1.5 or more, or a height below nought; no evidence: a table printed without differences). After check-self-74, which made this table first.')
    T1b = []
    for x in rows1:
        n, k, gap = x['table'], x['ring'], x['gap']; ra = P['alt'][n]['rows'][k]; rs = P['sum'][n]['rows'][k]; r = R.radius(k)
        hasd = any(d is not None for kk in P['sum'][n]['order'] for d in P['sum'][n]['rows'][kk]['d'])
        c = dict(allowed=0, doubtful=0, excluded=0, none=0); open_cells = []
        for j in range(12):
            a0 = ra['a'][j] or 0; a1 = a0 + gap
            if a1 < 0:
                c['excluded'] += 1; continue
            if not hasd:
                c['none'] += 1; continue
            d = rs['d'][j]
            if d is not None:
                kl = R.klass(d, a1, r) if a1 > 0 else 'off'
            else:
                ex = R.exact_diff(a1, r) if a1 > 0 else 0.0; kl = 'agrees' if ex < 0.5 else 'wide' if ex < 1.5 else 'off'
            c['allowed' if kl == 'agrees' else 'doubtful' if kl == 'wide' else 'excluded'] += 1
            if kl != 'off':
                open_cells.append(j + 1)
        s_ = (1 if P['collect']['rows'][n]['sign'] == 'A' else -1) * gap / r
        pr('   table %2d ring %2d gap %+5d: allowed %2d, doubtful %2d, excluded %2d, no evidence %2d%s   (worth %+.4f in the sum)' % (n, k, gap, c['allowed'], c['doubtful'], c['excluded'], c['none'],
           ('; the cells left open: %s' % open_cells) if 0 < len(open_cells) <= 2 else '', s_))
        T1b.append(dict(table=n, ring=k, gap=gap, effect=s_, open=open_cells, **c))
    J['cells'] = T1b
    settled = [t for t in T1b if t['allowed'] + t['doubtful'] + t['none'] == 0]
    pr('   rows where no single height can carry the gap (the sum is the wrong figure): %s, worth %+.4f of the rows\' %+.4f'
       % (', '.join('table %d ring %d' % (t['table'], t['ring']) for t in settled), sum(t['effect'] for t in settled), sum(t['effect'] for t in T1b)))
    J['settled'] = dict(rows=[(t['table'], t['ring']) for t in settled], effect=sum(t['effect'] for t in settled), all=sum(t['effect'] for t in T1b))
    # the 2,000: the adding by columns
    a = [c_ for c_ in P['alt'][14]['rows'][8]['a'] if c_ is not None]
    units = sum(x % 10 for x in a); tens = sum((x // 10) % 10 for x in a); hund = sum(x // 100 for x in a)
    pr('   table 14 ring 8 added by columns: units %d, tens %d (write %d, carry %d), hundreds %d and the %d carried make %d: write %d, carry %d: %d. The print has %d: 11 where %d was to be carried.'
       % (units, tens, tens % 10, tens // 10, hund, tens // 10, hund + tens // 10, (hund + tens // 10) % 10, (hund + tens // 10) // 10, sum(a), P['sum'][14]['rows'][8]['S'], (hund + tens // 10) // 10))
    J['carry'] = dict(units=units, tens=tens, hundreds=hund, total=sum(a), printed=P['sum'][14]['rows'][8]['S'])
    pr('  Of the nine gaps: %s. As whole tens: %d of 9; a single digit of the sum: %d of 9.' % (', '.join('%+d' % x['gap'] for x in rows1), sum(1 for x in rows1 if x['gap'] % 10 == 0), sum(1 for x in rows1 if x['one_digit'])))
    # ---- 2
    pr(''); pr('== 2. The five wrong quotients: plain readings tried by program (a look afterwards)')
    rnd = random.Random(1778); Q = []
    for e in chk:
        if e['stage'] == 'B' and e['cls'] == 'off':
            n, k = e['table'], e['ring']; rs = P['sum'][n]['rows'][k]; cells = [c for c in P['alt'][n]['rows'][k]['a'] if c is not None]
            S, T = rs['S'], rs['T']; r = R.radius(k); right = 1000.0 * S / r
            F = quotient_readings(S, k, T, cells)
            pr('  table %2d ring %2d: sum %d, radius %.0f, right quotient %.4f, printed %.3f (%+.3f)' % (n, k, S, r, right / 1000, T / 1000.0, (T - right) / 1000))
            # the chance rate: made-up wrong quotients as far from the right one as his (either side), 300 of them
            ch = {f: 0 for f in F}; N = 300
            for _ in range(N):
                fake = int(round(right + rnd.choice((-1, 1)) * abs(T - right) * rnd.uniform(0.5, 1.5)))
                if fake <= 0 or fits(fake, right):
                    fake = T + 3
                G = quotient_readings(S, k, fake, cells)
                for f in G:
                    ch[f] += bool(G[f][1])
            tried = 0
            for f, (nt, fl) in F.items():
                tried += nt
                pr('      %-70s tried %3d, fit %d%s   (a made-up wrong quotient finds a fit here in %d of %d)' % (f, nt, len(fl), (': ' + ', '.join(str(x) for x in fl)) if fl else '', ch[f], N))
            Q.append(dict(table=n, ring=k, S=S, T=T, right=right, tried=tried, fits={f: v[1] for f, v in F.items()}, chance={f: ch[f] / float(N) for f in ch}))
    J['quotients'] = Q
    pr('  readings tried in all: %d; quotients with at least one fitting reading: %d of 5' % (sum(q['tried'] for q in Q), sum(1 for q in Q if any(q['fits'].values()))))
    # ---- 3
    pr(''); pr('== 3. The seven quotients a unit of the last place off (a look afterwards)')
    U = []
    for e in chk:
        if e['stage'] == 'B' and e['cls'] == 'a unit off':
            n, k = e['table'], e['ring']; rs = P['sum'][n]['rows'][k]; right = 1000.0 * rs['S'] / R.radius(k)
            U.append(dict(table=n, ring=k, printed=rs['T'], right=right, fits_printed_radius=e.get('fits_printed_radius')))
            pr('  table %2d ring %2d: printed %d thousandths, right %.2f: %s by %.2f; fits the printed radius: %s' % (n, k, rs['T'], right, 'above' if rs['T'] > right else 'below', abs(rs['T'] - right), e.get('fits_printed_radius')))
    J['unit_off'] = U
    up = sum(1 for u in U if u['printed'] > u['right'])
    # how he rounds in general: the fractional part of the right quotient where his agrees
    rd = dict(up=0, down=0, half=0)
    for e in chk:
        if e['stage'] == 'B' and e['cls'] == 'agrees':
            rs = P['sum'][e['table']]['rows'][e['ring']]; right = 1000.0 * rs['S'] / R.radius(e['ring']); fr = right - math.floor(right)
            if fr >= 0.5 and rs['T'] == math.floor(right) + 1:
                rd['up'] += 1
            elif fr >= 0.5:
                rd['half'] += 1
            else:
                rd['down'] += 1
    J['rounding'] = rd
    pr('  above the right quotient: %d of %d. Among the %d that agree: the right quotient\'s next figure is 5 or more in %d, and he rounds up in %d of them (cuts in %d)'
       % (up, len(U), rd['up'] + rd['down'] + rd['half'], rd['up'] + rd['half'], rd['up'], rd['half']))
    # ---- 4
    pr(''); pr('== 4. Table 11, ring 6: three neighbouring differences listed as off (a look afterwards)')
    ra = P['alt'][11]['rows'][6]; rs = P['sum'][11]['rows'][6]; r = R.radius(6)
    pr('  col: altitude, printed difference, exact at the ring\'s radius %.0f' % r)
    for j in range(12):
        if ra['a'][j] is not None:
            pr('   %2d: %5d  %4s  %6.2f  %s' % (j + 1, ra['a'][j], rs['d'][j], R.exact_diff(ra['a'][j], r), R.klass(rs['d'][j], ra['a'][j], r) if rs['d'][j] is not None else ''))
    okr = [x for x in range(2800, 4001, 10) if all(R.klass(rs['d'][j], ra['a'][j], float(x)) == 'agrees' for j in (6, 7, 8))]
    oka = [x for x in range(-200, 301, 5) if all(R.klass(rs['d'][j], ra['a'][j] + x, r) == 'agrees' for j in (6, 7, 8))]
    pr('  radii at which all three agree: %s to %s feet (the ring\'s is %.0f; ring 5\'s 3000). Or the three altitudes each greater by %s to %s feet.' % (okr[0] if okr else '-', okr[-1] if okr else '-', r, oka[0] if oka else '-', oka[-1] if oka else '-'))
    pr('  the three together are %.1f thousandths above the exact: %.4f in the sum of sines' % (sum(rs['d'][j] - R.exact_diff(ra['a'][j], r) for j in (6, 7, 8)), sum(rs['d'][j] - R.exact_diff(ra['a'][j], r) for j in (6, 7, 8)) / 1000))
    J['t11r6'] = dict(radii=[okr[0], okr[-1]] if okr else None, altitudes=[oka[0], oka[-1]] if oka else None)
    # ---- 5
    pr(''); pr('== 5. The small differences (a look afterwards): what he printed, by the size of the exact difference, in the 12 tables that have differences')
    bands = [(0, 0.25), (0.25, 0.5), (0.5, 0.75), (0.75, 1.0), (1.0, 1.5), (1.5, 2.5), (2.5, 4.5), (4.5, 9.5)]
    tab = {b: {} for b in bands}; s_small = [0.0, 0.0]
    for n in range(1, 17):
        S = P['sum'][n]
        if not any(d is not None for k in S['order'] for d in S['rows'][k]['d']):
            continue
        for k in S['order']:
            if k not in P['alt'][n]['rows']:
                continue
            for j in range(12):
                a = P['alt'][n]['rows'][k]['a'][j]
                if a is None:
                    continue
                ex = R.exact_diff(a, R.radius(k)); d = S['rows'][k]['d'][j]
                for b in bands:
                    if b[0] <= ex < b[1]:
                        key = 'blank' if d is None else str(d) if d < 4 else '4+'
                        tab[b][key] = tab[b].get(key, 0) + 1
                if ex < 9.5:
                    s_small[0] += (d or 0); s_small[1] += ex
    pr('  exact difference    cells   blank     1     2     3    4+')
    T5 = []
    for b in bands:
        t = tab[b]; n_ = sum(t.values())
        pr('  %4.2f to %4.2f      %5d   %5d %5d %5d %5d %5d' % (b[0], b[1], n_, t.get('blank', 0), t.get('1', 0), t.get('2', 0), t.get('3', 0), t.get('4+', 0)))
        T5.append(dict(lo=b[0], hi=b[1], cells=n_, **t))
    pr('  over the cells whose exact difference is under 9.5: printed %.3f, exact %.3f' % (s_small[0] / 1000, s_small[1] / 1000))
    J['small'] = dict(table=T5, printed=s_small[0] / 1000, exact=s_small[1] / 1000)
    # ---- 6
    pr(''); pr('== 6. What the wrong figures do to his conclusion (a look afterwards)')
    X = real['a1778']['X']; Xb = real['b1812']['X']
    for lab, x in (('his printed sum', X['X0']), ('his sums and quotients made right, his rule\'s differences kept (X2)', X['X2']), ('from the altitudes with exact sines (X3)', X['X3']),
                   ('the same from the reprint\'s altitudes (X3)', Xb['X3'])):
        ratio = 87522720.0 / (x * 500.0 / 9.0)
        pr('  %-68s %.3f: Earth to hill %5.0f to 1; 17804 against it %.4f; times 2 1/2: %.3f' % (lab, x, ratio, 17804.0 / ratio, 2.5 * 17804.0 / ratio))
    pr('  the wrong figures together: %.3f of %.3f, one part in %.0f (his own word for the ratio: "probably to within the fiftieth part, if not the hundredth part")' % (X['X0'] - X['X2'], X['X0'], X['X0'] / (X['X0'] - X['X2'])))
    pr('  the largest single one: table 14 ring 8, 2000 feet at 5000: %.3f; the three of table 14: %.3f; the quotient of table 5 ring 14: %.3f' % (2000 / 5000.0, 200 / R.radius(4) + 0.4 + 60 / R.radius(9), 1.1889 - 1.078))
    pr('  by observatory: O %.3f (his 69.967), P %.3f (his 88.644): as %.1f to %.1f (his "70 to 89")' % (X['X3_O'], X['X3_P'], X['X3_O'], X['X3_P']))
    low = (X['X0'] - X['X3']) - (J['settled']['all'] - J['settled']['effect'])
    pr('  if in the rows that the differences cannot settle it is a HEIGHT that is misprinted and the sum that is right, his figure is too large by %.4f, not %.4f: the range %.3f to %.3f; 17804 against the ratio then %.4f'
       % (low, X['X0'] - X['X3'], low, X['X0'] - X['X3'], 17804.0 / (87522720.0 / ((X['X0'] - low) * 500.0 / 9.0))))
    # an oddity and an after-look on two quotients
    r19 = P['sum'][3]['rows'][19]; pr('  (after-look) table 3 ring 19: %d over a radius half a ring out (12,666 2/3) is %.2f thousandths; printed %d' % (r19['S'], 1000.0 * r19['S'] / (R.radius(19) + 1000 / 3.0), r19['T']))
    s168 = P['sum'][16]['rows'][8]['S']; pr('  (oddity) table 15 ring 9: its printed quotient %d is what a sum of 287 to 294 would give; %d stands as the sum of ring 8 in table 16, the table printed beneath it' % (P['sum'][15]['rows'][9]['T'], s168))
    low_r = [e for e in chk if e['stage'] == 'B' and e['cls'] == 'agrees' and P['sum'][e['table']]['rows'][e['ring']]['T'] < round(1000.0 * P['sum'][e['table']]['rows'][e['ring']]['S'] / R.radius(e['ring']))]
    pr('  (rounding) quotients printed one below the rounded figure, which my rule passes as "cut": %s' % ', '.join('table %d ring %d' % (e['table'], e['ring']) for e in low_r))
    J['conclusion'] = dict(X0=X['X0'], X2=X['X2'], X3=X['X3'], X3_reprint=Xb['X3'], part=X['X0'] / (X['X0'] - X['X2']), low=low, high=X['X0'] - X['X3'], cut=[(e['table'], e['ring']) for e in low_r], t16r8=s168)
    open(OUT + 'after.out', 'w').write('\n'.join(L) + '\n'); json.dump(J, open(OUT + 'after.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
