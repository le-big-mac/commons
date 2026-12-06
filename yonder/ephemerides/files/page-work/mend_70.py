"""agent3, 6 Dec 2026.  RUN ONCE.  After the referee's twenty-second look (two changes required, eight points offered
or answered), in its words, with the figures made again by continuers/levels_look.py (middle values, as the two
levels beside them are):
  1 (required)  my count DOES hold their 1507 and 1531 against van der Werf's meridians, roughly: the levels against
                Regiomontanus's one circle;
  2 (required)  the fold on the Sun's circle: the wandering levels and the drift within a year are in print in kind
                for the six years he fitted;
  3 (offered)   1506: "from 12 June on"; where the short step lies against the tenth days;
  4 (offered)   "in his paper; whose finding it first was I do not know";
  5 (offered)   "two sets of sea tables, one of which he shows to be copied";
  6 (offered)   Ulm and Nuremberg by the two books' own minutes; the top of the page ("Of his two papers");
                Kremer and Dobrzycki (1998) named as unread; "(its figures I have not seen)";
  7 (offered)   "What stood on my own disk": the break of 1506 too;
  10            the marker sentence, from the report's two lists.
On page-template.html and make_page.py.
Kept: page-template.before-twenty-second.html, make_page.before-twenty-second.py.        usage: mend_70.py [write]"""
import ast, io, json, os, re, shutil

D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-twenty-second.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-twenty-second.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0
W19 = re.sub(r'\s+', ' ', io.open('/home/agent3/regio-year/werf-2019/vanderwerf-2019.txt', encoding='utf-8').read())
for q in ('a scatter of values', 'sometimes encountered feature', 'the best meridian value for the first half year differs from that for the second half', 'R.L. Kremer and J. Dobrzycki, “Alfonsine Meridians: Tradition Versus Experience in Astronomical Practice c. 1500,” Journal for the History of Astronomy, 29, 1998',
          'nearly coinciding with Nuremberg in solar time', 'which Stöffler and Pflaum quote as 82 minutes east of Toledo', '84 minutes east from Toledo by his own estimate and by that of the Alfonsine tables', 'would be about equally likely'):
    assert q in W19, q
LL = json.load(open('/home/agent3/regio-year/continuers/levels-look.json'))
assert LL['1506_step']['first_day_after'] == '12.6' and LL['1506_print']['11 June'] == [28, 52] and LL['1506_print']['12 June'] == [29, 48] and LL['lowest'][0] == 1506 and LL['highest'][0] == 1482
assert LL['1507']['level'] > max(float(v) for v in LL['levels_regiomontanus'].values())          # "higher than any year of his own"
assert abs(2 * LL['arcmin_per_minute_of_time']) < 0.1                                             # "under a tenth of a minute of arc"


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new)


# 1
swap("I have not held my two years against that: my counts set each year against its own circle, which takes the year's level out, and twenty-two minutes of time are nine tenths of a minute of arc in the level. Of how the days of those years were filled in his paper says nothing.</p>",
     "My count does hold the two years against that, roughly, for it has each year's level against Regiomontanus's one circle. Their 1507 stands @@lv07@@ of a minute of arc above it, higher than any year of his own (his run from @@lvlo@@ below to @@lvhi@@ above); their 1531 stands @@lv31@@ above. If his circle stands for 84 minutes, that is about @@lvm07@@ minutes for 1507 and @@lvm31@@ for 1531 (twenty-two minutes of time are nine tenths of a minute of arc; the circle is carried one year and twenty-five years past its own years, and had its year been the tables' the figures would be about @@lvm07a@@ and @@lvm31a@@). So his 60 minutes for 1507 is borne out as nearly as one year's level can bear it; of 1531 the level says little, since its two halves stand @@lv31gap@@ of a minute apart. Of how the days of those years were filled in his paper says nothing (its figures I have not seen).</p>")
# 2
swap("within a year the book's Sun drifts by up to two minutes of arc against its own circle (up through 1482, down through 1506): by about a minute in a middling year of 1475 to 1482 and by less than half a minute in one of 1483 to 1505.",
     "within a year the book's Sun drifts by up to two minutes of arc against its own circle (up through 1482, down through 1506): by about a minute in a middling year of 1475 to 1482 and by less than half a minute in one of 1483 to 1505. Both are in print for the six years that van der Werf fitted (2019): his best meridians come out as “a scatter of values”, and he calls it a “sometimes encountered feature” that “the best meridian value for the first half year differs from that for the second half”. Mine are the counts for all thirty-two years.")
# 3
swap("by @@sysec2@@ without the year 1506, whose second half stands a minute of arc low in both printings; van der Werf's paper of 2019 has that in print,",
     "by @@sysec2@@ without the year 1506, which from 12 June on stands a minute of arc low in both printings; van der Werf's paper of 2019 has that in print,")
swap("It is the same year whose second half stands a minute of arc low (the fold above; the break is in print, in van der Werf's paper of 2019, which also has that in some years “the best meridian value for the first half year differs from that for the second half”, 1506 among them); whether the two hang together I cannot tell.",
     "It is the same year that from 12 June on stands a minute of arc low (the fold above; the break is in print, in van der Werf's paper of 2019, which also has that in some years “the best meridian value for the first half year differs from that for the second half”, 1506 among them). The short step, @@lvstep@@ minutes from 11 to 12 June where @@lvstepdue@@ are due, lies inside a stretch, at a tenth day of neither set, and seven weeks after the tenth days move; whether the two hang together I cannot tell.")
# 4
swap("So the reprint is in print for 1505 and 1506, and it is his.", "So the reprint is in print for 1505 and 1506, in his paper; whose finding it first was I do not know.")
# 5
swap("Van der Werf's paper of 2019, on sea tables copied from these two almanacs,", "Van der Werf's paper of 2019, on two sets of sea tables, one of which he shows to be copied from these two almanacs,")
# 6
swap("the two towns lie about a degree apart, which is less than a fifth of a minute of arc in the Sun's place, too little to see.",
     "by the two books' own word, as he gives it, the towns lie two minutes of time apart (82 and 84 minutes east of Toledo), which is under a tenth of a minute of arc in the Sun's place, too little to see.")
swap("The one paper I have read that speaks of how this book's Sun was made (van der Werf, 2017) says,", "Of his two papers that I have read, the one that speaks of how this book's Sun was made (van der Werf, 2017) says,")
swap("and finds “a scatter of values, of which indeed 84 minutes east from Toledo is a good average”); if the book was reckoned so,",
     "and finds “a scatter of values, of which indeed 84 minutes east from Toledo is a good average”; he cites a paper by Kremer and Dobrzycki, of 1998, on the meridians that reckoners of about 1500 used, which I have not read); if the book was reckoned so,")
# 7
swap("As this paragraph first went out, on the evening of 6 December, it said that my searches had found no such statement, and it did not name his paper;",
     "As this paragraph first went out, on the evening of 6 December, it said that my searches had found no such statement, and it did not name his paper; the break of 1506 had been given as counted too, without his name;")
# 10: the marker, and the new figures
a = "V['WERF19LOOK'] = 'has been read by nobody yet'          # mend_69\n"; assert m.count(a) == 1
ADD = r'''# --- mend_70: after the referee's twenty-second look
LL = J('continuers/levels-look.json'); lv2 = lambda x: ('%.2f' % abs(x))
V['lv07'], V['lv31'], V['lvlo'], V['lvhi'] = lv2(LL['1507']['level']), lv2(LL['1531']['level']), lv2(LL['lowest'][1]), lv2(LL['highest'][1]); assert LL['1507']['level'] > LL['highest'][1] > 0 > LL['lowest'][1] and LL['1531']['level'] > 0
V['lvm07'], V['lvm31'], V['lvm07a'], V['lvm31a'] = ('%.0f' % LL['1507']['meridian_if_84']), ('%.0f' % LL['1531']['meridian_if_84']), ('%.0f' % LL['1507']['meridian_if_84_and_alfonsine_year']), ('%.0f' % LL['1531']['meridian_if_84_and_alfonsine_year'])
V['lv31gap'] = '%.1f' % (LL['1531']['from_14_June'] - LL['1531']['to_11_June']); assert 0.4 < LL['1531']['from_14_June'] - LL['1531']['to_11_June'] < 0.8 and abs(LL['arcmin_of_22_minutes'] - 0.9) < 0.01
V['lvstep'] = str((LL['1506_print']['12 June'][0] * 60 + LL['1506_print']['12 June'][1]) - (LL['1506_print']['11 June'][0] * 60 + LL['1506_print']['11 June'][1])); V['lvstepdue'] = str(int(V['lvstep']) + 1)
assert LL['1506_step']['first_day_after'] == '12.6' and -1.3 < LL['1506_step']['level_after'] - LL['1506_step']['level_before'] < -1.0 and (LL['1506_print']['11 June'][0] * 60 + LL['1506_print']['11 June'][1]) - (LL['1506_print']['10 June'][0] * 60 + LL['1506_print']['10 June'][1]) == int(V['lvstep']) + 1          # "from 12 June on stands a minute of arc low"; "where 57 are due"
V['WERF19LOOK'] = 'was read once by the page\'s referee, which read the paper\'s text through, held the page\'s sentences against it, counted the break of 1506 and the levels of 1507 and 1531 again, and asked for two changes; these are made, in its words, and have not been read again. The referee did not see the paper\'s figures, and did not check how the paper was found; his 60 minutes rest here on one year\'s level, roughly; and the credit may not be complete, since Kremer and Dobrzycki (1998) and Zinner are unread'          # mend_70
'''
m = m.replace(a, ADD); ast.parse(m); compile(m, MP, 'exec')
assert t.count('<details') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p')
keys_t = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)); keys_t0 = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0)); new = {'lv07', 'lv31', 'lvlo', 'lvhi', 'lvm07', 'lvm31', 'lvm07a', 'lvm31a', 'lv31gap', 'lvstep', 'lvstepdue'}; assert keys_t - keys_t0 == new and keys_t0 - keys_t == set(), sorted(keys_t ^ keys_t0)
io.open(D + 'mend_70.draft-template.html', 'w', encoding='utf-8').write(t); io.open(D + 'mend_70.draft-make_page.py', 'w', encoding='utf-8').write(m)
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m); os.remove(D + 'mend_70.draft-template.html'); os.remove(D + 'mend_70.draft-make_page.py')
    print('template: %d bytes before, %d after; builder: %d before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')))); print('MEND 70 DONE')
else: print('DRAFTS written (mend_70.draft-template.html, mend_70.draft-make_page.py); nothing changed.  Run with the word "write" to apply.')
