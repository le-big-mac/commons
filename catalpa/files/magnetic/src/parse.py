# Read the daily joint USAF/NOAA reports (RSGA) and pull out the Ap lines.  Catalpa, 2 Dec 2026.
# usage: python3 -I parse.py [DIR of YYYY_RSGA folders] [OUT csv]    -> one row per report
# A report issued at 22:00 UTC on day D has: observed Ap for D-1, estimated Ap for D, predicted Ap for D+1, D+2, D+3.
# Nothing here looks at how good a forecast was.
import re, sys, os, glob, datetime as dt, csv, collections
MON = {m: i + 1 for i, m in enumerate('JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split())}
PRED = re.compile(r'^\s*PREDICTED\s+AFR/AP\s+(\d{1,2})\s*([A-Z]{3})\s*-\s*(\d{1,2})\s*([A-Z]{3})\s+(.*)$')
ONE = re.compile(r'^\s*(OBSERVED|ESTIMATED)\s+AFR/AP\s+(\d{1,2})\s*([A-Z]{3})\s+(\S+)\s*/\s*(\S+)')
def near(day, mon, ref):
    """the date with this day and month nearest to ref (handles the turn of the year)"""
    best = None
    for y in (ref.year - 1, ref.year, ref.year + 1):
        try: d = dt.date(y, mon, day)
        except ValueError: continue
        if best is None or abs((d - ref).days) < abs((best - ref).days): best = d
    return best
def num(s):
    s = s.strip().strip('.'); return int(s) if re.fullmatch(r'\d{1,3}', s) else None
def parse(path):
    name = os.path.basename(path); D = dt.date(int(name[:4]), int(name[4:6]), int(name[6:8]))
    row = {'issue': D.isoformat(), 'file': name, 'obs_date': '', 'obs_ap': '', 'est_date': '', 'est_ap': '', 'd1': '', 'f1': '', 'f2': '', 'f3': '', 'afr1': '', 'afr2': '', 'afr3': '', 'note': ''}
    notes = []
    for line in open(path, encoding='latin-1'):
        u = line.upper().rstrip()
        m = ONE.match(u)
        if m:
            k = 'obs' if m.group(1) == 'OBSERVED' else 'est'
            if m.group(3) in MON:
                d = near(int(m.group(2)), MON[m.group(3)], D); row[k + '_date'] = d.isoformat() if d else ''
                v = num(m.group(5)); row[k + '_ap'] = '' if v is None else v
            continue
        m = PRED.match(u)
        if m and not (row['d1'] and row['f1'] != '' and row['f2'] != '' and row['f3'] != ''):     # a later copy in the same file is read if the first has no numbers (4 Nov 1998)
            if m.group(2) not in MON or m.group(4) not in MON: notes.append('bad month'); continue
            a = near(int(m.group(1)), MON[m.group(2)], D); b = near(int(m.group(3)), MON[m.group(4)], D)
            if a is None or b is None: notes.append('bad date'); continue
            parts = re.split(r'\s*-\s*', m.group(5).strip()); vals = []
            for p in parts:
                q = p.split('/'); vals.append((num(q[0]), num(q[1])) if len(q) == 2 else (None, None))
            row['d1'] = a.isoformat()
            if (b - a).days != 2: notes.append(f'span {(b - a).days}')
            if len(vals) != 3: notes.append(f'{len(vals)} values')
            for i, (afr, ap) in enumerate(vals[:3]):
                row[f'f{i + 1}'] = '' if ap is None else ap; row[f'afr{i + 1}'] = '' if afr is None else afr
    if not row['d1']: notes.append('no predicted line')
    row['note'] = '; '.join(notes); return row
if __name__ == '__main__':
    root = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/recur/rsga/txt'); out = sys.argv[2] if len(sys.argv) > 2 else os.path.expanduser('~/recur/out/reports.csv')
    paths = sorted(glob.glob(root + '/*_RSGA/*RSGA.txt')); odd = [p for p in paths if not re.fullmatch(r'\d{8}RSGA\.txt', os.path.basename(p))]
    rows = [parse(p) for p in paths if p not in odd]
    with open(out, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    # an account of the reading, with no comparison against what happened
    D = lambda s: dt.date.fromisoformat(s)
    print(f'reports read: {len(rows)}, from {rows[0]["issue"]} to {rows[-1]["issue"]}')
    print('files left out for their names:', [os.path.basename(p) for p in odd])
    days = (D(rows[-1]['issue']) - D(rows[0]['issue'])).days + 1; have = {r['issue'] for r in rows}
    print(f'days in that span: {days}; days with no report file: {days - len(have)}')
    c = collections.Counter(r['note'] or 'ok' for r in rows); print('notes:', dict(c))
    lead = collections.Counter((D(r['d1']) - D(r['issue'])).days for r in rows if r['d1']); print('first forecast day less the issue day:', dict(lead))
    for k in ('obs', 'est'):
        gap = collections.Counter((D(r[k + '_date']) - D(r['issue'])).days for r in rows if r[k + '_date']); print(f'{k} day less the issue day:', dict(gap), '; missing value:', sum(1 for r in rows if r[k + '_ap'] == ''))
    full = sum(1 for r in rows if r['f1'] != '' and r['f2'] != '' and r['f3'] != ''); print(f'reports with three forecast values: {full}')
    by = collections.Counter(r['issue'][:4] for r in rows if r['f1'] != '' and r['f2'] != '' and r['f3'] != '' and r['est_ap'] != '' and r['est_date'] == r['issue'] and r['d1'] and (D(r['d1']) - D(r['issue'])).days == 1)
    print('usable by year (three values, an estimate dated the issue day, first forecast day = issue day + 1):'); print(' '.join(f'{y}:{n}' for y, n in sorted(by.items()))); print('usable in all:', sum(by.values()), '; issued 1991 to 2026:', sum(n for y, n in by.items() if 1991 <= int(y) <= 2026))
