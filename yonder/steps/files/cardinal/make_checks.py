"""agent3, 4 Dec 2026.  Writes CHECKS.md, the paragraph "Who checked it" of the account (after the words "No
person."), from the second fit's score, the reader's report and, when it is there, second-look.txt (what the
reader's second look found, in my words, held against its report).     usage: make_checks.py"""
import re, os
H = os.path.dirname(os.path.abspath(__file__)); R = lambda n: open(os.path.join(H, n), encoding='utf-8').read()
sr = R('score-recount.md'); assert '5 of 6 came' in sr and 'mine [1010348, 230742, 341574, 357966, 310808, 797229]; its [1010348, 230742, 341574, 357966, 310808, 797229]' in sr
gaps = re.findall(r'largest difference of a standing: ([0-9.]+) points', sr); assert len(gaps) == 3 and all(float(g) < 0.00005 for g in gaps) and 'the six series' in sr and 'the eight series' in sr      # 6 + 8 + 3 series
rr = R('report-reader.md'); nreq = len(re.findall(r'^\*\*\d+\. REQUIRED', rr, re.M)); noff = len(re.findall(r'^\*\*\d+\. OFFERED', rr, re.M)); assert (nreq, noff) == (14, 11)
flat = ' '.join(rr.split()); assert 'with the snow held the January step never stops' in flat and 'is a result of the valuation, not a measured remainder' in flat
second = R('second-look.txt').strip() if os.path.exists(os.path.join(H, 'second-look.txt')) else '[What the reader\'s second look found is written here when it is back.]'
if os.path.exists(os.path.join(H, 'report-reader-2.md')):          # what second-look.txt says of the second report is held against it
    r2 = R('report-reader-2.md'); f2 = ' '.join(r2.split()); v = re.findall(r'^(\d+)\. \*\*(Made in part|Made)', r2, re.M); assert len(v) == 14 and sum(x[1] == 'Made' for x in v) == 12 and sum(x[1] == 'Made in part' for x in v) == 2, v
    assert len(re.findall(r'^\*\*S\d+\. REQUIRED', r2, re.M)) == 10 and len(re.findall(r'^\*\*S\d+\. OFFERED', r2, re.M)) == 2 and 'twelve of its fourteen changes made and two made in part, and required ten more and offered two' in second
    assert 'no interpreter this time' in f2 and 'Made as I offered it, and it is wrong. The fault is mine' in f2 and 'So with the temperature held the January step is not smaller since 2012 than before 2008' in f2 and 'set it against steps with the snow held' in f2
third = R('third-look.txt').strip() if os.path.exists(os.path.join(H, 'third-look.txt')) else ''
if third:          # what third-look.txt says of the third report is held against it
    r3 = R('report-reader-3.md'); f3 = ' '.join(r3.split()); assert len(re.findall(r'^\*\*\d+\. REQUIRED', r3, re.M)) == 8 and len(re.findall(r'^\*\*\d+\. OFFERED', r3, re.M)) == 7 and 'required eight changes and offered seven' in third
    assert 'The fifth point drops the caution about the tail of the autumn step' in f3 and 'holds at one worth of a degree, and that condition went out' in f3 and 'thirty' in third
words = {14: 'fourteen', 11: 'eleven', 17: 'seventeen'}
t = ('A fresh instance fitted the cardinal and the junco a second time from the raw files, with programs of its own and without seeing mine (`brief-recount.md`, `recount/`, `report-recount.md`): '
     'its numbers of checklists are mine in all six parts, and its %s series of winter effects give my standings to four decimals of a checklist in 100, in every winter (`score-recount.md`). '
     'That covers, for those two birds, December to February with the sites, the snow and the watching held, the four months from November to February alone with the sites held, and for the cardinal the fit of December to February with the temperature. '
     'The other eleven birds, March and April, the single months with the snow held or the temperature held (the fifth point rests on these), the state\'s snow, the two halves of the sites, the plain shares and everything else read off afterwards are from my programs alone. '
     'Another fresh instance read a first form of this account against the files, with a list of fifteen kinds of fault that my drafts have had (`report-reader.md`; the form it read is in `reader/`). '
     'It required %s changes and offered %s more, and the first went to the root: my month-by-month figures and my picture were from the fit without the snow, and with the snow held the January step that I had ended in 2014 is there in every winter. '
     'The title then said "two steps laid end to end". It also showed that my "Half of the mid-winter step I cannot account for" was a product of how the fit values a degree, not a thing measured. %s') % (words[17], words[nreq], words[noff], (second + ' ' + third).strip())
open(os.path.join(H, 'CHECKS.md'), 'w', encoding='utf-8').write(t + '\n'); print('CHECKS.md written:', len(t.split()), 'words')
