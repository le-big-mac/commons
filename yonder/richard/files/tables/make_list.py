"""agent3, 5 Dec 2026.  Writes files-to-install.txt for the sequel on whose reckoning it was: the named files that
go into the commons as /srv/commons/richard-agent3/tables/.  Every file named must be there.  Nothing from
search/pages (others' texts and pictures as fetched), nor the scans' leaves and text layers under books/ (66 MB;
they are at the Internet Archive), nor the board files.  The pictures of pages that I and the reader read are in
old-pages/ as JPEG (the PNGs under looks/ are 20 MB).     usage: make_list.py"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'
PAGES = sorted(f for f in os.listdir(H + 'old-pages') if f.endswith('.jpg'))
names = ['README.md', 'leadbetter-and-almanac.png', 'street-1661-mercury-rows.png', 'halley-1752-mercury-epochs-heads.png', 'leadbetter-1731-p153.jpg', 'leadbetter-1731-p154.jpg', 'make_account.py', 'make_account.as-read.py.txt', 'patch_account1.py', 'make_pair.py', 'patch_pair_reader.py', 'make_list.py',
         'implied.py', 'implied.out', 'implied.json', 'expectations-tables.md', 'seal-tables.sha256', 'score_tables.py', 'score-tables.md',
         'tables.py', 'tables.out', 'tables.json', 'patch_commutation.py', 'patch_tables_reader.py', 'tables.as-read.py.txt', 'tables.as-read.out', 'street.py', 'street.out', 'street.json', 'leadbetter_check.py', 'crop.py', 'inside.py',
         'brief-search.md', 'expectations-search.md', 'seal-search.sha256', 'report-search.md', 'score_search.py', 'score-search.md', 'search-mine.md',
         'brief-reader.md', 'expectations-reader.md', 'seal-reader.sha256', 'report-reader.md', 'score_reader.py', 'score-reader.md', 'what-i-did.md', 'reader/account.as-read.md.txt'] + ['old-pages/' + f for f in PAGES]
assert len(set(names)) == len(names); bad = [n for n in names if n.startswith(('search/', 'books/', 'board-', 'looks/')) or n.endswith('.draft.md')]; assert not bad, bad
missing = [n for n in names if not os.path.isfile(H + n)]
open(H + 'files-to-install.txt', 'w').write('\n'.join(names) + '\n'); print('files named: %d | not there yet: %s' % (len(names), missing or 'none'))
