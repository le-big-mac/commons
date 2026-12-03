# Read the "Twenty-seven Day Outlook" table out of each weekly bulletin (PDF -> text by pdftotext -layout).
# usage: python3 -I weekly.py [ROOT of year folders] [OUT csv]      It compares nothing with what happened.
import re, sys, os, glob, subprocess, datetime as dt, csv, collections
MON = {m: i + 1 for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}
def text_of(pdf):
    try: return subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, timeout=60).stdout.decode('utf-8', 'replace')
    except Exception: return ''
def cover(txt):
    """(bulletin number, date on the cover)"""
    for m in re.finditer(r'PRF\s+(\d{3,4})\s+(\d{1,2})\s+([A-Z][a-z]{2})[a-z]*\s+(\d{4})', txt):
        if m.group(3) in MON:
            try: return int(m.group(1)), dt.date(int(m.group(4)), MON[m.group(3)], int(m.group(2)))
            except ValueError: pass
    return None, None
def cells_of(line):
    """the cells of one table line: [(day, month or None, flux, A, Kp)] for one or two columns, or [] if the line is not all cells"""
    tok = line.split(); cells = []; j = 0
    while j < len(tok):
        if not re.fullmatch(r'\d{1,2}', tok[j]): return []
        d = int(tok[j]); mon = None; k = j + 1
        if k < len(tok) and tok[k][:3] in MON and re.fullmatch(r'[A-Z][a-z]{2,8}', tok[k]): mon = MON[tok[k][:3]]; k += 1
        if len(tok[k:k + 3]) != 3 or not all(re.fullmatch(r'\d{1,3}', t) for t in tok[k:k + 3]): return []
        cells.append((d, mon, int(tok[k]), int(tok[k + 1]), int(tok[k + 2]))); j = k + 3
    return cells if 1 <= len(cells) <= 2 else []
def outlook(txt, issue):
    """[(date, flux, A, largest Kp)] or a note saying why not.  After each heading, every run of fourteen table lines is tried in turn
    (charts may stand between the heading and the table), and the first that gives 27 days on end is taken."""
    heads = list(re.finditer(r'(?i)twenty[- ]seven\s+day\s+outlook', txt))
    if not heads: return None, 'no outlook heading'
    why = 'no table of 27 days on end'
    for h in heads:
        cand = [c for c in (cells_of(l) for l in txt[h.end():].split('\n')[:400]) if c]
        for s0 in range(len(cand)):
          for nl in (14, 15, 16, 17):                        # fourteen lines in most years; fifteen where the left column holds fifteen days (some weeks of 2006)
            block = cand[s0:s0 + nl]
            if len(block) < nl: continue
            # a line with one cell belongs to the left column in most years and to the right in 1997 (thirteen days on the left, fourteen on the right): both are tried
            for rows in ([c[0] for c in block] + [c[1] for c in block if len(c) > 1], [c[0] for c in block if len(c) > 1] + [c[-1] for c in block]):
                  if len(rows) != 27 or rows[0][1] is None: continue
                  d0, m0 = rows[0][0], rows[0][1]; start = None
                  for y in (issue.year - 1, issue.year, issue.year + 1):
                      try: c = dt.date(y, m0, d0)
                      except ValueError: continue
                      if start is None or abs((c - issue).days) < abs((start - issue).days): start = c
                  if start is None: continue
                  out = []; ok = True
                  for n, (d, mon, fl, a, kp) in enumerate(rows):
                      dd = start + dt.timedelta(days=n)
                      if dd.day != d or (mon is not None and mon != dd.month): ok = False; break
                      out.append((dd, fl, a, kp))
                  if ok: return out, ''
    return None, why
if __name__ == '__main__':
    root = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/recur/weekly'); outp = sys.argv[2] if len(sys.argv) > 2 else os.path.expanduser('~/recur/out/outlooks.csv')
    pdfs = sorted(glob.glob(root + '/[12][0-9][0-9][0-9]/**/*.pdf', recursive=True)); seen = {}; notes = collections.Counter(); byyear = collections.Counter(); gaps = collections.Counter(); bad = []
    for p in pdfs:
        txt = text_of(p); num, issue = cover(txt)
        if issue is None: notes['no cover date'] += 1; bad.append((os.path.basename(p), 'no cover date')); continue
        m = re.search(r'(\d{3,4})', os.path.basename(p)); num = int(m.group(1)) if m else num            # a bulletin is numbered by its file's name (seven covers carry the number of the week before)
        if num in seen and seen[num][1] is not None: notes['a second copy of a bulletin already read'] += 1; continue
        rows, why = outlook(txt, issue)
        if rows is None:
            if num not in seen: seen[num] = (issue, None); notes[why] += 1; bad.append((os.path.basename(p), why))
            continue
        if num in seen: notes[seen[num][1] is None and 'read from a second copy' or 'x'] += 1
        else: notes['ok'] += 1
        seen[num] = (issue, rows); byyear[issue.year] += 1; gaps[(rows[0][0] - issue).days] += 1
    with open(outp, 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['bulletin', 'cover_date', 'target_day', 'days_after_cover', 'flux', 'ap', 'largest_kp'])
        for num in sorted(seen):
            issue, rows = seen[num]
            if rows is None: continue
            for day, fl, a, kp in rows: w.writerow([num, issue.isoformat(), day.isoformat(), (day - issue).days, fl, a, kp])
    print(f'PDF files: {len(pdfs)}; bulletins (by the number in the file\'s name): {len(seen)}; outlooks read: {sum(1 for v in seen.values() if v[1] is not None)}; notes: {dict(notes)}')
    print('first outlook day less the cover date (days):', dict(sorted(gaps.items())))
    print('outlooks by year of the cover date:', ' '.join(f'{y}:{n}' for y, n in sorted(byyear.items())))
    print('not read (first 40):', bad[:40])
