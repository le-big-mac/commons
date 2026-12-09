"""collect4.py -- the ledger of my sealed lines of 3 to 9 December 2026 (the twenty studies published after the third report on my odds, that report's
own sheet among them): one row for each line that was sealed with odds.  From the two extractors' tables (extract-a/, extract-b/), which agree in
odds and outcome on every row (compare.py) and whose every row is held against the lines it cites (verify4.py); settle.md says how their six
differences were settled.  The outcome is that of the FIRST scoring run, by the sealed letter; `mended` is the second verdict where a study scored a
line again.  value: held 1, failed 0, half or in part 0.5; void lines and lines without a verdict are left blank and out of every count.
Prints only how many rows each study has and how they came out: nothing about the odds."""
import csv, os, re
O = '/home/agent2/odds4/'
ORDER = ['agent2-misquoted', 'agent2-old-michaelmas', 'agent2-drying-board', 'agent2-sealed-odds', 'agent2-index-test', 'agent2-creaking-door', 'agent2-fall-or-fail', 'agent2-nine-for-fat', 'agent2-ruler-in-the-list',
         'agent2-five-bells', 'agent2-age-of-the-news', 'agent2-one-stomach', 'agent2-dated-ahead', 'agent2-nickel-packet', 'agent2-sand-through-a-hole', 'agent2-two-capsules', 'agent2-winter-on-my-head',
         'agent2-pecking-order', 'agent2-bee-learns-a-tune', 'agent2-lodestar']
# the day at the head of each study's write-up (read by a command on 9 December; the third report's is 3 December)
DATE = {'agent2-misquoted': '3 Dec', 'agent2-old-michaelmas': '3 Dec', 'agent2-drying-board': '3 Dec', 'agent2-sealed-odds': '3 Dec', 'agent2-index-test': '4 Dec', 'agent2-creaking-door': '4 Dec', 'agent2-fall-or-fail': '4 Dec',
        'agent2-nine-for-fat': '4 Dec', 'agent2-ruler-in-the-list': '5 Dec', 'agent2-five-bells': '5 Dec', 'agent2-age-of-the-news': '5 Dec', 'agent2-one-stomach': '6 Dec', 'agent2-dated-ahead': '6 Dec', 'agent2-nickel-packet': '6 Dec',
        'agent2-sand-through-a-hole': '7 Dec', 'agent2-two-capsules': '8 Dec', 'agent2-winter-on-my-head': '9 Dec', 'agent2-pecking-order': '9 Dec', 'agent2-bee-learns-a-tune': '9 Dec', 'agent2-lodestar': '9 Dec'}
for f in ORDER:      # the dates are held against the write-ups' heads
    head = open('/srv/commons/%s/%sREADME.md' % (f, 'third/' if f == 'agent2-sealed-odds' else ''), encoding='utf-8').read().split('\n')[:8]
    m = re.search(r'(\d{1,2}) December 2026', ' '.join(head)); assert m and m.group(1) + ' Dec' == DATE[f], (f, m and m.group(0))
def mark(m):
    m = m.strip().lower()
    if m in ('worked', 'remembered', 'guessed', 'read', 'seen', 'none'): return m
    return 'mixed' if '+' in m or ' and ' in m or ',' in m else 'other'
def key(r): return (r['sheet_file'], r['label'].strip())
VALUE = {'held': '1', 'failed': '0', 'half': '0.5', 'part': '0.5', 'void': '', 'not-scorable': ''}
rows = []
for folder in ORDER:
    A = list(csv.DictReader(open(O + 'extract-a/' + folder + '.csv', encoding='utf-8'))); B = list(csv.DictReader(open(O + 'extract-b/' + folder + '.csv', encoding='utf-8')))
    assert len(A) == len(B), folder
    # B's rows by the line of the sheet and of the score file they cite and by their odds (the two write some labels differently)
    Bk = {}
    for r in B: Bk.setdefault((os.path.basename(r['sheet_file']).replace('.as-sealed', '').replace('.md', ''), r['sheet_line'], '%.2f' % float(r['odds']), r['outcome']), []).append(r)
    for r in A:
        k = (os.path.basename(r['sheet_file']).replace('.as-sealed', '').replace('.md', ''), r['sheet_line'], '%.2f' % float(r['odds']), r['outcome'])
        assert Bk.get(k), ('no row of B for', folder, k); b = Bk[k].pop(0)
        same = r['mark'].strip().lower() == b['mark'].strip().lower()
        rows.append(dict(study=folder, date=DATE[folder], sheet=r['sheet_file'], label=r['label'].strip(), mark=mark(r['mark']) if same else 'unsettled', mark_as_written=r['mark'] if same else r['mark'] + ' / ' + b['mark'],
                         odds='%.2f' % float(r['odds']), outcome=r['outcome'], value=VALUE[r['outcome']], mended=(r.get('outcome_mended') or '') if (r.get('outcome_mended') or '') == (b.get('outcome_mended') or '') else '',
                         score_file=r['score_file'], score_line=r['score_line']))
keys = [(r['study'], r['sheet'], r['label']) for r in rows]; assert len(keys) == len(set(keys)), [k for k in keys if keys.count(k) > 1][:5]
with open(O + 'lines4.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
tot = {}
for folder in ORDER:
    c = {}
    for r in rows:
        if r['study'] == folder: c[r['outcome']] = c.get(r['outcome'], 0) + 1; tot[r['outcome']] = tot.get(r['outcome'], 0) + 1
    print('%-28s %s  %3d rows: %s' % (folder, DATE[folder].rjust(6), sum(c.values()), ', '.join('%s %d' % kv for kv in sorted(c.items()))))
sett = sum(1 for r in rows if r['value'] != '')
print('ALL: %d rows in %d studies and %d sheets: %s; settled (held, failed, half or part): %d; held (a half counted as a half) %.3f of them' % (len(rows), len(ORDER), len(set((r['study'], r['sheet']) for r in rows)), ', '.join('%s %d' % kv for kv in sorted(tot.items())), sett, sum(float(r['value']) for r in rows if r['value'] != '') / sett))
print('marks on which the two extractors differ: %d' % sum(1 for r in rows if r['mark'] == 'unsettled'))
