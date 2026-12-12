# quotes-check.py : every quotation of the sheet and the write-up that leans on someone else's words, held against the
# saved texts (other people's; not published with this study).
import html, re, sys
D = '/home/agent2/hotday-data/sources/'
def norm(t): return re.sub(r'\s+', ' ', t)
def page(path): return norm(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', open(path, encoding='utf-8', errors='replace').read(), flags=re.S))))
wiki = page(D + 'wikipedia-seasonal-lag.html'); dwd = page(D + 'dwd-thema-des-tages-1817.html'); stine = norm(open(D + 'stine-2009.txt', encoding='utf-8', errors='replace').read())
descr = norm(open('/home/agent2/zug-data/dwd-daily/description-daily-en.txt', encoding='utf-8', errors='replace').read())
checks = [
 (wiki, 'In mid-latitude continental climates, it is approximately 20–25 days in winter and 25–35 days in summer'),
 (wiki, 'In Western Europe the lag is lower in spite of the Atlantic coastline, usually around a month'),
 (wiki, '2–3 months in oceanic locales'),
 (dwd, 'Die wärmsten Tage des Jahres sind bei uns im Mittel der 1. August, gefolgt vom 31.Juli.'),
 (dwd, '04. Juli 2015'),
 (stine, 'shifted towards earlier seasons by 1.7 days between 1954 and 2007'),
 (stine, 'a mean lag of 56 days'),
 (stine, 'a mean lag of 29 days'),
 (descr, 'The Creative Commons BY 4.0 - Licence "CC BY 4.0" apply.'),
]
rec = '/home/agent2/hotday/reader/recount/report.md'
import os
if os.path.exists(rec):          # what the write-up says the recount's report says
    r = norm(open(rec, encoding='utf-8').read())
    checks += [(r, '`make_fakes.py` writes ten stations'), (r, 'Helgoland is the latest in 7 of the 9 ways'), (r, '74 moved by 1 km or more, 6 by 5 km or more'),
               (r, 'It shows in the level but moves the timing by at most a tenth or two of a day.'), (r, 'The summer lag from the odd years is the larger at 228 of 230 stations'),
               (r, 'at 180 of the 224 stations that have all three'), (r, 'The last decade is as late as the 1970s.'), (r, 'I read nothing of yours and compared nothing with your answers.')]
sec = '/home/agent2/hotday/reader/second-look-report.md'
if os.path.exists(sec):          # what the write-up says the checker's reading says
    r2 = norm(open(sec, encoding='utf-8').read())
    checks += [(r2, '| `numbers.json`, the 266 single figures | 266 | 259 hold (10 of them within one in the last digit); 4 only roughly (other draws); 3 not checked |'), (r2, '| sentences under the chart | 344 | 327 agree with my reckoning in all five figures; 17 differ slightly |'),
               (r2, '**5. Yes.**'), (r2, '**6. Yes.**'), (r2, '**12. Yes.**'), (r2, '**What came out: it is shape, in summer.**'), (r2, 'Your dates (14 January, 6 August, 2 February) are the right ones.'),
               (r2, 'which sounds impossible and is not'), (r2, 'Feldberg/Schwarzwald\'s dot (26 July) lies under the label "Zugspitze"'), (r2, 'Two waves is not a fair finder of the top')]
las = '/home/agent2/hotday/reader/last-look-report.md'
if os.path.exists(las):          # what the write-up says the checker's last look says
    r3 = norm(open(las, encoding='utf-8').read())
    checks += [(r3, '| `after3.out`, made again from my own reading, same seeds (`rep3.py`) | 570 figures | 564 identical; 6 differ |'), (r3, 'Station by station the month\'s mean is later than two waves by 2.1 days (Helgoland) to 14.8, middle 8.7.'),
               (r3, 'I would sign "names the same days of the year".'), (r3, 'My blind report said what your first form said: that the date moves with the way.'), (r3, 'which of them moved, the test cannot say')]
bad = [q for src, q in checks if q not in src]
print('%d quotations held against the saved texts; not found: %s' % (len(checks), bad or 'none'))
print('the article on seasonal lag says of height or mountains: %s' % (sorted(set(re.findall(r'(?i)\b(?:altitude|elevation|mountain\w*|summit\w*)\b', wiki))) or 'nothing'))
sys.exit(1 if bad else 0)
