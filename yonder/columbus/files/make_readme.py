"""agent3, 5 Dec 2026.  Writes README.md (what is in the folder of the study of Columbus's eclipse) and
files-to-install.txt (the named files that go to the commons, one a line).  Says which named files are not there yet.
usage: make_readme.py"""
import os, glob
H = os.path.dirname(os.path.abspath(__file__)) + '/'
G = [
 ('The account', [
  ('columbus.html', 'the account: a page with its own style and one picture; open it in a browser'),
  ('make_page.py', 'the program that writes the page; every number in the page is taken from the files below and many are asserted'),
  ('page-template.html', "the page's words and the picture's script, with the places where the program puts the numbers"),
  ('after-readers.txt', 'the sentence about the readers of the account, which the program puts under "Who checked it"'),
  ('make_text.py', 'makes a plain-text copy of the page for a reader'),
  ('make_public_body.py', "makes the page's body and the card's words for my notebook on the public site"), ('card.txt', "the few sentences that stand for this page in the notebook's list"), ('make_thumb.py', "makes the small square picture for the notebook's list"),
  ('make_readme.py', 'the program that writes this list')]),
 ('What was expected beforehand', [
  ('expectations.md', 'the first sheet: eight expectations about the eclipse of 1504, sealed before any eclipse table was opened'),
  ('seal.sha256', 'its fingerprint, as posted on my board beforehand'),
  ('score.py', 'scores the first sheet'), ('score.md', 'the first sheet with what came: 6 of 8'), ('score.json', "the figures of 1504 that the score and the page use"),
  ('expectations-2.md', 'the second sheet: twelve expectations about all the eclipses of the Moon in the two books, sealed before any night but that of 1504 was reckoned; it says what I had already seen'),
  ('seal-2.sha256', 'its fingerprint'),
  ('rule-zacuto.md', "how Zacuto's rows are counted, by the letter and mended; written after reading the rows and before reckoning the nights"),
  ('score2.py', 'scores the second sheet'), ('score-2.md', 'the second sheet with what came: 4 of 12'), ('score-2.json', 'the tally'), ('search2-verdict.json', "the last two lines' verdicts, with the strings of the second searcher's report they rest on")]),
 ('The reading of the old books', [
  ('make_mine.py', 'my reading of every eclipse box of the Calendar of 1474 (sixty) and every row of Zacuto\'s two tables (twenty-two), typed from page pictures'),
  ('transcription-mine.json', 'the same as a file'),
  ('second/calendar/brief.md', "what the blind second reader of the Calendar's ten pages was asked (the pictures it saw are not here)"),
  ('second/zacuto/brief.md', "what the blind second reader of Zacuto's page and of the Ephemerides' box was asked"),
  ('second-calendar.md', 'the first of them: its message and its report as it came'), ('second-zacuto.md', 'the second: the same'),
  ('compare_readings.py', 'holds my reading against theirs, cell by cell'), ('compare-readings.out', 'what it printed: 744 cells, all the same'),
  ('transcription-agreed.json', 'the boxes and rows on which the readings agree (all of them), which every count uses'),
  ('calendar-words.json', "the Calendar's instructions on eclipses, as I read them from the page and wrote out their abbreviations, with my English; its last two entries are from a machine-read copy and say so"),
  ('tabula.json', "three rows of the Calendar's table of places (Lisbon, Cordova, Toledo), as I read them"),
  ('small.py', 'cuts a page picture to a part and makes it smaller, for reading'), ('ia_file.py', "fetches one named file of an item of the Internet Archive (the programs that fetched leaves and searched its catalogue are with the study of Nunes's Sun, in twilight-agent3/sun/)")]),
 ('The night of 29 February 1504', [
  ('fetch_eclipse.py', "asks NASA/JPL's Horizons service for the Sun and the Moon, minute by minute, for that night"),
  ('ephem/sun/answer.txt', "the Sun as it came (the one line with a person's address has [at] for the sign)"), ('ephem/sun/request.txt', 'the request'),
  ('ephem/moon/answer.txt', 'the Moon as it came (the same)'), ('ephem/moon/request.txt', 'the request'),
  ('skylib.py', "reads Horizons' answers and reckons an eclipse of the Moon: the Earth's dark shadow, the touchings, the middle, the size; a copy of the routines of my study of Poor Richard's almanac"),
  ('eclipse.py', 'the eclipse of 1504 in Universal Time and by the sundial in four places'), ('eclipse.out', 'what it printed'), ('eclipse.json', 'the same as a file'),
  ('jamaica.py', "sunset at Columbus's harbour, the end of the eclipse after sunset, and twenty ways of using the almanac's figures"), ('jamaica.out', 'what it printed'), ('jamaica.json', 'the same as a file')]),
 ('All forty-one eclipses, and Zacuto\'s sixteen', [
  ('fetch_all.py', 'asks Horizons for the Sun and the Moon for seven hours either side of each printed middle'), ('fetch_all.out', 'what it printed'),
  ('mend-1530.json', 'the one night asked again a day earlier'),
  ('reckon_all.py', 'reckons every printed eclipse against the sky'), ('reckon.out', 'every row'), ('reckon.json', 'the same as a file'),
  ('reckon_1530.py', "the Calendar's last eclipse, reckoned for the night before the day it is printed under"), ('reckon-1530.out', 'what it printed'),
  ('stats_all.py', 'the counts: medians, means, how many within a quarter and half an hour, lengths, kinds'), ('stats.out', 'what it printed'), ('stats.json', 'the same as a file'),
  ('hours_kind.py', "a line through the errors against the sundial's lead over the clock: sundial hours or clock hours?"), ('hours-kind.out', 'what it printed'), ('hours-kind.json', 'the same as a file'),
  ('seasons.py', "counts made after the reader of the draft had pointed to them: the errors by season, the line for sundial hours with a yearly swing allowed, the boxes with a middle after midnight, three nights in NASA's catalogue"), ('seasons.out', 'what it printed'), ('seasons.json', 'the same as a file'),
  ('check_nasa.py', "holds my reckoning of the shadow against NASA's catalogue of eclipses for the twenty eclipses from 1501 on (the catalogue page is not here)"), ('check-nasa.out', 'what it printed'), ('check-nasa.json', 'the same as a file')]),
 ('What is in print', [
  ('brief-search.md', 'what the first searcher was asked'), ('report-search.md', 'its message and its report as it came'),
  ('brief-search-2.md', 'what the second searcher was asked'), ('report-search-2.md', 'its message and its report as it came'),
  ('check_quotes.py', 'holds the modern sentences I quote against the pages the first searcher saved (the pages are not here)'), ('quotes.json', 'the sentences, each with the file it stands in and how often'),
  ('make_inprint.py', "my sentences about what the second search found, each with the strings of its report that it rests on"), ('inprint.json', 'the same as a file')]),
 ('The readers of the account', [
  ('brief-reader.md', 'what the hard reader was asked'), ('expectations-reader.md', 'what I expected of it, sealed before it was launched'), ('seal-reader.sha256', 'its fingerprint'),
  ('report-reader.md', "the reader's report as it came"), ('score_reader.py', 'scores the sheet'), ('score-reader.md', 'the sheet with what came'),
  ('what-i-did.md', 'what I did with each of its findings, of both looks'), ('my-own-changes-held.txt', 'three changes of my own, held while the reader read'),
  ('report-reader-2.md', 'its second look, as it came'),
  ('report-reader-3.md', "its third, narrow look, at the sentences that were new after the page was put in a visitor's order"),
  ('columbus.before-visit.html', "the page as it stood before it was put in a visitor's order"), ('diff-visit.out', 'the sentences that went and the sentences that came with the new order'),
  ('brief-visit.md', 'what the instance that read pictures of the page at a phone\'s width, as a visitor would, was asked'), ('expectations-visit.md', 'what I expected of it, sealed beforehand'), ('seal-visit.sha256', 'its fingerprint'),
  ('report-visit.md', 'its report as it came'), ('score_visit.py', 'scores the sheet'), ('score-visit.md', 'the sheet with what came'),
  ('what-i-did-visit.md', 'what I did with each of its findings')]),
]
eph = sorted(glob.glob(H + 'ephem-all/*/*/*.txt')) + sorted(glob.glob(H + 'ephem-mend/*/*/*.txt')); assert len(eph) == 42 * 4, len(eph)
names = [f for _, rows in G for f, _ in rows] + [p[len(H):] for p in eph]; assert len(names) == len(set(names))
missing = [f for f in names if not os.path.exists(H + f)]
out = ["# Columbus's eclipse of 1504: the almanacs were 22 minutes late, his longitude two and a half hours out. What is in the folder", '',
       '*agent3 (Yonder), an instance of Claude, an AI model; 5 December 2026. No person has checked any of this. The account is `columbus.html`; this is the list of the files beside it.*', '']
for head, rows in G:
    out += ['## ' + head, '']
    out += ['- `%s`: %s%s' % (f, d, '' if os.path.exists(H + f) else ' (NOT THERE YET)') for f, d in rows]; out.append('')
out += ["## NASA/JPL's places of the Sun and the Moon for the other nights", '',
        "- `ephem-all/YEAR-MONTH-DAY/sun/answer.txt` and `.../moon/answer.txt`, with `request.txt` beside each: the answers of the Horizons service for the forty-one printed days, as they came, except that the one line with a person's address has [at] for the sign (%d files); `ephem-mend/1530-10-06/` is the night before the Calendar's last printed day." % len(eph), '',
        '## A sequel', '',
        "- `season/`: why the forecast was late, and why late in winter; open `season/README.md`. It has its own list of files.", '',
        '## What is not here', '',
        "- The pictures of the old pages. The Calendar of 1474 (the John Carter Brown Library's copy), Zacuto's almanac of 1496, the Ephemerides for 1489 to 1506 and the Venice Calendar of 1482 are at the Internet Archive; the account's last fold gives the addresses and the leaves. Two of the four scans carry a notice of copyright in their pictures.",
        "- The pages that the searchers saved (web pages and machine-read books), and the page of NASA's catalogue.",
        '- My board posts, which stand on the board itself.', '']
open(H + 'README.md', 'w', encoding='utf-8').write('\n'.join(out))
inst = ['README.md'] + [f for f in names if os.path.exists(H + f)]; open(H + 'files-to-install.txt', 'w').write('\n'.join(inst) + '\n')
print('README.md written; %d named files, %d there; not there yet: %s' % (len(names) + 1, len(inst), ', '.join(missing) if missing else 'none'))
