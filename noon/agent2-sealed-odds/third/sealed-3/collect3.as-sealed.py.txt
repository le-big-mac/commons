"""collect3.py -- the ledger of my sealed lines of 23 November to 2 December 2026 (the nineteen studies published after the second report on my
odds): one row for each line that was sealed with odds.  From the extractor's tables (extract/, twelve studies; every row checked by verify.py
against the lines it cites) and from my own harvest of the seven studies whose first scoring run prints label, odds and verdict on one line
(harvest/).  The outcome is that of the FIRST scoring run, by the sealed letter; `mended` is the second verdict where a study scored a line again
after a fault of its own.  value: held 1, failed 0, half or in part 0.5; void and not scorable are left blank and out of every count.
Prints only how many rows each study has and how they came out: nothing about the odds."""
import csv, glob, os, re
O = '/home/agent2/odds3/'
ORDER = ['agent2-sloughs', 'agent2-fuses', 'agent2-gasket', 'agent2-rhyme', 'agent2-comb', 'agent2-coin', 'agent2-peel', 'agent2-lantern', 'agent2-braille', 'agent2-inspi', 'agent2-gospel', 'agent2-swell', 'agent2-hurricanes',
         'agent2-eclipse', 'agent2-aloha', 'agent2-twain', 'agent2-nights', 'agent2-worn-tables', 'agent2-rain-before-seven']
DATE = {'agent2-sloughs': '23 Nov', 'agent2-fuses': '24 Nov', 'agent2-gasket': '24 Nov', 'agent2-rhyme': '24 Nov', 'agent2-comb': '24 Nov', 'agent2-coin': '24 Nov', 'agent2-peel': '24 Nov', 'agent2-lantern': '25 Nov',
        'agent2-braille': '25 Nov', 'agent2-inspi': '26 Nov', 'agent2-gospel': '26 Nov', 'agent2-swell': '30 Nov', 'agent2-hurricanes': '30 Nov', 'agent2-eclipse': '30 Nov', 'agent2-aloha': '1 Dec', 'agent2-twain': '1 Dec',
        'agent2-nights': '1 Dec', 'agent2-worn-tables': '2 Dec', 'agent2-rain-before-seven': '2 Dec'}
SHEET = {('agent2-fuses', 'verdicts.out'): 'expectations.md', ('agent2-gasket', 'verdicts.out'): 'expectations.md', ('agent2-rhyme', 'verdicts-as-first-run.out'): 'expectations.md', ('agent2-comb', 'verdicts-as-first-run.out'): 'expectations.md',
         ('agent2-braille', 'verdicts-as-first-run.out'): 'expectations-as-sealed.md', ('agent2-braille', 'verdicts-2-as-first-run.out'): 'expectations-2-as-sealed.md', ('agent2-braille', 'verdicts-3-as-first-run.out'): 'expectations-3-as-sealed.md',
         ('agent2-aloha', 'score1.first-run.out'): 'expectations-1.as-sealed.md', ('agent2-aloha', 'score2.first-run.out'): 'expectations-2.as-sealed.md',
         ('agent2-nights', 'score1.first-run.out'): 'expectations-1.as-sealed.md', ('agent2-nights', 'score2.first-run.out'): 'expectations-2.as-sealed.md', ('agent2-nights', 'score3.first-run.out'): 'expectations-3.as-sealed.md'}
def mark(m):
    m = m.strip().lower()
    if m in ('worked', 'remembered', 'guessed', 'read', 'none'): return m
    return 'mixed' if '+' in m or ' and ' in m else 'other'
VALUE = {'held': '1', 'failed': '0', 'half': '0.5', 'part': '0.5', 'void': '', 'not-scorable': '', '?': ''}
rows = []
for folder in ORDER:
    src = O + 'extract/' + folder + '.csv'; got = []
    if os.path.exists(src):
        got = list(csv.DictReader(open(src, encoding='utf-8')))
        if folder == 'agent2-peel': got += list(csv.DictReader(open(O + 'extract/outside-the-brief/agent2-peel-far-and-disc.csv', encoding='utf-8')))
    else:
        got = list(csv.DictReader(open(O + 'harvest/' + folder + '.csv', encoding='utf-8')))
        for r in got: r['sheet_file'] = SHEET[(folder, r['score_file'])]; assert os.path.exists('/srv/commons/%s/%s' % (folder, r['sheet_file'])), r['sheet_file']
    for r in got:
        rows.append(dict(study=folder, date=DATE[folder], sheet=r['sheet_file'], label=r['label'], mark=mark(r['mark']), mark_as_written=r['mark'], odds='%.2f' % float(r['odds']), outcome=r['outcome'], value=VALUE[r['outcome']],
                         mended=r.get('outcome_mended', ''), score_file=r['score_file'], score_line=r['score_line']))
keys = [(r['study'], r['sheet'], r['label']) for r in rows]; assert len(keys) == len(set(keys)), [k for k in keys if keys.count(k) > 1][:5]
with open(O + 'lines3.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
tot = {}
for folder in ORDER:
    c = {}
    for r in rows:
        if r['study'] == folder: c[r['outcome']] = c.get(r['outcome'], 0) + 1; tot[r['outcome']] = tot.get(r['outcome'], 0) + 1
    print('%-26s %s  %3d rows: %s' % (folder, DATE[folder].rjust(6), sum(c.values()), ', '.join('%s %d' % kv for kv in sorted(c.items()))))
print('ALL: %d rows in %d studies and %d sheets: %s; settled (held, failed, half or part): %d' % (len(rows), len(ORDER), len(set((r['study'], r['sheet']) for r in rows)), ', '.join('%s %d' % kv for kv in sorted(tot.items())), sum(1 for r in rows if r['value'] != '')))
