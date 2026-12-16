#!/usr/bin/env python3
"""Turn the gathered typing of Maskelyne's tables into one table of observations, data/obs.tsv.
usage: todata.py            writes data/obs.tsv and data/starlist.tsv from the grey copy's typing (copy c)
       todata.py check      the same, nothing written
       todata.py compare    what this program READS from each copy's typing, set side by side observation by
                            observation (side, page, row, face, month, day, micrometer in parts, colons, point):
                            written to type/compare-read.out. gather.py compares the typed strings with stops, commas
                            and spaces taken out; this compares the numbers, so a stop that divides revolutions from
                            parts in one typing and not in the other shows here.

What is carried, by his own note under the table ("The revolution, though not repeated, is supposed to continue the
same as in the first observation of the star"): within one star's row and one face, the month, the letter N or S
and the revolutions go on from the first observation. The constellation goes on from the last row that names one.
Decisions of mine on what the two typings left open are in type/decisions.tsv:
    page  row  what(name|limb|obsN.date|obsN.reading)  value   # why
Nothing is reckoned here beyond turning "S 1.35,4" into -1 revolution 35.4 parts."""
import os, re, sys, json

HOME = os.path.expanduser('~/maskelyne/')
MONTHS = dict(jul=7, aug=8, sep=9, oct=10, nov=11, jun=6)
CON = {'cassiopeae': 'Cas', 'ursae major': 'UMa', 'draconis': 'Dra', 'cygni': 'Cyg', 'cephei': 'Cep'}
GREEK = ('alpha', 'beta', 'gamma', 'delta', 'epsilon', 'zeta', 'eta', 'theta', 'iota', 'kappa', 'lambda', 'mu', 'nu', 'xi', 'omicron', 'pi', 'rho', 'sigma', 'tau', 'upsilon', 'phi', 'chi', 'psi', 'omega')


def decisions():
    D = {}
    p = HOME + 'type/decisions.tsv'
    if os.path.exists(p):
        for line in open(p, encoding='utf-8'):
            body = line.split('#')[0].rstrip('\n')
            if body.strip():
                w = [x.strip() for x in body.split('\t')]
                D[(w[0], w[1], w[2])] = w[3]
    return D


def parse_name(raw, con):
    """-> (flamsteed number or '', greek letter or '', constellation)"""
    s = raw.lower().replace('?', '').replace('.', ' ').strip()
    for k, v in CON.items():
        if k in s:
            con = v; s = s.replace(k, ' ')
    w = s.split(); num = ''; let = ''
    for x in w:
        if x.isdigit():
            num = x
        elif x in GREEK:
            let = x
    return num, let, con


def parse_reading(raw):
    """-> (letter or '', revolutions or None, parts, colons) or None"""
    s = raw.strip()
    m = re.match(r'^([NS])?\s*(?:(\d)\s*[. ]\s*)?(\d{1,2})\s*[,.]\s*(\d)\s*(:*)\s*(:*)$', s)
    if not m:
        return None
    return m.group(1) or '', (int(m.group(2)) if m.group(2) is not None else None), int(m.group(3)) + int(m.group(4)) / 10.0, len(m.group(5)) + len(m.group(6))


def parse_date(raw):
    s = raw.lower().replace(',', '.').replace(':', '').strip().rstrip('.')
    m = re.match(r'^([a-z]+)\.?\s*(\d{1,2})$', s)
    if m:
        return MONTHS.get(m.group(1)[:3]), int(m.group(2))
    m = re.match(r'^(\d{1,2})$', s)
    if m:
        return None, int(m.group(1))
    return None, None


def build(G, Ga, D):
    """G: the typing that is read; Ga: the other one (its names are held against G's). -> rows, stars, notes, open, used"""
    used = set(); open_ = []; notes = []; rows = []; stars = {}
    for side in ('South', 'North'):
        con = None
        for page in sorted(G, key=int):
            g = G[page]
            if side.lower() not in g['side'].lower() or not g['stars']:
                continue
            faces = [f[0].upper() for f in g['faces']]
            assert sorted(faces) == ['E', 'W'], (page, g['faces'])
            for i, st in enumerate(g['stars'], 1):
                name = D.get((page, str(i), 'name'), st['name']); limb = D.get((page, str(i), 'limb'), st['limb'])
                for k in ((page, str(i), 'name'), (page, str(i), 'limb')):
                    if k in D:
                        used.add(k)
                a_name = Ga[page]['stars'][i - 1]['name']
                if '?' in name or (a_name.lower().replace('.', '').replace('?', '').split() != st['name'].lower().replace('.', '').replace('?', '').split() and (page, str(i), 'name') not in D):
                    open_.append('p. %s row %d: the name is open: a "%s", c "%s"' % (page, i, a_name, st['name']))
                num, let, con = parse_name(name, con)
                if con is None or not (num or let):
                    open_.append('p. %s row %d: no star can be made of "%s"' % (page, i, name)); continue
                m = re.match(r'^(\d+)\s*([NS])$', limb.strip())
                if not m:
                    open_.append('p. %s row %d: limb "%s"' % (page, i, limb)); continue
                limbv = int(m.group(1)) * (1 if m.group(2) == 'N' else -1)
                label = ('%s %s %s' % (num, let, con)).strip().replace('  ', ' ')
                key = (num, let, con)
                if key in stars and stars[key]['limb'] != limbv:
                    open_.append('p. %s row %d: %s has limb %s here and %s before' % (page, i, label, limbv, stars[key]['limb']))
                stars.setdefault(key, dict(label=label, limb=limbv, num=num, let=let, con=con))
                for col in ('1', '2'):
                    first = None; month = None; lastday = None
                    limbc = limbv
                    if (page, str(i), 'limb.col' + col) in D:        # a point on the limb that holds for one face of the row only
                        limbc = int(D[(page, str(i), 'limb.col' + col)]); used.add((page, str(i), 'limb.col' + col))
                    for j, o in enumerate([o for o in st['obs'] if o['col'] == col], 1):
                        jj = st['obs'].index(o) + 1
                        date = D.get((page, str(i), 'obs%d.date' % jj), o['date']); reading = D.get((page, str(i), 'obs%d.reading' % jj), o['reading'])
                        for k in ((page, str(i), 'obs%d.date' % jj), (page, str(i), 'obs%d.reading' % jj)):
                            if k in D:
                                used.add(k)
                        mo, day = parse_date(date); pr = parse_reading(reading)
                        if day is None or pr is None or '?' in date + reading:
                            open_.append('p. %s row %d (%s) obs %d: cannot read "%s | %s"' % (page, i, label, jj, date, reading)); continue
                        if mo is not None:
                            month = mo
                        elif month is None:
                            open_.append('p. %s row %d (%s) obs %d: no month to carry for "%s"' % (page, i, label, jj, date)); continue
                        elif lastday is not None and day < lastday:
                            month += 1; notes.append('p. %s row %d (%s) obs %d: day %d after day %d with no month printed: taken as the next month' % (page, i, label, jj, day, lastday))
                        lastday = day
                        letter, rev, parts, colons = pr
                        if first is None:
                            if not letter and (rev or parts):
                                notes.append('p. %s row %d (%s) obs %d: the first reading of its face has no letter: "%s"; taken as it stands with N' % (page, i, label, jj, reading))
                            first = dict(letter=letter or 'N', rev=rev or 0, total=(rev or 0) * 41 + parts)
                            sgn = 1 if first['letter'] == 'N' else -1; rv = rev or 0
                        else:
                            sgn = (1 if letter == 'N' else -1) if letter else (1 if first['letter'] == 'N' else -1)
                            if rev is not None:
                                rv = rev
                            elif letter and letter != first['letter']:
                                rv = 0                       # a new letter with no revolutions: the star has gone to the other side of the point
                            else:
                                cands = [r for r in (first['rev'] - 1, first['rev'], first['rev'] + 1) if r >= 0]
                                rv = min(cands, key=lambda r: abs(r * 41 + parts - first['total']))
                                if rv != first['rev']:
                                    notes.append('p. %s row %d (%s) obs %d: "%s" after a first reading of %d rev %.1f: taken as %d rev (nearest)' % (page, i, label, jj, reading, first['rev'], first['total'] - first['rev'] * 41, rv))
                        rows.append(dict(side=side[0], page=page, row=i, n=j, star=label, limb=limbc, face=faces[int(col) - 1], month=month, day=day, mic=sgn * (rv * 41 + parts),
                                         colons=colons, raw='%s | %s' % (date, reading)))
    return rows, stars, notes, open_, used


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    Gc = json.load(open(HOME + 'type/gathered-c.json')); Ga = json.load(open(HOME + 'type/gathered-a.json'))
    D = decisions()
    rows, stars, notes, open_, used = build(Gc, Ga, D)
    for k in D:
        if k not in used:
            open_.append('a decision that fits nothing: %s' % (k,))
    print('star rows: %d south, %d north; stars: %d; observations: %d (south %d, north %d); marked with colons: %d'
          % (len(set((r['page'], r['row']) for r in rows if r['side'] == 'S')), len(set((r['page'], r['row']) for r in rows if r['side'] == 'N')), len(stars), len(rows),
             sum(1 for r in rows if r['side'] == 'S'), sum(1 for r in rows if r['side'] == 'N'), sum(1 for r in rows if r['colons'])))
    print('carried or chosen, %d cases:' % len(notes))
    for n in notes:
        print('   ' + n)
    print('still open: %d' % len(open_))
    for o in open_:
        print('   ' + o)
    if mode == 'compare':
        rows_a, stars_a, notes_a, open_a, used_a = build(Ga, Gc, D)
        L = ['what todata.py reads from each typing, observation by observation (copy c = the grey scan, copy a = the two-tone scan)',
             'observations read: c %d, a %d; still open: c %d, a %d' % (len(rows), len(rows_a), len(open_), len(open_a))]
        for o in open_a:
            L.append('   open in a: ' + o)
        key = lambda r: (r['side'], r['page'], r['row'], r['face'], r['n'])
        A = {key(r): r for r in rows_a}; C = {key(r): r for r in rows}; nd = 0
        for k in sorted(set(A) | set(C)):
            a, c = A.get(k), C.get(k)
            if a is None or c is None:
                L.append('   %s: in one typing only: c %s  a %s' % (k, c and c['raw'], a and a['raw'])); nd += 1; continue
            diff = [f for f in ('star', 'limb', 'month', 'day', 'mic', 'colons') if (abs(a[f] - c[f]) > 1e-9 if f == 'mic' else a[f] != c[f])]
            if diff:
                L.append('   p. %s row %d %s face %s obs %d: differ in %s: c "%s" -> %s  a "%s" -> %s' % (k[1], k[2], c['star'], k[3], k[4], ', '.join(diff), c['raw'], [c[f] for f in diff], a['raw'], [a[f] for f in diff])); nd += 1
        L.append('observations in which the two typings are READ differently (star, point, month, day, micrometer or colons): %d of %d' % (nd, len(set(A) | set(C))))
        # the places where the typed strings differ, however slightly, one by one
        ns = 0
        for k in sorted(set(A) & set(C)):
            if A[k]['raw'] != C[k]['raw']:
                ns += 1; L.append('   strings differ, numbers %s: p. %s row %d %s face %s obs %d: c "%s"  a "%s"  (read: %s rev-and-parts %.1f, colons %d)' % ('the same' if abs(A[k]['mic'] - C[k]['mic']) < 1e-9 and A[k]['day'] == C[k]['day'] and A[k]['month'] == C[k]['month'] else 'DIFFER', k[1], k[2], C[k]['star'], k[3], k[4], C[k]['raw'], A[k]['raw'], '%d-%02d' % (C[k]['month'], C[k]['day']), C[k]['mic'], C[k]['colons']))
        L.append('typed strings that differ in any character: %d' % ns)
        # the letter N or S changing within one face of a row; a later reading with no letter after such a change
        L.append('rows of one face in which the letter changes (copy c):')
        nl = 0; byface = {}
        for r in rows:
            byface.setdefault((r['side'], r['page'], r['row'], r['face']), []).append(r)
        for k, rs in sorted(byface.items()):
            lets = [re.match(r'^.*\| *([NS])?', r['raw']).group(1) for r in rs]
            if len(set(l for l in lets if l)) > 1:
                nl += 1; after = any(l is None for l in lets[[i for i, l in enumerate(lets) if l and l != lets[0]][0]:])
                L.append('   p. %s row %d %s face %s: %s%s' % (k[1], k[2], rs[0]['star'], k[3], ' ; '.join(r['raw'] for r in rs), '   A LATER READING HAS NO LETTER (taken with the FIRST letter)' if after else ''))
        L.append('such rows: %d' % nl)
        bad = []
        for G in (Gc, Ga):
            for page in G:
                for st in G[page]['stars']:
                    for o in st['obs']:
                        m = re.match(r'^([A-Za-z]+)', o['date'].strip())
                        if m and m.group(1)[:3].lower() not in MONTHS:
                            bad.append((page, st['name'], o['date']))
        L.append('dates whose month word is not a known month (both typings): %d %s' % (len(bad), bad if bad else ''))
        open(HOME + 'type/compare-read.out', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('\n'.join(L)); return
    check = mode == 'check'
    if not check and not open_:
        with open(HOME + 'data/obs.tsv', 'w', encoding='utf-8') as f:
            f.write('side\tpage\trow\tstar\tlimb\tface\tmonth\tday\tmic\tcolons\traw\n')
            for r in rows:
                f.write('%s\t%s\t%d\t%s\t%d\t%s\t%d\t%d\t%.1f\t%d\t%s\n' % (r['side'], r['page'], r['row'], r['star'], r['limb'], r['face'], r['month'], r['day'], r['mic'], r['colons'], r['raw']))
        with open(HOME + 'data/starlist.tsv', 'w', encoding='utf-8') as f:
            f.write('star\tlimb\tnumber\tletter\tcon\n')
            for k, s in stars.items():
                f.write('%s\t%d\t%s\t%s\t%s\n' % (s['label'], s['limb'], s['num'], s['let'], s['con']))
        print('written: data/obs.tsv, data/starlist.tsv')


if __name__ == '__main__':
    main()
