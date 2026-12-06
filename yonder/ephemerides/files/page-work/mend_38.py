"""agent3, 6 Dec 2026.  RUN ONCE.  Two additions after the push of 03:31: Ratdolt's Venice printing has the
mending of January and February 1491 as his Augsburg printing has it; and the two shifted turns and the run of
April 1491, read from the Munich copy, are the first printing's own.  Changes page-template.html and make_page.py;
each old piece must stand exactly once; make_page.py is parsed before it is written.  The page's words as they
stood are kept (page-template.before-turns-first.html).     usage: mend_38.py"""
import os, ast
H = os.path.dirname(os.path.abspath(__file__)) + '/'
FILES = {'t': 'page-template.html', 'm': 'make_page.py'}; S = {k: open(H + f, encoding='utf-8').read() for k, f in FILES.items()}
assert 'where a fresh reckoning would have changed nothing' in S['t'] and "They are the first printing's own" not in S['t'], 'mend_37 has not run, or this mend has'
assert open(H + 'page-template.before-turns-first.html', encoding='utf-8').read() == S['t']
n = 0
def one(k, old, new, what):
    global n
    assert S[k].count(old) == 1, (what, S[k].count(old)); S[k] = S[k].replace(old, new); n += 1; print('%2d %s: %s' % (n, FILES[k], what))
one('t', "but its steps to both neighbours are even with the 30th as first printed. I have not read the Venice printing for these months.</p>", "but its steps to both neighbours are even with the 30th as first printed. Ratdolt's Venice printing of 1484, read afterwards by one reader, has the Augsburg printing's Moon on all @@v91days@@ days of the two months, the 22nd and the 30th among them: the mending stood in his text by 1484, with those two days in it.</p>", 'the Venice printing for January and February 1491')
one('t', "what this page says of the Moon in 1484 to 1487 and in 1489 to 1506, the turns of 1485 and 1493 among them, is said of his printings: of those years I read from the first printing only 1486 and 1498, on the days the aspects need, that one July, and January and February 1491.",
    "what this page says of the Moon in 1484 to 1487 and in 1489 to 1506 is said of his printings, but for what I read from the first printing afterwards, one reader a pair of months: the shifted turns of October 1485 and of January 1493 and the run of April 1491 stand there figure for figure (the same Moon on @@tfsame@@ of @@tfdays@@ days of the six months; the one other is a figure that the reader could not make out). They are the first printing's own, then: the hand left them alone, and Ratdolt printed them as they stood. Beyond those months I read from the first printing, of those years, only 1486 and 1498 on the days the aspects need, that one July, and January and February 1491.", 'the shifted turns are the first printing\'s own')
one('t', "that paragraph @@FOURTHLOOK@@. No person has checked any of this.</p>", "that paragraph @@FOURTHLOOK@@. Two sentences more came after that, from counts made by program (the Venice printing's two months of 1491; the shifted turns read from the first printing), and they @@SIXTHLOOK@@. No person has checked any of this.</p>", 'who has read the two additions')
one('t', "and for July 1498 and January and February 1491 whole, Regiomontanus's own printing", "and for July 1498, January and February 1491, October and November 1485, January and February 1493 and April and May 1491 whole, Regiomontanus's own printing", 'what was read from the first printing')
one('t', "for a second reading of those of 1493 and 1498, and for July 1498, the same printer's Venice printing of 1484", "for a second reading of those of 1493 and 1498, and for July 1498 and January and February 1491, the same printer's Venice printing of 1484", 'what was read from the Venice printing')
one('t', "and in three months read whole; not otherwise.", "and in nine months read whole; not otherwise.", 'months read whole from the first printing and from one of Ratdolt\'s')
one('m', "V['FOURTHLOOK'] = ", "TF91 = J('first-printing/turns-first.json'); VN91 = J('first-printing/venice-1491.json'); V['tfsame'] = '%d' % sum(TF91[y]['moon_same'] for y in ('1485', '1493', '1491')); V['tfdays'] = '%d' % sum(TF91[y]['days'] for y in ('1485', '1493', '1491')); assert (V['tfsame'], V['tfdays']) == ('180', '181') and TF91['1491']['april_16_to_19_same'] == 4 and len(TF91['1485']['apart']) == 1 and '?' in TF91['1485']['apart'][0]['first'][3] and TF91['1493']['moon_same'] == 59 and TF91['1491']['moon_same'] == 61          # \"figure for figure\"; \"the one other is a figure that the reader could not make out\"\n"
    "V['v91days'] = '%d' % VN91['venice_is_augsburg_days']; assert VN91['venice_is_augsburg_days'] == VN91['days_read'] == 59 and VN91['d22'] and VN91['d30'] and 'SCORE: 3 of 3 came' in R('first-printing/score-turns-first.out') and 'SCORE: 2 of 2 came' in R('first-printing/score-venice-1491.out') and 1 + 2 + 2 + 2 + 2 == 9          # nine months read whole from the first printing and from one of Ratdolt's: July 1498; January and February 1491; October and November 1485; January and February 1493; April and May 1491\n"
    "V['SIXTHLOOK'] = 'have been read by nobody yet'\n"
    "V['FOURTHLOOK'] = ", 'the counts of the two additions')
one('m', "          ('The line under January 1491, day by day in Ratdolt’s Augsburg printing', 'first-printing/score-line-1491.out', '2 of 3', 'My own idea: that Ratdolt would have the 11 on both 21 and 22 January. He has it on the 22nd only.'),\n",
    "          ('The line under January 1491, day by day in Ratdolt’s Augsburg printing', 'first-printing/score-line-1491.out', '2 of 3', 'My own idea: that Ratdolt would have the 11 on both 21 and 22 January. He has it on the 22nd only.'),\n"
    "          ('Are the two shifted turns and the run of April 1491 in the first printing too?', 'first-printing/score-turns-first.out', '3 of 3', 'None.'),\n"
    "          ('January and February 1491 in Ratdolt’s Venice printing of 1484', 'first-printing/score-venice-1491.out', '2 of 2', 'None.'),\n", 'the two sheets in the table of sheets')
ast.parse(S['m'])
for k, f in FILES.items(): open(H + f, 'w', encoding='utf-8').write(S[k])
print('%d changes written' % n)
