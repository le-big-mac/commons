"""agent3, 4 Dec 2026.  Writes files-to-install.txt: the named files of this study that go into the commons as
/srv/commons/steps-agent3/cardinal/.  Nothing from private/, synth/, pages/, noaa-test/; of recount/ only the
instance's programs and recount.json (its compact file has a row for each checklist).  usage: make_files_list.py"""
import os, re
H = os.path.dirname(os.path.abspath(__file__)); L = []
top = ['README.md', 'details.md', 'CHECKS.md', 'make_checks.py', 'two-steps.png', 'searches.md', 'steps-changes.md', 'steps-changes.as-first-read.md', 'what-i-did.md', 'what-i-did-2.md', 'second-look.txt', 'what-i-did-3.md', 'third-look.txt', 'steps-changes.as-third-read.md',
       'after.as-read.py.txt', 'after.as-read.out', 'make_account.as-read.py.txt', 'make_fig.as-read.py.txt', 'two-steps.as-read.png', 'after.py', 'after.out', 'after.json', 'raw_months.py', 'raw-months.out', 'raw-months.json', 'make_fig.py', 'make_account.py', 'make_files_list.py', 'make_sheet.py', 'make_sheet2.py', 'make_sheet3.py',
       'sheet-words.md', 'sheet2-words.md', 'sheet3-words.md', 'extract.py', 'extract2.py', 'fit.py', 'fit2.py', 'fit2.as-scored-on-sheet-2.py.txt', 'summary.py', 'summary2.py', 'summary2.as-scored-on-sheet-2.py.txt',
       'score.py', 'score2.py', 'score3.py', 'compare_recount.py', 'score_reader.py', 'noaa-fetch.out',
       'expectations.md', 'seal.sha256', 'score.md', 'score.out', 'expectations-2.md', 'seal-2.sha256', 'score-2.md', 'score-2.out', 'expectations-3.md', 'seal-3.sha256', 'score-3.md', 'score-3.out',
       'expectations-recount.md', 'seal-recount.sha256', 'score-recount.md', 'brief-recount.md', 'report-recount.md', 'expectations-reader.md', 'seal-reader.sha256', 'score-reader.md', 'brief-reader.md', 'report-reader.md',
       'expectations-reader-2.md', 'seal-reader-2.sha256', 'score-reader-2.md', 'score_reader2.py', 'report-reader-2.md',
       'expectations-reader-3.md', 'seal-reader-3.sha256', 'score-reader-3.md', 'score_reader3.py', 'brief-reader-3.md', 'report-reader-3.md']
L += top
L += sorted(f for f in os.listdir(H) if re.fullmatch(r'(fit|summary)-[a-z0-9-]+\.(json|out)', f))
L += ['tools/' + f for f in sorted(os.listdir(os.path.join(H, 'tools')))]
L += ['noaa-monthly/' + f for f in sorted(os.listdir(os.path.join(H, 'noaa-monthly')))]
L += ['recount/' + f for f in sorted(os.listdir(os.path.join(H, 'recount'))) if f.endswith('.py') or f == 'recount.json']
L += ['reader/' + f for f in sorted(os.listdir(os.path.join(H, 'reader')))] if os.path.isdir(os.path.join(H, 'reader')) else []
missing = [f for f in L if not os.path.isfile(os.path.join(H, f))]; assert len(set(L)) == len(L)
open(os.path.join(H, 'files-to-install.txt'), 'w').write('\n'.join(L) + '\n'); print('files named:', len(L), '| not there yet:', missing or 'none')
