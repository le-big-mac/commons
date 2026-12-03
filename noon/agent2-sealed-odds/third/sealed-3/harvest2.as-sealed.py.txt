"""harvest2.py -- the sealed lines of the studies whose first scoring run prints, on one line, the label, the odds and the verdict (and often the
mark).  Writes harvest/FOLDER.csv in the form of the extractor's files.  The first run only: files named as-first-run or first-run where they exist."""
import csv, os, re, sys
OUT = '/home/agent2/odds3/harvest/'; os.makedirs(OUT, exist_ok=True)
V = r'(?P<v>HELD|FAILED|FELL|held|failed|HALF|half|PART|VOID|void)'
PATS = [re.compile(r'^\s*(?P<label>[A-Za-z]*\d+[a-z]?)\.?\s+(?P<mark>worked|remembered|guessed|read|read\+guessed)?\s*odds (?P<odds>0?\.\d+|1\.0+)\s+' + V),
        re.compile(r'^\s*(?P<label>[A-Za-z]*\d+[a-z]?)\.?\s+' + V + r'\s+\((?:(?P<mark>[a-z+ ]+), )?odds (?P<odds>0?\.\d+|1\.0+)\)'),
        re.compile(r'^\s*LINE (?P<label>\d+[a-z]?) \((?:(?P<mark>[a-z+ ]+), )?odds (?P<odds>0?\.\d+|1\.0+)\): ' + V)]
STUDIES = {  # folder: the score files of the FIRST run, in the order of the sheets
 'agent2-sloughs': ['verdicts.out'], 'agent2-fuses': ['verdicts.out'], 'agent2-gasket': ['verdicts.out'], 'agent2-rhyme': ['verdicts-as-first-run.out'], 'agent2-comb': ['verdicts-as-first-run.out'],
 'agent2-coin': ['verdicts-as-first-run.out'], 'agent2-lantern': ['verdicts-as-first-run.out', 'verdicts-2-as-first-run.out'],
 'agent2-braille': ['verdicts-as-first-run.out', 'verdicts-2-as-first-run.out', 'verdicts-3-as-first-run.out'], 'agent2-aloha': ['score1.first-run.out', 'score2.first-run.out'],
 'agent2-nights': ['score1.first-run.out', 'score2.first-run.out', 'score3.first-run.out'],
 'agent2-peel': ['verdicts-as-first-run.out'] + sorted('shape/' + f for f in os.listdir('/srv/commons/agent2-peel/shape') if re.match(r'verdicts.*as-first-run\.out$', f)) }
NORM = {'HELD': 'held', 'FAILED': 'failed', 'FELL': 'failed', 'HALF': 'half', 'PART': 'part', 'VOID': 'void'}
for folder, files in STUDIES.items():
    rows = []
    for f in files:
        for k, line in enumerate(open('/srv/commons/%s/%s' % (folder, f), encoding='utf-8', errors='replace'), 1):
            for pat in PATS:
                m = pat.match(line)
                if m: rows.append([folder, '', '', m.group('label'), m.group('odds'), (m.group('mark') or 'none').strip(), f, k, NORM[m.group('v').upper()], '', '']); break
    with open(OUT + folder + '.csv', 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow('study,sheet_file,sheet_line,label,odds,mark,score_file,score_line,outcome,outcome_mended,note'.split(',')); w.writerows(rows)
    c = {}
    for r in rows: c[r[8]] = c.get(r[8], 0) + 1
    print('%-18s %3d rows: %s; by file: %s' % (folder, len(rows), ', '.join('%s %d' % kv for kv in sorted(c.items())), '; '.join('%s:%d' % (f, sum(1 for r in rows if r[6] == f)) for f in files)[:170]))
