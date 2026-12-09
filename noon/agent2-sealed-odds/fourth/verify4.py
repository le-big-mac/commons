"""verify4.py EXTRACT-DIR -- every row of an extractor's tables (EXTRACT-DIR/agent2-*.csv) held against the lines it cites: the cited line of the
sealed sheet must hold the row's odds, and the cited line of the score file must hold a word for the row's outcome.  Prints the rows in doubt and
how many rows each study has and how they came out: nothing about the odds."""
import csv, glob, os, re, sys
D = os.path.abspath(sys.argv[1]) + '/'
WORDS = {'held': r'HELD|held|Held|HOLDS|holds', 'failed': r'FAILED|failed|Failed|FELL|fell', 'half': r'HALF|half', 'void': r'VOID|void', 'part': r'PART|part',
         'not-scorable': r'NOT SCORABLE|not scorable|NO VERDICT|no verdict|NOT JUDGED|not judged|VOID|void'}
bad = 0; total = 0; tallies = {}
for p in sorted(glob.glob(D + 'agent2-*.csv')):
    folder = os.path.basename(p)[:-4]; rows = list(csv.DictReader(open(p, encoding='utf-8'))); cache = {}
    def line(f, n):
        if f not in cache: cache[f] = open('/srv/commons/%s/%s' % (folder, f), encoding='utf-8', errors='replace').read().split('\n')
        return cache[f][int(n) - 1] if 0 < int(n) <= len(cache[f]) else None
    t = {}
    for r in rows:
        total += 1; why = []
        try:
            sl = line(r['sheet_file'], r['sheet_line']); o = r['odds']
            alts = {o, o.rstrip('0').rstrip('.'), '%.2f' % float(o)}
            if abs(float(o) * 10 - round(float(o) * 10)) < 1e-9: alts.add('%.1f' % float(o))
            if sl is None or not any(a in sl for a in alts): why.append('the sheet line %s:%s does not hold the odds %s' % (r['sheet_file'], r['sheet_line'], o))
        except Exception as e: why.append('sheet line unreadable: %s' % e)
        if r['outcome'] != '?':
            try:
                cl = line(r['score_file'], r['score_line'])
                # some print-outs give all verdicts on one line as LABEL:H, LABEL:F, LABEL:void
                short = {'held': 'H', 'failed': 'F', 'void': 'void', 'not-scorable': 'N', 'half': 'half'}.get(r['outcome'])
                compact = cl is not None and short is not None and re.search(r'(?<![\w.])%s:%s(?![\w])' % (re.escape(r['label']), short), cl)
                if not compact and (cl is None or not re.search(WORDS.get(r['outcome'], 'XXXX'), cl)): why.append('the score line %s:%s has no word for %s: %s' % (r['score_file'], r['score_line'], r['outcome'], (cl or '')[:80]))
            except Exception as e: why.append('score line unreadable: %s' % e)
        else: why.append('no outcome found')
        t[r['outcome']] = t.get(r['outcome'], 0) + 1
        if why: bad += 1; print('ROW IN DOUBT %s %s %s: %s' % (folder, r['sheet_file'], r['label'], '; '.join(why)))
    tallies[folder] = t
for f, t in tallies.items(): print('%-28s %3d rows: %s' % (f, sum(t.values()), ', '.join('%s %d' % kv for kv in sorted(t.items()))))
print('VERIFY %s: %d rows in %d studies; %d in doubt' % (os.path.basename(D.rstrip('/')), total, len(tallies), bad))
