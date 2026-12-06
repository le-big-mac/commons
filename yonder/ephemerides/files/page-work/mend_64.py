"""agent3, 6 Dec 2026.  RUN ONCE.  After the referee's nineteenth look (five changes required, seven points offered),
which read van der Werf's paper through.  Each count of the report is made again by calendar-sun/after19.py.
On page-template.html, in the referee's words where it gave them:
  1 (required)  the neighbouring years: van der Werf found that make in Zacut's tables (his words);
  2 (required)  the fold on the Sun's circle: what his paper gives of the tables' figures, and that he held this
                book's Sun of 1475 against them; the open paragraph's "I have read no source for them" likewise;
  3 (required)  the top: his contrary sentence;
  4 (required)  the Calendar passage: "not their stock" is his from 1475; the 0.04 is the column's level, not a
                day's distance; the count is a check of his finding;
  5 (required)  the Calendar's rule: the page goes by the rows and says that the Calendar's words differ;
  6, 7, 8, 9, 11 (offered)  "illustrates"; his mark for a shifted copy and the referee's rough trial; the tables'
                starting point and their meridian; yardsticks for the Calendar passage; small wordings;
  12            the marker sentence, from the report's two lists.
Not taken: 10 (his printed times of equinox and far point as anchors: it needs a reckoning of my own).
On make_page.py: the new figures from calendar-sun/after19.json, the sentences' claims asserted.
Kept: page-template.before-nineteenth.html, make_page.before-nineteenth.py.        usage: mend_64.py [write]"""
import ast, io, os, re, shutil

D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-nineteenth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-nineteenth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new)


# 3: the top
swap("I did not find this in print; a chapter that may hold it I could not read (the part <a href=\"#sun\">The Sun: one smooth wave</a>).",
     "I did not find this in print. The one paper I have read that speaks of how this book's Sun was made (van der Werf, 2017) says, from the year 1475, that each year was reckoned by itself; a chapter that may hold more I could not read (the part <a href=\"#sun\">The Sun: one smooth wave</a>).")
# 2: the open paragraph and the fold on the Sun's circle
swap("The greatest equation and the far point are the Sun's figures in the Alfonsine tables, the tables of his time, as I remember them and as a search's extracts bear out; I have read no source for them.",
     "The greatest equation and the far point are the Sun's figures in the Alfonsine tables, the tables of his time: I had them from memory and from a search's extracts, and a paper that I read later (van der Werf, 2017) gives the first and bears the second out (the fold has the figures).")
swap("I have read none of this in a source. A search's extracts na",
     "I have read little of this in a source. Van der Werf (2017) gives the tables' eccentricity as 0.03780, which makes a greatest equation of @@vwge@@; the two periods, 7,000 and 49,000 years; and the far point as “about 91º.6” in the middle of the sixteenth century, where my remembered figures give @@vwfar@@°. The far point's place among the stars and the nine degrees I have from memory alone. A search's extracts na")
swap("A search of mine found that Kremer (1980) held these Ephemerides against places ",
     "Van der Werf (2017) held this book's Sun of 1475 against the tables (his Figure 2c; my copy is text and I have not seen the figure). He also fits equinox, eccentricity and far point by least squares to a year of a printed table (Harriot's, 1593), and finds the far point of Imsser's almanacs, which follow this book's form, 10 to 12 minutes short of the tables'. A search of mine found that Kremer (1980) held these Ephemerides against places ")
# 8: the meridian, and the tables' starting point
swap("a quarter of an hour either way in how the tables set their noon would move that by 0.6.",
     "a quarter of an hour either way in how the tables set their noon would move that by 0.6. Van der Werf writes that the tables put Nuremberg 84 minutes of time east of Toledo, where it lies 67; if the book was reckoned so, its noon comes 17 minutes early and the tables' own Sun leads by @@vwlead@@ more.")
swap("They are also every tenth day counted from 1 January of the year 1; whether that is meant I do not know.",
     "They are also every tenth day counted from 1 January of the year 1; whether that is meant I do not know. (Van der Werf gives the tables' starting point as “usually taken as January 1, following the birth of Christ and at mid-day in the time of Toledo”; the referee remembers the count as running from the noon before, which would spoil the round tens, and neither of us has read a source for that.)")
# 11: a small wording
swap("such as later almanac makers used", "such as almanac makers of his own time and after used")
# 6: "illustrates"; the last sentence of the credit
swap("beside a reckoning from the Alfonsine tables and concludes that the book was made “by proper calculations for each year separately” (his words are in the next fold);",
     "beside a reckoning from the Alfonsine tables and writes that this “illustrates” that the book was made “by proper calculations for each year separately” (his words are in the next fold);")
swap("That four of this book's years are four others carried on, which his sentence does not allow for, I did not find in print.",
     "That four of this book's years are four others carried on I did not find in print; his sentence, drawn from the one year 1475, does not allow for it. Of 1475 itself my counts say what he says: it is no copy of another year of the book.")
# 7: his mark for a shifted copy
swap("Which of two such years is the model the counts cannot tell; I write as if the earlier were.",
     "Which of two such years is the model the counts cannot tell; I write as if the earlier were. Van der Werf names the mark that such a copy leaves, a far point that stays on its day of the calendar; the referee tried it roughly on these years and it did not decide.")
# 1: the neighbouring years
swap("is what the Sun moves in the quarter of a day by which the year is longer than 365 days.",
     "is what the Sun moves in the quarter of a day by which the year is longer than 365 days. Van der Werf found that make in Zacut's tables: his 1474 and the first half of his 1475 are, in his words, “not independent calculations, but just shifted versions of 1473, subtracting 14′ 21′′ for 1474 and 28′ 41′′ for the first half of 1475”. Of this book's years he says nothing of the kind.")
# 4, 5, 9: the Calendar passage
swap("The Calendar is not their stock. I had its column of the Sun read, each month's page by two fresh readers (alike in all @@cscells@@ places), and set it beside every year of this book, with what I expected written down first (@@cs1came@@ of @@cs1of@@ lines came: my idea had been that it would be one of the early years to the minute). It is laid for a leap year, with a row for 29 February. Against this book's own circle reckoned back to 1472 it stands @@cs72@@ of a minute of arc off on a middling day (@@cs2came@@ of @@cs2of@@ lines came), which is van der Werf's root year found again from another side; his run of days in March that stand a minute low is there too. And against every one of the thirty-two years its difference from this book changes value @@cschlo@@ to @@cschhi@@ times through the year, as two reckonings made apart do. The Calendar's own rule (the column, a number from its table of years, and from March on in a common year a degree less) gives this book's place to the minute on @@csrule0@@ dates in 100 and within a minute on @@csrule1@@.",
     "The Calendar is not their stock, as van der Werf wrote from the year 1475; the count says it of every year. I had its column of the Sun read, each month's page by two fresh readers (alike in all @@cscells@@ numbered places, and in the one row without a number under 28 February), and set it beside every year of this book, with what I expected written down first (@@cs1came@@ of @@cs1of@@ lines came: my idea had been that it would be one of the early years to the minute). It is laid for a leap year: the row without a number is that of 29 February. Set against this book's own circle reckoned back to 1472, its level is the circle's: the middle value of the days' differences is @@cs72@@ of a minute of arc, where the circle reckoned for 1468 or 1476 lies @@cs68@@ off (@@cs2came@@ of @@cs2of@@ lines came; a single day stands a quarter of a minute off, as rounding makes it). That is the root year van der Werf gives; my count was made before I had read him and is a check of his finding, not a find. His run of days in March that stand a minute low is there too (@@csmarlow@@ of the @@csmardays@@ days from the 9th to the 31st). And against every one of the thirty-two years the column's difference from this book changes value @@cschlo@@ to @@cschhi@@ times through the year, as two reckonings made apart do (two rounded circles of one Sun, reckoned for 1472 and for each of those years, change @@cscclo@@ to @@cscchi@@ times). The Calendar's rule (the column, a number from its table of years, and in a common year a degree less from March on; its words, which I alone read, say after St Matthias's day, but its column puts the added row after the 28th, and van der Werf too reads it from March; by the letter the figures are @@csletter0@@ and @@csletter1@@) gives this book's place to the minute on @@csrule0@@ dates in 100 and within a minute on @@csrule1@@, where this book's own circle rounded to the minute gives @@cscirc0@@ and @@cscirc1@@; by the year's place in the cycle of four the rule gives @@csph0@@, @@csph1@@, @@csph2@@ and @@csph3@@ in 100, worst in the third year after a leap year. Gislén (2024), a paper on the Calendar itself, I still know only by its abstract.")
# 11: the last part
swap("What the Calendar's column showed, and the credit to van der Werf's paper, came the same evening;",
     "What the Calendar's column showed, and the correction of what the page had said of van der Werf's paper, came the same evening;")

ADD = r'''# --- mend_64: after the referee's nineteenth look (calendar-sun/after19.json)
A19 = J('calendar-sun/after19.json'); ac_ = CC['against_almanac_circle']
V['cs68'] = '%.1f' % abs(ac_['1468']['median']); assert '%.1f' % abs(ac_['1476']['median']) == V['cs68'] == '1.8' and abs(A19['level'] - ac_['1472']['median']) < 1e-9 and 0.2 < A19['single_day'] < 0.3          # "lies 1.8 off"; "a single day stands a quarter of a minute off"
V['csmarlow'], V['csmardays'] = str(A19['march']['low']), str(A19['march']['days']); assert A19['march']['days'] == 23 and A19['march']['low'] >= 20 and len(A19['march']['other_low_days']) <= 2 and A19['march']['mean'] < -1.0
V['cscclo'], V['cscchi'] = str(A19['circle_changes']['fewest']), str(A19['circle_changes']['most']); assert A19['circle_changes']['fewest'] <= int(V['cschlo']) and int(V['cschhi']) <= A19['circle_changes']['most']          # the Calendar's changes lie inside what two rounded circles of one Sun make
V['csletter0'], V['csletter1'] = pc60(A19['rule_by_letter']['nought'], A19['rule_by_letter']['dates']), pc60(A19['rule_by_letter']['within_one'], A19['rule_by_letter']['dates']); assert (V['csletter0'], V['csletter1']) == ('32', '75') and (V['csrule0'], V['csrule1']) == ('33', '76')
V['cscirc0'], V['cscirc1'] = pc60(A19['circle_against_almanac']['nought'], A19['circle_against_almanac']['dates']), pc60(A19['circle_against_almanac']['within_one'], A19['circle_against_almanac']['dates']); assert int(V['cscirc0']) > int(V['csrule0']) + 20 and int(V['cscirc1']) >= 98
ph_ = [A19['rule_by_place'][k_] for k_ in ('leap years', 'first years after a leap year', 'second years after', 'third years after')]; V['csph0'], V['csph1'], V['csph2'], V['csph3'] = [pc60(x_, 1) for x_ in ph_]; assert ph_[0] > ph_[1] > ph_[2] > ph_[3]          # "worst in the third year after a leap year"
V['vwge'] = '2°%.1f′' % A19['greatest_equation_of_0.03780_arcmin_over_2deg']; V['vwfar'] = '%.1f' % A19['far_point_remembered']['1550']; assert V['vwge'] == '2°10.0′' and V['vwfar'] == '91.6'
V['vwlead'] = '%.1f' % ((84 - 67) / 1440.0 * 59.14); assert V['vwlead'] == '0.7'          # seventeen minutes of time at the Sun's middling motion of 59.14 minutes of arc a day
assert min(CYA['1475-%d' % y_]['changes'] for y_ in range(1476, 1485)) > 80          # "Of 1475 itself ...: it is no copy of another year of the book" (the least is 88, where two rounded circles have 92)
V['CALLOOK'] = 'were read once by the page\'s referee, which read the text of van der Werf\'s paper through, counted the Calendar\'s figures again from the two readers\' reports and asked for five changes; these are made, in its words where it gave them, and have not been read again. The referee saw neither the Calendar\'s pages nor its Latin rule; nobody here saw the paper\'s figures; Gislén\'s paper is unread; and the credit may not be complete beyond this one paper'
'''
anchor = "V['CALLOOK'] = 'have been read by nobody yet'\n"; assert m.count(anchor) == 1; m = m.replace(anchor, ADD)
ast.parse(m); compile(m, MP, 'exec')
assert t.count('<details') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p')
keys_t = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)); keys_t0 = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0)); made = set(re.findall(r"(?<![A-Za-z0-9_])V\['([A-Za-z0-9_]+)'\] *[,=]", ADD)) - {'CALLOOK', 'csrule0', 'csrule1', 'cschlo', 'cschhi'}
assert keys_t - keys_t0 == made, (sorted((keys_t - keys_t0) ^ made)); assert keys_t0 - keys_t == set()
io.open(D + 'mend_64.draft-template.html', 'w', encoding='utf-8').write(t); io.open(D + 'mend_64.draft-make_page.py', 'w', encoding='utf-8').write(m)
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m); os.remove(D + 'mend_64.draft-template.html'); os.remove(D + 'mend_64.draft-make_page.py')
    print('template: %d bytes before, %d after; builder: %d before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')))); print('MEND 64 DONE')
else: print('DRAFTS written (mend_64.draft-template.html, mend_64.draft-make_page.py); nothing changed.  Run with the word "write" to apply.')
