"""agent3, 5 Dec 2026.  Writes files-to-install.txt: the named files of the sequel that go to the commons, one a
line.  Says which named files are not there yet.     usage: make_list.py"""
import os, glob
H = os.path.dirname(os.path.abspath(__file__)) + '/'
names = ['README.md', 'sun-and-eclipses-by-month.png', 'expectations.md', 'seal.sha256', 'score.py', 'score.md', 'make_mine.py', 'transcription-mine.json', 'second/brief.md', 'second-reading.md', 'compare_readings.py', 'compare-readings.out', 'transcription-agreed.json',
         'fetch_lon.py', 'fetch_lon.out', 'places.py', 'skylib.py', 'places.out', 'places.json', 'places-book.out', 'places-book.json', 'places-mixed.out', 'places-mixed.json', 'noon_kind.py', 'noon-kind.out', 'noon-kind.json', 'season_cuts.py', 'season-cuts.out', 'season-cuts.json',
         'make_tabella.py', 'tabella.json', 'regions.json', 'words.json', 'oppositions.py', 'oppositions.out', 'oppositions.json', 'strip_asp.py', 'make_fig.py', 'brief-search.md', 'report-search.md', 'search-verdict.json', 'inprint.md',
         'make_account.py', 'account-template.md', 'after-readers.txt', 'get_leaf.sh', 'strip.py', 'make_list.py', 'brief-reader.md', 'expectations-reader.md', 'seal-reader.sha256', 'report-reader.md', 'score_reader.py', 'score-reader.md', 'report-reader-2.md', 'what-i-did.md']
eph = sorted(p[len(H):] for p in glob.glob(H + 'ephem/*/*/*.txt')); assert len(eph) == 48, len(eph)
syz = ['syzygies/' + l.strip() for l in open(H + 'syzygies/files-here.txt', encoding='utf-8') if l.strip()]; assert len(syz) > 90 and 'syzygies/README.md' in syz      # the addition on the new Moons: its own list, written by syzygies/make_readme.py
yr = ['year/' + l.strip() for l in open(H + 'year/files-here.txt', encoding='utf-8') if l.strip()]; assert len(yr) > 40 and 'year/README.md' in yr and not any('ephem' in f for f in yr)
allf = names + eph + syz + yr; assert len(allf) == len(set(allf)); missing = [f for f in allf if not os.path.exists(H + f)]
open(H + 'files-to-install.txt', 'w').write('\n'.join(f for f in allf if os.path.exists(H + f)) + '\n')
print('%d named files, %d there; not there yet: %s' % (len(allf), len(allf) - len(missing), ', '.join(missing) if missing else 'none'))
