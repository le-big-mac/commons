"""parse_cce.py TEXT-FILE CATALOG-YEAR [count|rows] -- issues dated by a single month, with the date of publication claimed for copyright, out of the
machine-read text of one volume of the Catalog of Copyright Entries, Part 2 (Periodicals).  Title-free: it takes every place where a month (with
or without a year) is followed by the copyright sign and a full date, whatever the columns do.
   1909-1931:  "v. 80, no. 1, Jan., 1912. (c) Dec. 23, 1911; 2 c. Dec. 26, 1911; B 250406."     (also the day the two copies were received)
   1934-1947:  "Jan. (c) Dec. 15, 1936; B 320936."   "Mar. (c) Feb. 15; B 329586."               (the year left out when it is the volume's)
   1950s-1977: "1, Jan68. (c) 28Dec67; B395618"      "2, Feb68. (c) 30Jan; B401676."             (the year left out when it is the issue's)
An issue with a day in its date (a weekly: "Jan. 10. (c) Jan. 8"; "5Apr68. (c) 30Mar") is not taken, nor one dated by two months or a season.
With "count" it prints only how many it finds (the first use, on volumes that will not be scored: no value is shown)."""
import datetime, re, sys
MON = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6, 'june': 6, 'jul': 7, 'july': 7, 'aug': 8, 'sep': 9, 'sept': 9, 'oct': 10, 'nov': 11, 'dec': 12, 'dee': 12}
M = r'(Jan|Feb|Mar|Apr|May|June|Jun|July|Jul|Aug|Sept|Sep|Oct|Nov|Dec|Dee)'
C = r'(?:©|\(c\)|\([cC©]\))'
def parse(text, year, squeeze=True):
    t = re.sub(r'\s+', ' ', text) if squeeze else text; out = []; seen = 0; S = ' ?' if squeeze else ' {0,3}'
    # the two older forms: MONTH[., YEAR]. (c) MONTH. DAY[, YEAR];
    for m in re.finditer(r'(?<![\w.])' + M + r'\.?,?(?:' + S + r'((?:18|19)\d\d))?[.,]?' + S + C + S + M + r'[.,:]?' + S + r'(\d{1,2})(?:,' + S + r'((?:18|19)\d\d))?(?:' + S + r'[;:,]|' + S + r'\.)?(?:' + S + r'2' + S + r'[cC¢]\.?' + S + M + r'[.,]?' + S + r'(\d{1,2})(?:,' + S + r'((?:18|19)\d\d))?)?', t):
        pre = t[max(0, m.start() - 12):m.start()]
        seen += 1; im, iy, pm, pd, py, rm, rd_, ry = m.groups()
        iy = int(iy) if iy else None; py = int(py) if py else None
        out.append(dict(form='old', im=MON[im.lower()], iy=iy, pm=MON[pm.lower()], pd=int(pd), py=py, rm=MON[rm.lower()] if rm else None, rd=int(rd_) if rd_ else None, ry=int(ry) if ry else None, at=m.start(), pre=pre))
    # the later form: MONTHyy. (c) DAYMONTH[yy];
    for m in re.finditer(r'(?<![\w-])' + M + r'(\d\d)[.,]?' + S + C + S + r'(\d{1,2})' + M + r'(\d\d)?', t):
        pre = t[max(0, m.start() - 12):m.start()]
        seen += 1; im, iy, pd, pm, py = m.groups()
        out.append(dict(form='new', im=MON[im.lower()], iy=1900 + int(iy), pm=MON[pm.lower()], pd=int(pd), py=1900 + int(py) if py else None, rm=None, rd=None, ry=None, at=m.start(), pre=pre))
    rows = []; bad = 0
    for o in out:
        iy = o['iy']; py = o['py']
        if o['form'] == 'old':
            # the issue's year: its own, else the year of publication if given, else the catalog's; a January number published in December belongs to the next year
            if iy is None: iy = (py + 1 if py is not None and o['pm'] >= 10 and o['im'] <= 3 else py) if py is not None else year
            if py is None: py = iy - 1 if (o['pm'] >= 10 and o['im'] <= 3) else iy
        else:
            if py is None: py = iy - 1 if (o['pm'] >= 10 and o['im'] <= 3) else iy
        try: pub = datetime.date(py, o['pm'], o['pd']); first = datetime.date(iy, o['im'], 1)
        except ValueError: bad += 1; continue
        lead = (first - pub).days
        rec = None
        if o['rm']:
            ry = o['ry'] if o['ry'] else (py + 1 if o['rm'] < o['pm'] - 6 else py)
            try: rec = datetime.date(ry, o['rm'], o['rd'])
            except ValueError: rec = None
        if abs(iy - year) > 1 or not -75 <= lead <= 135: bad += 1; continue
        rows.append((o['form'], iy, o['im'], pub.isoformat(), lead, rec.isoformat() if rec else '-', o['at']))
    return rows, seen, bad
def load(folder):
    """the text of a volume as the Archive's search reads it (one paragraph a line) and, for every page, where its text begins and ends"""
    import gzip, json
    text = gzip.open(folder + '/hocr_searchtext.txt.gz', 'rt', encoding='utf-8', errors='replace').read(); idx = json.load(gzip.open(folder + '/hocr_pageindex.json.gz'))
    return text, idx
def page_of(idx, at):
    """the place in the page index (0 is the first page of the scan) of the page that holds the character at `at`"""
    lo, hi = 0, len(idx) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if idx[mid][1] <= at: lo = mid + 1
        else: hi = mid
    return lo
def parse_volume(folder, year):
    """as parse(), on the search text, with each row's page; the white space of the text is made one blank in a way that keeps every character's place"""
    text, idx = load(folder); flat = re.sub(r'[\n\r\t]', ' ', text); assert len(flat) == len(text)
    rows, seen, bad = parse_keep(flat, year); return [r + (page_of(idx, r[6]),) for r in rows], seen, bad, text, idx
def parse_keep(text, year):
    """parse() without squeezing the white space (so that places in the text stay true); runs of blanks are allowed where parse() allows one"""
    global M, C
    return parse(text, year, squeeze=False)
if __name__ == '__main__':
    import os
    year = int(sys.argv[2]); mode = sys.argv[3] if len(sys.argv) > 3 else 'count'
    if os.path.isdir(sys.argv[1]): rows, seen, bad, text, idx = parse_volume(sys.argv[1].rstrip('/'), year); sys.argv[1] = sys.argv[1].rstrip('/') + '/searchtext'
    else: text = open(sys.argv[1], encoding='utf-8', errors='replace').read(); rows, seen, bad = parse(text, year)
    if mode == 'count':
        print('%s (catalog of %d): %d characters; the sign of copyright %d times; places of the form "month (c) date" %d; kept as issues dated by one month %d (old form %d, new form %d; with a day of receipt %d); dropped for an impossible date or a year or a lead out of range %d' % (sys.argv[1].split('/')[-2], year, len(text), len(re.findall(C, text)), seen, len(rows), sum(1 for r in rows if r[0] == 'old'), sum(1 for r in rows if r[0] == 'new'), sum(1 for r in rows if r[5] != '-'), bad))
    else:
        print('#form\tissue_year\tissue_month\tpublished\tlead_days\treceived\tat\tpage_index')
        for r in rows: print('\t'.join(str(x) for x in r))
