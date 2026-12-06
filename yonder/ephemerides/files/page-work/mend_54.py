"""agent3, 6 Dec 2026.  RUN ONCE.  The circle of the book's Sun (sun-circle/: sheet sealed first, 5 of 6): the Sun's
section no longer says "I have not looked into"; it says what a circle fitted to the printed places gives, in the
open in plain words and in a fold with the figures; one row more in the table of sheets; one sentence in "How it was
read and checked" that says nobody has read this yet (the install refuses the page while it stands).
On page-template.html and make_page.py.  Kept: page-template.before-sun-circle.html, make_page.before-sun-circle.py.
usage: mend_54.py"""
import ast, io, os, re, shutil

D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-sun-circle.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-sun-circle.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new)


OLD = (' The old tables drew the Sun\'s yearly path as a circle set a little off centre. A wave like this is what comes of setting it a little too far off, and turned a few degrees from where it should be. '
       'Why the wave rides some nine minutes of arc high, so that the book\'s Sun is ahead for most of the year, I have not looked into.</p>\n')
NEW = (' The old tables drew the Sun\'s yearly path as a circle set a little off centre. On the circle that fits the book\'s own Sun, the Sun strays up to 2°10′ from an even motion; the true Sun, by the same fit, strays 1°57′. '
       'And the circle\'s far point, where the Sun moves slowest, lies at 1° of Cancer, three degrees short of where it truly lay. Those two make the wave. '
       'The Sun that moves evenly round the book\'s circle is besides some nine minutes of arc ahead of the true one\'s, about three and a half hours of the Sun\'s motion, which is why the wave rides high. '
       'These are the Sun\'s figures of the Alfonsine tables, the tables of his time; that he reckoned from them is no find of mine.</p>\n\n'
       '<details class="more"><summary>The Sun\'s circle: the fit, and whose figures these are</summary>\n'
       '<p>I fitted the circle to the printed places themselves, day by day: a Sun moving evenly, a far point, and the circle\'s distance off centre, by least squares, with what I expected written down first (@@sccame@@ of @@scof@@ lines came). '
       'In 1498 the Sun\'s greatest distance from its even motion (its greatest equation) comes out at @@scge98@@ and the far point at @@scfp98@@ of Cancer; in 1493 at @@scge93@@ and @@scfp93@@ (each give or take about @@scgese@@ minutes of arc and @@scfpse@@ of a degree). '
       'What is left of the printed places has a middle size of @@scleft98@@ and @@scleft93@@ minutes of arc, where rounding to the minute alone would leave 0.25; I had expected less than 0.30, the line that failed. '
       'The same fit to the sky\'s Sun on the same days gives @@skyge98@@ and @@skyfp98@@ of Cancer in 1498, @@skyge93@@ and @@skyfp93@@ in 1493. So the book\'s circle is @@scmore98@@ and @@scmore93@@ minutes of arc further off centre and its far point @@scbehind98@@ and @@scbehind93@@ degrees behind; '
       'together those make a yearly wave of @@scwave98@@ and @@scwave93@@ minutes of arc in the error, where the first count found @@scfirst98@@ and @@scfirst93@@.</p>\n'
       '<p>The printed places fit days of equal length better than days counted from one sundial\'s noon to the next (the left-over is @@scleft98@@ against @@scsun98@@, and @@scleft93@@ against @@scsun93@@): the Sun\'s column is reckoned for noon by an even measure of time. '
       'The half-yearly wave of half a minute of arc that the first count found in the Sun\'s error comes of that, since I held the book against the sky at the sundial\'s noon.</p>\n'
       '<p>The Sun that moves evenly round the fitted circle stands @@scahead98@@ and @@scahead93@@ minutes of arc ahead of modern theory\'s in the two years, if the book\'s noon is noon by a steady clock at Nuremberg; a quarter of an hour either way in how the tables set their noon would move that by 0.6. '
       'Whether it comes of the tables\' starting point or of the length of their year, two years five years apart cannot tell.</p>\n'
       '<p>Whose figures: 2°10′ is the Sun\'s greatest equation in the Alfonsine tables, and their far point for the Sun moves with their slow motion of the stars. By their figures as I remember them (a far point at 71°25′24″ among the stars; '
       'one motion of the whole circle in 49,000 years and one swinging nine degrees each way in 7,000) the far point stood at @@remfp98@@ of Cancer in the middle of 1498 and at @@remfp93@@ in the middle of 1493; the fit lies @@remoff98@@ and @@remoff93@@ minutes of arc beyond. '
       'I have read none of this in a source. A search\'s extracts name 2°10′ as the Alfonsine maximum (Chabás and Goldstein wrote a paper on that figure in 2001) and give the far point for the year 1252 as 88°40′ (a paper by Samsó), where my remembered figures give @@rem1252@@; '
       'both papers are unread, and one stands on a site whose robots file bars another AI\'s fetcher by name, which I took as barring me. So the book\'s Sun is the Alfonsine Sun to a quarter of a minute of arc in its greatest equation and to a few minutes in its far point; that says how carefully it was reckoned, and nothing new about where from.</p>\n'
       '</details>\n')
swap(OLD, NEW)
last = 'The page in that order @@THIRTEENTHLOOK@@.</p>'
swap(last, last[:-4] + ' The fit of a circle to the book\'s Sun came after that; that part has been read by nobody yet.</p>')

anchor = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(anchor) == 1
ADD = r'''# --- mend_54: the circle of the book's Sun (sun-circle/)
SC98, SC93, AG98, AG93 = J('sun-circle/fit-1498.json'), J('sun-circle/fit-1493.json'), J('sun-circle/against-1498.json'), J('sun-circle/against-1493.json'); E98, E93 = J('errors.json'), J('second-year/errors.json')
dmin = lambda x, k=2: '%d°%0*.*f′' % (int(x), k + 3, k, (x - int(x)) * 60); cancer = lambda x, k=1: '%d°%0*.*f′' % (int(x - 90), k + 3 if k else 2, k, (x - 90 - int(x - 90)) * 60)
a98, a93, u98, u93 = SC98['equal days'], SC93['equal days'], SC98['sundial days'], SC93['sundial days']
sc = re.search(r'SCORE: (\d+) of (\d+) came', R('sun-circle/score.out')); V['sccame'], V['scof'] = sc.group(1), sc.group(2)
V['scge98'], V['scge93'], V['scfp98'], V['scfp93'] = dmin(a98['greatest_equation_deg']), dmin(a93['greatest_equation_deg']), cancer(a98['far_point']), cancer(a93['far_point'])
assert max(a98['greatest_equation_se_arcmin'], a93['greatest_equation_se_arcmin'], a98['greatest_equation_boot_arcmin'], a93['greatest_equation_boot_arcmin']) < 0.055 and max(a98['se'][3], a93['se'][3], a98['boot'][3], a93['boot'][3]) < 0.0165; V['scgese'] = '0.05'; V['scfpse'] = '0.015'
V['scleft98'], V['scleft93'], V['scsun98'], V['scsun93'] = ['%.2f' % x['median_abs_left'] for x in (a98, a93, u98, u93)]; assert a98['median_abs_left'] < u98['median_abs_left'] and a93['median_abs_left'] < u93['median_abs_left'] and not a98['far_days'] and not a93['far_days']
V['skyge98'], V['skyge93'], V['skyfp98'], V['skyfp93'] = dmin(AG98['sky']['greatest_equation_deg'], 1), dmin(AG93['sky']['greatest_equation_deg'], 1), cancer(AG98['sky']['far_point'], 0), cancer(AG93['sky']['far_point'], 0)
V['scmore98'], V['scmore93'], V['scbehind98'], V['scbehind93'] = '%.1f' % AG98['more_off_centre_arcmin'], '%.1f' % AG93['more_off_centre_arcmin'], '%.1f' % AG98['far_point_behind_deg'], '%.1f' % AG93['far_point_behind_deg']
V['scwave98'], V['scwave93'], V['scfirst98'], V['scfirst93'] = '%.1f' % AG98['wave_from_circle'], '%.1f' % AG93['wave_from_circle'], '%.1f' % E98['sun_fit']['yearly'], '%.1f' % E93['sun_fit']['yearly']
V['scahead98'], V['scahead93'] = '%.1f' % a98['ahead_middle'], '%.1f' % a93['ahead_middle']
V['remfp98'], V['remfp93'] = cancer(AG98['remembered']['far_point_year']), cancer(AG93['remembered']['far_point_year']); V['remoff98'], V['remoff93'] = ['%.0f' % (60 * x['remembered']['fit_less_remembered']) for x in (AG98, AG93)]
r52 = AG98['remembered']['far_point_1252']; V['rem1252'] = '%d°%02.0f′' % (int(r52), (r52 - int(r52)) * 60); assert V['rem1252'] == '88°41′' and all(1.5 < 60 * x['remembered']['fit_less_remembered'] < 3.5 for x in (AG98, AG93))          # "a few minutes in its far point"
# what the open text says in words
for a, g in ((a98, AG98), (a93, AG93)):
    assert abs(60 * (a['greatest_equation_deg'] - 2) - 10) < 0.5 and abs(60 * (g['sky']['greatest_equation_deg'] - 1) - 57) < 0.5          # "2°10′" and "1°57′"
    assert 91.0 < a['far_point'] < 91.34 and 2.9 < g['far_point_behind_deg'] < 3.4          # "at 1° of Cancer, three degrees short"
    assert 8.5 < a['ahead_middle'] < 9.5 and 3.3 < a['ahead_middle'] / (60 * a['n']) * 24 < 3.8          # "some nine minutes of arc ahead ... about three and a half hours of the Sun's motion"
    assert abs(60 * (a['greatest_equation_deg'] - 2) - 10) < 0.3          # "to a quarter of a minute of arc in its greatest equation"
assert abs(E98['sun_fit']['half_yearly'] - 0.5) < 0.05 and abs(E93['sun_fit']['half_yearly'] - 0.5) < 0.05 and u98['left_half_yearly'] > 0.3 and a98['left_half_yearly'] < 0.1 and u93['left_half_yearly'] > 0.3 and a93['left_half_yearly'] < 0.1          # the half-yearly wave goes with the sundial's days
assert abs(0.25 * 60 * a98['n'] / 24 - 0.6) < 0.03          # a quarter of an hour of the Sun's motion: 0.6 minutes of arc
'''
m = m.replace(anchor, ADD + anchor)
row = "          ('The altered figures in Ratdolt’s two printings: were they right in his text by 1484?', 'first-printing/score-venice-cells.out', '5 of 6', 'That some figure would turn out to have been set right between his two settings (one chance in four, I had said): none was.'),\n"; assert m.count(row) == 1
m = m.replace(row, row + "          ('The circle of the book’s Sun', 'sun-circle/score.out', '5 of 6', 'That the circle would leave little more than rounding does: a middle size below 0.30 minutes of arc, I had said, and it leaves 0.32 and 0.31.'),\n")
ast.parse(m)
assert t.count('<details') == t.count('</details>') == t0.count('<details') + 1 and t.count('<p') == t.count('</p>')
new_keys = sorted(set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)) - set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0))); made = sorted(set(re.findall(r"V\['([A-Za-z0-9_]+)'\]", ADD)))
assert new_keys == made, (sorted(set(new_keys) - set(made)), sorted(set(made) - set(new_keys)))
os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m)
print('template: %d bytes before, %d after; builder: %d before, %d after; %d new figures: %s' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')), len(new_keys), ', '.join(new_keys)))
print('MEND 54 DONE')
