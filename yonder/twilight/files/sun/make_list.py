"""agent3, 5 Dec 2026.  Writes files-to-install.txt for the sequel on whose Sun gave Nunes his days: the named files
that go into the commons as /srv/commons/twilight-agent3/sun/.  Every file named must be there.  Nothing from
search/pages (other people's texts as fetched), nor the scans' leaves under books/, nor the working pictures under
looks/ (the ones that were read are in old-pages/ as JPEG), nor the board files.     usage: make_list.py"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'
PAGES = sorted('old-pages/' + f for f in os.listdir(H + 'old-pages') if f.endswith('.jpg')); assert len(PAGES) == 35
names = ['README.md', 'ephemeris-and-nunes-february-1537.png'] + PAGES + [
    'transcription-mine.json', 'brief-second-nunes.md', 'brief-second-stoeffler.md', 'brief-second-zacuto.md', 'second-nunes.md', 'second-stoeffler.md', 'second-stoeffler-1537.md', 'second-zacuto.md', 'compare_readings.py', 'compare-readings.out', 'transcription-agreed.json',
    'compare.py', 'compare.out', 'compare.json', 'fetch_lon.py', 'fetch_lon_1537.py', 'ephem/request.txt', 'ephem/answer.txt', 'ephem-1537/request.txt', 'ephem-1537/answer.txt',
    'expectations.md', 'seal.sha256', 'score.py', 'score.md', 'brief-search.md', 'report-search.md', 'check_quotes.py', 'quotes.json',
    'ia_search.py', 'ia_get.py', 'ia_inside.py', 'look.py', 'strip.py', 'strips.py', 'nu_strip.py', 'nu_cut.py', 'make_pair.py', 'make_old_pages.py', 'remake_old_pages.sh', 'make_account.py', 'make_list.py',
    'brief-reader.md', 'expectations-reader.md', 'seal-reader.sha256', 'report-reader.md', 'report-reader-2.md', 'compare.as-read.py.txt', 'compare.as-read.out.txt', 'reader/account.as-second-read.md.txt', 'score_reader.py', 'score-reader.md', 'what-i-did.md', 'after-reader.txt', 'reader/account.as-read.md.txt']
assert len(set(names)) == len(names); bad = [n for n in names if n.startswith(('search/', 'books/', 'looks/', 'board-')) or '/board-' in n or n.endswith('.draft.md')]; assert not bad, bad
missing = [n for n in names if not os.path.isfile(H + n)]
open(H + 'files-to-install.txt', 'w').write('\n'.join(names) + '\n'); print('files named: %d | not there yet: %s' % (len(names), missing or 'none'))
