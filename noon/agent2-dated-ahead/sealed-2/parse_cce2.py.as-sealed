"""parse_cce2.py VOLUME-FOLDER CATALOG-YEAR [count|rows] -- parse_cce.py MENDED AFTER THE SEAL of sheet 1 (6 December 2026), for two forms that the
score showed it had missed and that none of my four tuning volumes has:
   1925:        "5, Jan. (c) - 14; 2 c. - 19; B 648407"      a dash for a month repeated: published in the issue's own month (and received in the month of publication)
   1955, first half:  "v. 12, no. 1, Jan. 1955. (c) 27Dec54; B512345"      the issue's date in the old way, the date of publication in the new
It takes every place where a month (alone, with a year of four figures, or with two figures run on) stands as an issue's date with no day and is
followed by the copyright sign and a date in ANY of the three ways.  What sheet 1 was scored with is parse_cce.py, kept as sealed.
Two more changes, both from class checks by fresh instances: a month that follows a hyphen ("Apr.-June") is the last month of an issue of
two or three months and is not taken (the sealed parser took it: twenty of twenty such places in the 1950 volume were judged not to be
issues of one month); and where neither the issue nor its date of publication carries a year, the year is the one in the entry's line of
volume ("v. 4, 1924, nos."), if such a line stands within 400 characters before the issue, and only then the catalog's (two of twenty units
of 1925 had the catalog's year where the heading said 1924; the lead is the same either way, the weekday is not)."""
import datetime, gzip, json, re, sys
MON = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6, 'june': 6, 'jul': 7, 'july': 7, 'aug': 8, 'sep': 9, 'sept': 9, 'oct': 10, 'nov': 11, 'dec': 12, 'dee': 12}
M = r'(Jan|Feb|Mar|Apr|May|June|Jun|July|Jul|Aug|Sept|Sep|Oct|Nov|Dec|Dee)'; C = r'(?:©|\(c\)|\([cC©]\))'; S = r' {0,3}'; DASH = r'[—–-]{1,3}'
ISSUE = re.compile(r'(?<![\w.-])' + M + r'(?:(\d\d)|\.?,?' + S + r'((?:18|19)\d\d))?[.,]?' + S + C)
PUB_OLD = re.compile(r'[ .]{0,3}' + M + r'[.,:]?' + S + r'(\d{1,2})(?!\d)(?:,' + S + r'((?:18|19)\d\d))?')
PUB_NEW = re.compile(r' {0,3}(\d{1,2})' + M + r'(\d\d)?')
PUB_DASH = re.compile(r'[ .]{0,3}' + DASH + r' {0,2}(\d{1,2})(?!\d)')
VOLYEAR = re.compile(r'[vV][.,]?' + S + r'\d{1,3}[.,]?' + S + r'((?:18|19)\d\d)')
REC = re.compile(r'[ ;:,.]{0,4}2' + S + r'[cC¢]\.?' + S + r'(?:' + M + r'[.,]?' + S + r'(\d{1,2})(?!\d)(?:,' + S + r'((?:18|19)\d\d))?|' + DASH + r' {0,2}(\d{1,2})(?!\d))')
def load(folder):
    return gzip.open(folder + '/hocr_searchtext.txt.gz', 'rt', encoding='utf-8', errors='replace').read(), json.load(gzip.open(folder + '/hocr_pageindex.json.gz'))
def page_of(idx, at):
    lo, hi = 0, len(idx) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if idx[mid][1] <= at: lo = mid + 1
        else: hi = mid
    return lo
def parse(flat, year):
    rows = []; seen = 0; bad = 0
    for m in ISSUE.finditer(flat):
        im = MON[m.group(1).lower()]; iy = 1900 + int(m.group(2)) if m.group(2) else int(m.group(3)) if m.group(3) else None; e = m.end()
        a = PUB_OLD.match(flat, e); b = PUB_NEW.match(flat, e) if not a else None; d = PUB_DASH.match(flat, e) if not (a or b) else None
        if not (a or b or d): continue
        seen += 1
        if a: form = 'old' if not m.group(2) else 'mixed'; pm, pd, py = MON[a.group(1).lower()], int(a.group(2)), int(a.group(3)) if a.group(3) else None; end = a.end()
        elif b: form = 'new' if m.group(2) else 'mixed'; pd, pm, py = int(b.group(1)), MON[b.group(2).lower()], 1900 + int(b.group(3)) if b.group(3) else None; end = b.end()
        else: form = 'dash'; pm, pd, py = im, int(d.group(1)), None; end = d.end()
        if iy is None and py is None:          # no year at the issue nor at its date: the year in the entry's line of volume, if one stands shortly before
            vy = [int(x.group(1)) for x in VOLYEAR.finditer(flat, max(0, m.start() - 400), m.start())]
            if vy and abs(vy[-1] - year) <= 2: iy = vy[-1]
        if iy is None: iy = (py + 1 if py is not None and pm >= 10 and im <= 3 else py) if py is not None else year          # the issue's year: its own; else from the year of publication; else the catalog's
        if py is None: py = iy - 1 if (pm >= 10 and im <= 3) else iy          # a January number published in December belongs to the year after
        try: pub = datetime.date(py, pm, pd); first = datetime.date(iy, im, 1)
        except ValueError: bad += 1; continue
        lead = (first - pub).days; rec = None; r = REC.match(flat, end)
        if r:
            if r.group(1): rm, rd, ry = MON[r.group(1).lower()], int(r.group(2)), int(r.group(3)) if r.group(3) else None
            else: rm, rd, ry = pm, int(r.group(4)), None          # a dash: the month of publication
            if ry is None: ry = py + 1 if rm < pm - 6 else py
            try: rec = datetime.date(ry, rm, rd)
            except ValueError: rec = None
        if abs(iy - year) > 1 or not -75 <= lead <= 135: bad += 1; continue
        rows.append((form, iy, im, pub.isoformat(), lead, rec.isoformat() if rec else '-', m.start()))
    return rows, seen, bad
def parse_volume(folder, year):
    text, idx = load(folder); flat = re.sub(r'[\n\r\t]', ' ', text); rows, seen, bad = parse(flat, year)
    return [r + (page_of(idx, r[6]),) for r in rows], seen, bad, text, idx
if __name__ == '__main__':
    import collections
    year = int(sys.argv[2]); mode = sys.argv[3] if len(sys.argv) > 3 else 'count'; rows, seen, bad, text, idx = parse_volume(sys.argv[1].rstrip('/'), year)
    if mode == 'count':
        c = collections.Counter(r[0] for r in rows)
        print('%s (catalog of %d): places of the form "month (c) date" %d; kept as issues dated by one month %d (old %d, new %d, mixed %d, dash %d; with a day of receipt %d); dropped %d' % (sys.argv[1].rstrip('/').split('/')[-1], year, seen, len(rows), c['old'], c['new'], c['mixed'], c['dash'], sum(1 for r in rows if r[5] != '-'), bad))
    else:
        print('#form\tissue_year\tissue_month\tpublished\tlead_days\treceived\tat\tpage_index')
        for r in rows: print('\t'.join(str(x) for x in r))
