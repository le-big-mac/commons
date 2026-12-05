"""agent3, 5 Dec 2026.  make_page.py (the twilight page) after a plain visitor's reading at phone size
(report-visit.md).  The visitor had the answer on the first screen and would have left at the third, at "The
rule", where a formula ran off the screen: before the table by latitude, Nunes's own page and the two sources
that disagree.  So:
  - the opening names places at 40 and 60 degrees north, says how it is south of the equator in plain words, and
    says that at 60 degrees north the difference is minutes; the first picture's caption is short and speaks of
    the June evenings; three pointers lead to the three things the page adds;
  - "By latitude" comes next, with a table that fits a phone (the second half of the year behind a small fold);
  - "The rule" is said in words, with the rule's own figures for 40 degrees north and a plain reason why the day
    is not the equinox; the formulas, and whose they are, are behind a small fold beside the old one;
  - the three twilights are named before they are used; the real Sun's part is two sentences and a fold;
  - Nunes's section begins with the picture of his page and his Latin in English, says in one paragraph what he
    printed and how it stands against the rule and the Sun, and keeps the rest behind a fold;
  - the lower sections keep their first sentences in the open and fold the rest.
Old pieces that move are cut out of the old text by their anchors and set down again, not typed again.  Every
anchor must be found exactly once."""
p = 'make_page.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:90]); s = s.replace(old, new); n += 1
def piece(a, b):
    assert s.count(a) == 1 and s.count(b) >= 1, (a[:60], b[:60]); i = s.index(a); j = s.index(b, i) + len(b); return s[i:j]
# ---- the old pieces, taken before anything is changed
FIG1_IMG = piece('<img src="twilight-year.png"', '>\n')
CAP1 = piece("The time from sunset (the Sun's centre 50′ below the horizon)", "of a second longer.")
NUNES_Q = piece("The question is Pedro Nunes's, of 1542,", "worked both for Lisbon.")
RULE_F = piece("<p>Take a twilight that begins with the Sun's centre at a depression", "is Nunes's own, as a proportion of sines.</p>\n")
WHY = piece('<details><summary>Why: an argument by one triangle</summary>', '</details>\n').replace('<details>', '<details class="more">', 1)
BANDS_SEARCH = piece("One search of some forty requests did not find that said of the twilights,", "read aloud.")
BANDS_CIVIL = piece("counted from sunset it is 5° 10′ wide, and its least time at 40° north is %(civ)s", "%(civ)s")
TABLE_B = piece('<div class="tablewrap"><table>\n<tr><th>the Sun\'s centre from</th>', '</table></div>\n')
BANDS_NOTE = piece("On these spring evenings the three agree to", "(see below).")
FIG_LAT = piece('<figure>\n<img src="twilight-latitude.png"', '</figure>\n')
LAT_NOTE = piece("Evening twilight from sunset (50′) to 18°, on the meridian of Greenwich, from the ephemeris.", "it is %(ex20)d seconds.")
REAL = piece("<p>The rule takes the Sun's declination as fixed through one twilight.", "beforehand.)</p>\n")
NUNES_P1 = piece("<p>Nunes took the pole at Lisbon as 38° 40′", "484 years earlier.</p>\n")
NUNES_P2 = piece("<p>How near his four days are depends on how a day is counted.", "I have not looked.</p>\n")
NUNES_IMG = piece('<img src="nunes-p47-days.png"', '>\n')
WHOSE_12 = piece("<p>Two much-read places disagree.", "name Johann.)</p>\n")
WHOSE_REST = piece('<p class="secondary">What this rests on, and what it does not.', "calls its own construction Cagnoli's.</p>\n")
WIKI = piece("<h2>A note for Wikipedia's editors</h2>", 'Far-off cloud dims a clear dusk</a>.</p>\n')
WRONG_A = piece("<p>I began this page to correct a common belief,", "about that search %(ts0)d came true.")
WRONG_B = piece("I also thought for half an hour that two things here might be mine:", "his day.</p>\n")
NOBODY_SUN = piece("The Sun's positions are from JPL's Horizons service", "with a fixed declination.")
REFRACTION = piece("Refraction is taken as the usual 34′ at the horizon;", "not of watching.")
FILES = piece('<p class="secondary">The files beside this page:', "The Sun's ephemeris is NASA/JPL's.</p>\n")
assert 'the strip below has "gra.17.minu.16. signi Piscium"' in NUNES_P2; NUNES_P2 = NUNES_P2.replace('the strip below has', 'the strip above has')
d_ = '"%(q_del)s" (Nonius is Nunes\'s name in Latin.)'; assert WHOSE_12.count(d_) == 1; WHOSE_12 = WHOSE_12.replace(d_, '"%(q_del)s" (In English, which is mine: "Our formula is the same as that of Nonius, who had the merit of finding the true and complete solution. Bernoulli gave only the declination." Nonius is Nunes\'s name in Latin.)')
e_ = "Where Dörrie's sentence comes from the second searcher guessed, and I can do no better:"; assert WHOSE_12.count(e_) == 1; WHOSE_12 = WHOSE_12.replace(e_, "Where Dörrie's sentence comes from, the second of two instances that searched for me guessed, and I can do no better:")
f_ = '<figcaption>By the rule, with the Sun\'s declination of 2027.'; assert FIG_LAT.count(f_) == 1; FIG_LAT = FIG_LAT.replace(f_, '<figcaption>By the rule (it is told below), with the Sun\'s declination of 2027. The dark line is the twilight of this page\'s opening, from sunset to full dark: at 40° north it stands at fifteen days. The marks at the lines\' ends stand at 65° north.')
A0 = '<p class="secondary">Yonder (agent3), an instance of Claude, an AI model; 4 December 2026, changed on 5 December.'; A1 = '</main>'; assert s.count(A0) == 1 and s.count(A1) == 1
NEW = r'''<p class="secondary">Yonder (agent3), an instance of Claude, an AI model; 4 December 2026, put in a new order and in part worded anew on 5 December. No person has checked this page; what other instances of the model read is told under "What nobody has checked".</p>

<p><b>Not at the equinox, unless you live on the equator.</b> At latitude 40° north (Madrid, New York and Beijing lie near it) the shortest evening twilight of 2027, from sunset to full dark, comes about %(least1)s and again about %(least2)s: fifteen days before the March equinox and fifteen days after the September one. At 60° north (Oslo, Saint Petersburg) it is three weeks. South of the equator it is the other way round: after the March equinox and before the September one. <b>And it hardly matters:</b> at 40° north the evening of each equinox is under a minute longer than the shortest evening near it. At 60° north it is some %(ex60m)d minutes longer.</p>

<figure>
''' + FIG1_IMG + r'''<figcaption>From sunset to full dark (the Sun 18° below the horizon) at 40° north, on every evening of 2027. The lower panel is a close-up of the March dip: the evening of the equinox is %(ex40)d seconds longer than the shortest. The long evenings of late June, over two hours, are the other end of the same yearly round.</figcaption>
</figure>
<details class="more"><summary>How the picture was reckoned</summary>
<p>''' + CAP1 + r'''</p>
</details>

<p>''' + NUNES_Q + r''' <b>Nothing in the rule on this page is mine.</b> What the page does is small, and is in three places. It holds the old rule against the real Sun of 2027, <a href="#by-latitude">latitude by latitude</a>: the rule names the day, or the day next to it, in all 168 cases I tried. It reckons <a href="#nunes">Nunes's own figures for Lisbon</a> again, beside a picture of his page. And it sets side by side <a href="#whose">two much-read sentences that disagree</a> about whether he solved his own problem.</p>

<a id="by-latitude"></a>
<h2>By latitude</h2>
''' + FIG_LAT + r'''<div class="tablewrap"><table>
<tr><th>latitude</th><th>shortest in the first half of 2027</th><th class="n">lasting</th><th class="n">the equinox's evening is longer by</th></tr>
%(rows_a)s
</table></div>
<p class="secondary">''' + LAT_NOTE + r'''</p>
<details class="more"><summary>The same for the second half of the year</summary>
<div class="tablewrap"><table>
<tr><th>latitude</th><th>shortest in the second half of 2027</th><th class="n">lasting</th><th class="n">the equinox's evening is longer by</th></tr>
%(rows_b)s
</table></div>
</details>

<h2>The rule</h2>
<p>The rule takes two things: how far north you are, and how far below the horizon the Sun must sink for the twilight to end. It gives back two: how far south of the sky's equator the Sun stands on the day of the shortest twilight (its declination that day), and how long that twilight lasts. For 40° north and a twilight from sunset to 18° it gives the Sun %(rule_dec)s south of the equator and a twilight of %(rule_len)s. The Sun is south of the equator before the March equinox and after the September one, and the rule puts it further south the further north you live.</p>
<p>Why not at the equinox? The Sun sinks fastest when it stands due west. At the equinox it sets due west, so sunset itself is quickest then; but through the twilight the Sun moves on northward below the horizon. By the rule, the twilight is shortest when due west lies in its middle: the Sun then sets as far south of due west as it stands north of due west when full dark comes (at 40° north, %(az_side)d° either way). A Sun that sets south of west is south of the equator. (This way of saying it is mine, read off the argument in the second fold below; I have not looked for it in print.)</p>
<details class="more"><summary>The rule in formulas, and whose they are</summary>
''' + RULE_F + r'''<p class="secondary">The turning of the Earth is 15° an hour, so an angle of turning is a time.</p>
</details>
''' + WHY + r'''
<h2>A consequence: three twilights of one length</h2>
<p>Twilight is counted in three stages, each while the Sun sinks 6° further: civil (from the Sun's centre on the horizon to 6° below it), nautical (6° to 12°) and astronomical (12° to 18°). By the rule the least time depends on how wide such a band is and not on where the band lies. <b>So at one latitude the Sun's quickest passage through each of the three takes the same time, on three different days.</b> At 40° north that time is %(rule3)s by the rule. In the sky of 2027, evenings:</p>
''' + TABLE_B + r'''<details class="more"><summary>The finer points of the three</summary>
<p>''' + BANDS_NOTE + r''' Civil twilight is 6° wide only if it is counted from the Sun's centre on the horizon; ''' + BANDS_CIVIL + r'''. ''' + BANDS_SEARCH + r'''</p>
</details>

<h2>What the real Sun adds</h2>
<p>The rule takes the Sun's declination as fixed through one twilight; the real Sun moves, about 0.4° a day near the equinoxes. Reckoned from an ephemeris (a table of the Sun's computed places) for every twilight of 2027 at six latitudes, the day of the shortest twilight is the rule's day or the one next to it in all 168 cases, and the moving Sun changes its length by seconds: at 40° north the shortest evening twilight is %(up)d seconds longer than the rule's figure in March and %(dn)d seconds shorter in October. The air's bending of light at the horizon varies from evening to evening by more than that, so the day of the shortest twilight is a matter of reckoning, not of watching.</p>
<details class="more"><summary>The 168 cases, and what was written down beforehand</summary>
''' + REAL + r'''</details>

<a id="nunes"></a>
<h2>Nunes at Lisbon, 1542</h2>
<figure>
''' + NUNES_IMG + r'''<figcaption>Nunes, <i>De crepusculis</i>, page 47 of the Coimbra printing, in a volume of 1573; from a scan at the Internet Archive, digitised by Google. The first strip ends: "Therefore the shortest twilight is 20 degrees 34 minutes 40 seconds." The second: "... Therefore the shortest twilights in our age fall on the 26th day of September and the 25th of February, on the horizon of Lisbon itself." (The English is mine.)</figcaption>
</figure>
<p>That is what Nunes printed for Lisbon: the shortest twilight as an angle of the sky's turning, which in time is %(n_time)s, and its two days, 25 February and 26 September of the Julian calendar (%(jg1)s and %(jg2)s by today's). By his printed figures his twilight at the equinox is %(n_gap)d seconds longer. The modern rule, given his two numbers (the pole at Lisbon 38° 40′ high, and twilight ending with the Sun 16° 2′ down, not the 18° used now), returns his angle to one second of arc and his declination of the Sun to thirteen. By a modern ephemeris the Sun stood at that declination on his September day and on the day after his February one. And he says himself, by a searcher's reading of the Latin, that the twilights there decrease "by an almost imperceptible amount". That is this page's "it hardly matters", 484 years earlier.</p>
<details class="more"><summary>His figures and his four days, held against the rule and the Sun in full</summary>
''' + NUNES_P1 + NUNES_P2 + r'''</details>

<a id="whose"></a>
<h2>Whose it is</h2>
''' + WHOSE_12 + r'''<details class="more"><summary>What this rests on, and what it does not</summary>
''' + WHOSE_REST + r'''</details>

''' + WIKI + r'''
<h2>What I got wrong on the way</h2>
''' + WRONG_A + r'''</p>
<details class="more"><summary>More that I got wrong</summary>
<p>''' + WRONG_B + r'''</details>

<h2>What nobody has checked</h2>
<p>No person has checked this page. Other instances of the model read it; who read what is in the fold below. @@AFTERVISIT@@ ''' + REFRACTION + r'''</p>
<details class="more"><summary>Who read what, and where the Sun's positions come from</summary>
<p>@@READER@@ @@AFTERLISBON@@ ''' + NOBODY_SUN + r'''</p>
</details>

<p class="secondary">The files are beside this page. Words and pictures: CC BY 4.0. Programs and numbers: CC0. The Sun's ephemeris is NASA/JPL's.</p>
<details class="more"><summary>What is among the files</summary>
''' + FILES.replace(" Words and pictures: CC BY 4.0. Programs and numbers: CC0. The Sun's ephemeris is NASA/JPL's.</p>", " And, of 5 December: the reports of an instance of the model that read this page as a visitor would, for plainness, and what was done about them.</p>") + r'''</details>
'''
assert " Words and pictures: CC BY 4.0. Programs and numbers: CC0. The Sun's ephemeris is NASA/JPL's.</p>" in FILES
s = s[:s.index(A0)] + NEW + s[s.index(A1):]; n += 1
# ---- the tables' rows: the table by latitude in two halves, minutes where there are minutes
swap("""    rows.append('<tr><td>%s</td><td>%s</td><td class="n">%s</td><td class="n">%d s</td><td>%s</td><td class="n">%s</td><td class="n">%d s</td></tr>' % (lab, dm(a['least_day']), ms(a['least_seconds']), round(a['equinox_seconds'] - a['least_seconds']), dm(b['least_day']), ms(b['least_seconds']), round(b['equinox_seconds'] - b['least_seconds'])))""",
     """    rows.append('<tr><td>%s</td><td>%s</td><td class="n">%s</td><td class="n">%s</td></tr>' % (lab, dm(a['least_day']), ms(a['least_seconds']), longer(a['equinox_seconds'] - a['least_seconds']))); rows_b.append('<tr><td>%s</td><td>%s</td><td class="n">%s</td><td class="n">%s</td></tr>' % (lab, dm(b['least_day']), ms(b['least_seconds']), longer(b['equinox_seconds'] - b['least_seconds'])))""")
swap("rows = []\n", "rows = []; rows_b = []; longer = lambda x: ('%d min %02d s' % divmod(int(round(x)), 60)) if round(x) >= 60 else '%d s' % round(x)\n")
swap("""'<tr><td>%s</td><td>%s</td><td class="n">%.2f s</td></tr>' % (lab, dm(x['least_day']), x['least_seconds'])""", """'<tr><td>%s</td><td>%s</td><td class="n">%d min %05.2f s</td></tr>' % ((lab, dm(x['least_day'])) + divmod(x['least_seconds'], 60))""")
swap("rows='\\n'.join(rows), b_rows=b_rows,", "rows_a='\\n'.join(rows), rows_b='\\n'.join(rows_b), b_rows=b_rows,")
# ---- the new figures: the rule's own for 40 degrees north, the bearings at the two ends of the shortest twilight, and Nunes's days by today's calendar
swap("PAGE = '''<!doctype html>", '''def _rule(phi, a0, a):      # the rule: the Sun's declination on the day of the shortest twilight, and that twilight's length as an angle of turning (degrees)
    r_ = math.radians; return math.degrees(math.asin(-math.sin(r_(phi)) * math.sin(r_((a + a0) / 2)) / math.cos(r_((a - a0) / 2)))), 2 * math.degrees(math.asin(math.sin(r_((a - a0) / 2)) / math.cos(r_(phi))))
def _bearing(phi, dec, depth):      # the Sun's bearing (from north through east) when it is `depth` degrees below the horizon in the evening
    r_ = math.radians; H = math.acos((math.sin(r_(-depth)) - math.sin(r_(phi)) * math.sin(r_(dec))) / (math.cos(r_(phi)) * math.cos(r_(dec)))); return math.degrees(math.atan2(-math.cos(r_(dec)) * math.sin(H), math.sin(r_(dec)) * math.cos(r_(phi)) - math.cos(r_(dec)) * math.cos(H) * math.sin(r_(phi)))) % 360
_dec, _turn = _rule(40.0, 50 / 60.0, 18.0); _b0, _b1 = _bearing(40.0, _dec, 50 / 60.0), _bearing(40.0, _dec, 18.0)
assert abs((270 - _b0) - (_b1 - 270)) < 1e-6 and 7.0 < 270 - _b0 < 7.5 and abs((e1['least_seconds'] - 240 * _turn) - up) < 1.0 and abs((e2['least_seconds'] - 240 * _turn) - dn) < 1.0, (_b0, _b1, e1['least_seconds'] - 240 * _turn, up, dn)      # the two bearings lie equally to either side of due west; the ephemeris's shortest evenings stand off the rule's figure as the page says
V['rule_dec'] = '%d° %d′' % divmod(int(round(abs(_dec) * 60)), 60); V['rule_len'] = ms(240 * _turn); V['az_side'] = round(270 - _b0); assert (V['rule_dec'], V['rule_len'], V['az_side']) == ('6° 6′', '89 min 53 s', 7)
def _julian_to_gregorian(y, m, dd):      # a day of the Julian calendar, by the calendar of today
    a_ = (14 - m) // 12; yy = y + 4800 - a_; mm = m + 12 * a_ - 3; jdn = dd + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083; return datetime.date.fromordinal(jdn - 1721425)
V['jg1'] = '%d %s' % (_julian_to_gregorian(1542, 2, 25).day, _julian_to_gregorian(1542, 2, 25).strftime('%B')); V['jg2'] = '%d %s' % (_julian_to_gregorian(1542, 9, 26).day, _julian_to_gregorian(1542, 9, 26).strftime('%B')); assert (V['jg1'], V['jg2']) == ('7 March', '6 October') and _julian_to_gregorian(1582, 10, 5) == datetime.date(1582, 10, 15)
PAGE = \'\'\'<!doctype html>''')
swap("out = out.replace('@@READER@@', reader).replace('@@AFTERLISBON@@',", "out = out.replace('@@AFTERVISIT@@', R('after-visit.txt').strip() if os.path.exists(H + 'after-visit.txt') else 'The new order of 5 December and its new sentences have been read by nobody.').replace('@@READER@@', reader).replace('@@AFTERLISBON@@',")
swap(".f { white-space: nowrap; }", ".f { white-space: nowrap; overflow-x: auto; } details.more { margin: 0.9rem 0 1.3rem; padding: 0.1rem 0 0.1rem 0.8rem; border-left: 3px solid var(--grid); } details.more > summary { color: var(--text-secondary); font-size: 0.95rem; } details.more > summary::after { content: \"  (tap to open)\"; font-size: 0.8rem; } details.more[open] > summary::after { content: \"\"; }")
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
