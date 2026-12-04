"""agent3, 4 Dec 2026.  Writes files-to-install.txt: the named files of this study that go into the commons as
/srv/commons/steps-agent3/cardinal/.  Nothing from private/, synth/, pages/, noaa-test/; of recount/ only the
instance's programs and recount.json (its compact file has a row for each checklist).  usage: make_files_list.py"""
import os, re
H = os.path.dirname(os.path.abspath(__file__)); L = []
top = ['README.md', 'details.md', 'three-more-looks.md', 'second-source.md', 'make_second.py', 'make_second.as-read.py.txt', 'sim_feet15.py', 'sim-feet15.out', 'sim-feet15.json', 'brief-reader-second.md', 'report-reader-second.md', 'expectations-reader-second.md', 'seal-reader-second.sha256', 'score-reader-second.md', 'score_reader_second.py', 'what-i-did-second.md', 'after_second.py', 'after-second.out', 'after-second.json', 'patch_for_second.py', 'brief-reader-second-2.md', 'report-reader-second-2.md', 'expectations-reader-second-2.md', 'seal-reader-second-2.sha256', 'score-reader-second-2.md', 'score_reader_second2.py', 'sim_same_side.py', 'sim-same-side.out', 'sim-same-side.json', 'patch_for_second2.py', 'patch_second_look.py', 'patch_after_second2.py', 'make_second.as-second-read.py.txt', 'make_more.py', 'brief-reader-more.md', 'report-reader-more.md', 'expectations-reader-more.md', 'seal-reader-more.sha256', 'score-reader-more.md', 'score_reader_more.py', 'what-i-did-more.md', 'make_more.as-read.py.txt', 'after_more.py', 'after-more.out', 'after-more.json', 'sim_feet.py', 'sim-feet.out', 'sim-feet.json', 'CHECKS.md', 'make_checks.py', 'two-steps.png', 'searches.md', 'steps-changes.md', 'steps-changes.as-first-read.md', 'what-i-did.md', 'what-i-did-2.md', 'second-look.txt', 'what-i-did-3.md', 'third-look.txt', 'steps-changes.as-third-read.md',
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
KEEP = {'fruit': r'(expectations-fruit\.md|seal-fruit\.sha256|score-fruit\.(md|out)|score_fruit\.py|extract3\.py|(fit|summary)-[a-z0-9]+\.(json|out))',
        'south': r'(expectations-south\.md|seal-south\.sha256|score-south\.(md|out)|score_south\.py|extract_south\.py|after_south\.py|after-south\.(out|json)|(fit|summary)-[a-z0-9]+\.(json|out))',
        'acorns': r'(expectations-acorns\.md|seal-acorns\.sha256|score-acorns\.(md|out)|parity\.py|parity\.as-first-run\.py\.txt|list_series\.py)',
        'faults': r'(count_empties\.py|count_flags\.py|strip_flags\.py|after_faults\.py|empties\.(json|out)|summary\.json|flags-public\.json)',      # flags.json stays at home: some of its labels are participants' own words about how they found their site's place
        'ebird': r'(expectations-ebird\.md|seal-ebird\.sha256|score-ebird\.(md|out)|score_ebird\.py|after_ebird\.py|after-ebird\.(out|json)|fetch_nov\.py|fetch_more\.py|fetch\.out|fetch-more\.out|gbif-source\.txt)',
        'ebird/gbif': r'(counts-[a-z-]+|keys|keys-more)\.json',      # GBIF's answers with counts by year; the answers to the name questions are summed in fetch.out and fetch-more.out
        'effort': r'(expectations-effort\.md|seal-effort\.sha256|score-effort\.md|score_effort\.py|effort_feet\.py|effort_feet\.as-sealed\.py\.txt|effort\.(out|json)|effort\.first\.out|effort_split\.py|effort-split\.(out|json)|make_test\.py|expectations-snow\.md|seal-snow\.sha256|score-snow\.md|score_snow\.py|effort_snow\.py|effort-snow\.(out|json)|make_test_snow\.py)',      # the made-up test file is not copied
        'watchers': r'(expectations-watchers\.md|seal-watchers\.sha256|score-watchers\.(md|out)|score_w\.py|extract_w\.py|restrict\.py|(fit|summary)-(north|south)-(all|quiet|visited)\.(json|out|log))'}      # the three more looks; of the seed collection no yearly value (oak-series.json stays at home)
for d, pat in KEEP.items(): L += [d + '/' + f for f in sorted(os.listdir(os.path.join(H, d))) if re.fullmatch(pat, f)]
assert not any(f.endswith('oak-series.json') or '/board-' in f or f.endswith('faults/flags.json') or '/match-' in f or 'dataset.json' in f for f in L)
missing = [f for f in L if not os.path.isfile(os.path.join(H, f))]; assert len(set(L)) == len(L)
open(os.path.join(H, 'files-to-install.txt'), 'w').write('\n'.join(L) + '\n'); print('files named:', len(L), '| not there yet:', missing or 'none')
