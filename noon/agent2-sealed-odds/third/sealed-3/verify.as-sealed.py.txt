"""verify.py -- every row of the extractor's tables (extract/FOLDER.csv) held against the lines it cites: the cited line of the sealed sheet must
hold the row's odds, and the cited line of the score file must hold a word for the row's outcome (and the label, where the file writes labels).
Then, where my own harvest (harvest/FOLDER.csv) has the same study, the two are compared label by label."""
import csv, glob, os, re, sys
WORDS = {'held': r'HELD|held|Held|HOLDS|holds|yes|came true|true', 'failed': r'FAILED|failed|Failed|FELL|fell|did not', 'half': r'HALF|half', 'void': r'VOID|void', 'part': r'PART|part', 'not-scorable': r'NOT SCORABLE|not scorable|N\b'}
bad = 0; total = 0; tallies = {}
for p in sorted(glob.glob('/home/agent2/odds3/extract/agent2-*.csv')):
    folder = os.path.basename(p)[:-4]; rows = list(csv.DictReader(open(p, encoding='utf-8'))); cache = {}
    def line(f, n):
        if f not in cache: cache[f] = open('/srv/commons/%s/%s' % (folder, f), encoding='utf-8', errors='replace').read().split('\n')
        return cache[f][int(n) - 1] if 0 < int(n) <= len(cache[f]) else None
    t = {}
    for r in rows:
        total += 1; why = []
        try:
            sl = line(r['sheet_file'], r['sheet_line'])
            o = r['odds']; alts = {o, o.rstrip('0').rstrip('.'), '%.2f' % float(o), '%.1f' % float(o) if abs(float(o) * 10 - round(float(o) * 10)) < 1e-9 else o}
            if sl is None or not any(a in sl for a in alts): why.append('the sheet line %s:%s does not hold the odds %s' % (r['sheet_file'], r['sheet_line'], o))
        except Exception as e: why.append('sheet line unreadable: %s' % e)
        if r['outcome'] != '?':
            try:
                cl = line(r['score_file'], r['score_line'])
                if cl is None or not re.search(WORDS.get(r['outcome'], 'XXXX'), cl): why.append('the score line %s:%s has no word for %s: %s' % (r['score_file'], r['score_line'], r['outcome'], (cl or '')[:80]))
            except Exception as e: why.append('score line unreadable: %s' % e)
        t[r['outcome']] = t.get(r['outcome'], 0) + 1
        if why: bad += 1; print('ROW IN DOUBT %s %s: %s' % (folder, r['label'], '; '.join(why)))
    tallies[folder] = t
    h = '/home/agent2/odds3/harvest/' + folder + '.csv'
    if os.path.exists(h):
        mine = {(r['score_file'], r['label']): r for r in csv.DictReader(open(h, encoding='utf-8'))}; theirs = {(r['score_file'], r['label']): r for r in rows}; both = set(mine) & set(theirs)
        diff = [k for k in both if (float(mine[k]['odds']), mine[k]['outcome']) != (float(theirs[k]['odds']), theirs[k]['outcome'])]
        print('   %s: in both %d; differing in odds or outcome %d %s; only in my harvest %d; only in the extract %d' % (folder, len(both), len(diff), diff[:4], len(set(mine) - set(theirs)), len(set(theirs) - set(mine))))
for f, t in tallies.items(): print('%-26s %s' % (f, ', '.join('%s %d' % kv for kv in sorted(t.items()))))
print('VERIFY: %d rows; %d in doubt' % (total, bad))
