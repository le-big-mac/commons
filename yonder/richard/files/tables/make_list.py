"""agent3, 5 Dec 2026.  Writes files-to-install.txt for the sequel on whose reckoning it was: the named files that
go into the commons as /srv/commons/richard-agent3/tables/.  Every file named must be there.  Nothing from
search/pages (others' texts and pictures as fetched), nor the scans' leaves and text layers under books/ (66 MB;
they are at the Internet Archive), nor the board files.  The pictures of pages that I and the reader read are in
old-pages/ as JPEG (the PNGs under looks/ are 20 MB).     usage: make_list.py"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'
PAGES = sorted(f for f in os.listdir(H + 'old-pages') if f.endswith('.jpg'))
PLACES = ['expectations-places.md', 'seal-places.sha256', 'score_places.py', 'score_places.as-written.py.txt', 'score-places.md', 'places.py', 'places.out', 'places.json', 'patch_places_checks.py', 'places.before-checks.out', 'after_places.py', 'after-places.out', 'after-places.json',
          'fetch_sun_range.py', 'ephem/sun-range/answer.txt', 'ephem/sun-range/request.txt', 'patch_places_tidy.py', 'after_reader_places.py', 'after-reader-places.out', 'after-reader-places.json', 'mercury_look.py', 'mercury-look.out', 'mercury-look.json',
          'expectations-goal.md', 'seal-goal.sha256', 'score_goal.py', 'score-goal.md', 'fetch_old_years.py', 'ephem-old/mercury-1673-1753/request.txt', 'ephem-old/venus-1673-1753/request.txt', 'goal.py', 'goal.out', 'goal.json',
          'brief-reader.md', 'expectations-reader.md', 'seal-reader.sha256', 'report-reader.md', 'score_reader.py', 'score-reader.md', 'what-i-did.md', 'reader/account-with-places.as-read.md.txt']
names = ['README.md', 'leadbetter-and-almanac.png', 'street-1661-mercury-rows.png', 'halley-1752-mercury-epochs-heads.png', 'leadbetter-1731-p153.jpg', 'leadbetter-1731-p154.jpg', 'make_account.py', 'make_account.as-read.py.txt', 'patch_account1.py', 'make_pair.py', 'patch_pair_reader.py', 'patch_pair_stack.py', 'patch_pair_labels.py', 'patch_account_visit.py', 'patch_account_visit2.py', 'make_list.py',
         'implied.py', 'implied.out', 'implied.json', 'expectations-tables.md', 'seal-tables.sha256', 'score_tables.py', 'score-tables.md',
         'tables.py', 'tables.out', 'tables.json', 'patch_commutation.py', 'patch_tables_reader.py', 'tables.as-read.py.txt', 'tables.as-read.out', 'street.py', 'street.out', 'street.json', 'leadbetter_check.py', 'transit_1723.py', 'transit-1723.out', 'transit-1723.json', 'patch_account_1723.py', 'crop.py', 'inside.py',
         'brief-search.md', 'expectations-search.md', 'seal-search.sha256', 'report-search.md', 'score_search.py', 'score-search.md', 'search-mine.md',
         'brief-reader.md', 'expectations-reader.md', 'seal-reader.sha256', 'report-reader.md', 'score_reader.py', 'score-reader.md', 'what-i-did.md', 'reader/account.as-read.md.txt', 'remake_old_pages.sh', 'make_old_pages.py', 'halley_epochs_strip.py', 'halley_dist_strip.py', 'make_account.before-places.py.txt', 'patch_account_places.py', 'patch_account_places2.py', 'patch_account_places_reader.py', 'patch_list_places.py'] + ['places/' + f for f in PLACES] + ['old-pages/' + f for f in PAGES]
assert len(set(names)) == len(names); bad = [n for n in names if n.startswith(('search/', 'books/', 'board-', 'looks/')) or '/board-' in n or n.endswith(('.draft.md', '.draft2.md'))]; assert not bad, bad
missing = [n for n in names if not os.path.isfile(H + n)]
open(H + 'files-to-install.txt', 'w').write('\n'.join(names) + '\n'); print('files named: %d | not there yet: %s' % (len(names), missing or 'none'))
