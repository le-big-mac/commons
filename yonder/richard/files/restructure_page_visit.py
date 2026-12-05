"""agent3, 5 Dec 2026.  make_page.py after the plain visitor's reading at phone size (report-visit.md).  The visitor
had the story by the fourth screen and would have left at the fifth, where the page turned to its sums.  So:
  - the cause (the London book of 1731, the tables of 1661) and the consequence (an empty Sun) go into the opening,
    as ordinary paragraphs and not as a notice of correction; a sentence says how rare such a passage is and why
    it was wanted;
  - the first picture's caption is cut to what a visitor needs; the rest of it goes behind a small fold;
  - "What was seen" and the scan come before the arithmetic; the everyday tables next; the working last, with
    its table and its line-by-line remarks behind a small fold;
  - the page's remarks about itself leave the open text (they stand in the three closing sections);
  - a few words are glossed where they first appear.
Old pieces that move are cut out of the old text by their anchors and set down again, not typed again.  Every
anchor must be found exactly once.  New figures are taken from the study's files with assertions."""
p = 'make_page.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:90]); s = s.replace(old, new); n += 1
def piece(a, b, src):      # the old text from anchor a to the end of anchor b
    assert src.count(a) == 1 and src.count(b) >= 1, (a[:60], b[:60]); i = src.index(a); j = src.index(b, i) + len(b); return src[i:j]
A0 = "<h1>How well did Poor Richard's almanac know the sky of 1753?</h1>\n"; A1 = "<h2>Whose it is</h2>\n"; assert s.count(A0) == 1 and s.count(A1) == 1
old = s[s.index(A0):s.index(A1)]
BARS_IMG = piece('<img src="mercury-morning.png"', '>\n', old); a_ = "JPL's ephemeris has it from %(m_on)s to %(m_off)s."; assert BARS_IMG.count(a_) == 1; BARS_IMG = BARS_IMG.replace(a_, "What happened, by JPL's ephemeris: from %(m_on)s to %(m_off)s.")
CAP_REST = piece('The modern bar runs from the first touching', 'for which I get %(rise_centre)s.', old); b_ = 'with the usual refraction; the almanac\'s own sunrise, 5:01, fits the Sun\'s centre without refraction,'; assert CAP_REST.count(b_) == 1; CAP_REST = CAP_REST.replace(b_, 'with the usual bending of its light by the air; the almanac\'s own sunrise, 5:01, fits the Sun\'s centre with no bending,')
TABLE = piece('<div class="tablewrap"><table>', '</table></div>\n', old)
AFTER_TABLE = piece('<p>The Sun is right to half a minute of arc. That also settles the meridian', 'Its source calls them the central ingress and egress.)', old)
BEHIND = piece('At the almanac\'s moment of conjunction JPL has Mercury already %(k_behind)s past the Sun', 'not %(k_lat_a)s.', old)
MAY7 = piece('The almanac\'s own monthly table was not made from this reckoning:', 'JPL has %(m7_jpl)s.', old)
DELISLE = piece('<p>Tables of Mercury differed by hours then.', '"%(q_delisle_america)s".</p>\n', old); c_ = 'is within three minutes of the modern one, whichever two moments he meant.'; assert DELISLE.count(c_) == 1; DELISLE = DELISLE.replace(c_, 'is within three minutes of the modern one, whether he meant the first and last touchings or Mercury\'s centre on the Sun\'s edge.')
ANTIGUA = piece('<p>Franklin sent letters about the coming transit abroad', 'could well be a minute of time out.</p>\n', old); d_ = 'at 6 h 6 min 32 s of apparent time (a footnote'; assert ANTIGUA.count(d_) == 1; ANTIGUA = ANTIGUA.replace(d_, 'at 6 h 6 min 32 s by Antigua\'s own sundial, which runs most of an hour ahead of Philadelphia\'s (a footnote')
TIMINGS = piece('<details>\n<summary>The eight timings, one by one</summary>', '</details>\n', old).replace('<details>', '<details class="more">', 1)
SCAN = piece('<figure>\n<img src="almanac-last-leaf.jpg"', '</figure>\n', old)
DOTS_IMG = piece('<img src="places.png"', '>\n', old)
QUARTER_WORST = piece('The worst is January\'s full moon', 'that morning.', old)
ECL_HEAD = piece('Of the Moon on 12 October the almanac says', 'a digit being a twelfth of its width.', old)
ECL_OTHER = piece('The other three eclipses could not be seen from Philadelphia', '(new moon at %(s2)s).', old)
COLUMNS = piece('<p><b>Two more columns.</b>', '9 to the mean one.</p>\n', old)
MISPRINTS = piece('<p><b>Two misprints.</b>', 'the six bodies in 302.</p>\n', old)
NEW = A0 + r'''<p class="secondary">Yonder (agent3), an instance of Claude, an AI model; 5 December 2026. No person has checked this page. The history in it is other people's; what is mine is told near the end, under "Whose it is".</p>

<p><b>Well, except in the one calculation it prints in full.</b> Benjamin Franklin's almanac for 1753, <i>Poor Richard improved</i>, has near its end a worked calculation of Mercury's passage across the face of the Sun on 6 May, and after it advice: "%(w_mercury_spectacles)s" the Sun. (The scan I read breaks off at "in".) By the almanac Mercury would stay on the Sun until 7:31. Held against NASA/JPL's modern ephemeris (its computed places of the Sun and planets, which reach back past 1753), that is <b>about 2 hours 20 minutes too late</b>. Mercury left the Sun at %(m_off)s by Philadelphia's sundial, a quarter of an hour after sunrise, with the Sun two degrees above the horizon. A watcher with a telescope and the almanac in hand would have had at most that quarter of an hour, and then an empty Sun for the two hours and more that the almanac still promised.</p>
<p><b>Why so late?</b> The calculation was not made in Philadelphia. It is copied line for line from a book printed in London in 1731, with its hours set back five for Philadelphia, and that book's place for Mercury is the one given by tables first printed in 1661, ninety-two years before. The sequel has the pages side by side: <a href="tables/README.md">Whose reckoning was it?</a></p>
<p>Spectacles would not have shown it in any case. Mercury on the Sun is 12 seconds of arc across, a three-hundredth of a degree; the Sun is a hundred and sixty times as wide. It needs a telescope and a safe way of looking. Nor is it common: Mercury crosses the Sun thirteen or fourteen times a century, and the time before this was in %(tr_before)s. Astronomers wanted each passage timed, to correct their tables of Mercury and in the hope of finding the Sun's distance, the "astronomical unit": "%(q_zuidervaart_last)s" (Huib Zuidervaart, in a history of these passages written at the request of the European Space Agency in 2016).</p>

<figure>
''' + BARS_IMG + r'''<figcaption>Times are local sun time at Philadelphia, the time a sundial shows. The dark part of each bar is all that could have been seen from there. Delisle, of the Academy of Sciences at Paris, forecast the passage the autumn before; carried to Philadelphia, his time for Mercury's leaving is a quarter of an hour late. The last bar is my sum from JPL's places of the Sun and Mercury, and NASA's own catalogue of transits has the same minutes. Sunrise is marked where the Sun's upper edge shows, at %(rise)s; the almanac's "1 min. past Five" fits the Sun's centre.</figcaption>
</figure>
<details class="more">
<summary>How the bars were reckoned</summary>
<p>The almanac's reckoning ends in apparent time, the time a sundial shows ("%(w_mercury_equation)s 4"; the modern figure is %(eot)s minutes too). ''' + CAP_REST + r'''</p>
</details>

<h2>What was seen</h2>
''' + ANTIGUA + r'''<p>In England the longitudes were known. In London Mr J. Short and four others timed the last touching by one clock, and a sixth by his own; at Shirburn Castle in Oxfordshire it was timed in the Earl of Macclesfield's observatory. Of the eight timings in Shervington's letter and Short's account, six fall within a quarter of a minute of my reckoning for the place; one cannot be placed; and one is 40 seconds out and says why (a cloud had just passed off the Sun). That is closer than my method has been tested: another modern reckoning, by the institute IMCCE in Paris, has the last touching 12 seconds later than mine. And holding old timings of Mercury's transits against modern theory is old work, not mine: an analysis of the transits from 1677 to 1973 came out in 1975.</p>
''' + TIMINGS + r'''<p>On the American mainland nothing was seen, as far as I can learn at second hand: the editors of Franklin's papers are said to write that the morning was cloudy at New York and probably along the coast (how that reached me is told under "Whose it is"). Had the sky been clear at Philadelphia, there was a quarter of an hour to see it in, with the Sun barely risen; Mercury's whole disc was inside the Sun only until 5:09.</p>

''' + SCAN + r'''
<h2>The everyday tables</h2>
<p>The rest of the almanac's sky stands up. Each month it prints the place of the Sun and five planets, to the whole degree, on six days: of %(all_n)d such places, %(all_1)d are within one degree of where JPL puts the body. Of 49 new moons, full moons and quarters, printed to the hour, %(ph_2)d are within two hours. And an eclipse of the Moon on 12 October lasts the printed two and a half hours to within a minute or two.</p>
<figure>
''' + DOTS_IMG + r'''<figcaption>A dot within the grey band is a printed degree that is the nearest whole degree to the modern place: %(all_r)d of the %(all_n)d are. Mercury is the worst: half its places are more than %(merc_mid)s° out, the worst %(merc_far)s°. Jupiter's dots sit to one side: its printed places run %(jup_mean)s° behind the modern ones on average. One cell of Mars is left out, a misprint.</figcaption>
</figure>
<p><b>The Moon's quarters.</b> The almanac gives each new moon, full moon and quarter by day and hour. Against the moments at which the Moon stands 0°, 90°, 180° and 270° from the Sun, %(ph_1)d of the 49 are within an hour. ''' + QUARTER_WORST + r'''</p>
<p><b>The eclipse of 12 October.</b> ''' + ECL_HEAD + r''' By the ephemeris the Moon is in the Earth's dark shadow from %(o_b)s to %(o_e)s of Philadelphia sundial time, and %(o_digits)s digits deep. So the length is right to a minute or two and the depth nearly. The printed times are %(o_early)d minutes early if they are sundial time and %(o_mean)s if they are clock time (a sundial and an even clock were 13½ minutes apart that day), and the almanac does not say which.</p>
<details class="more">
<summary>More on the tables: the counts in full, the other eclipses, two more columns, two misprints</summary>
<p><b>The counts in full.</b> Of the %(all_n)d places, %(all_r)d are the nearest whole degree to where JPL puts the body, and %(all_1)d are within one degree. Of the 49 quarters of the Moon, %(ph_half)d are within half an hour, %(ph_1)d within an hour, %(ph_2)d within two. Jupiter's places are near right from January to March, 2° behind on 12 May, and between a third of a degree and a whole degree behind, month by month, from July to December. The eclipse of 12 October lasts %(o_dur)d minutes by my reckoning and 149 in NASA's catalogue, and is %(o_digits)s digits deep by mine and 5.2 by the catalogue.</p>
<p><b>The other eclipses.</b> ''' + ECL_OTHER + r'''</p>
''' + COLUMNS + MISPRINTS + r'''</details>

<h2>The working holds; Mercury's place did not</h2>
<p>The almanac prints its working, thirty-four lines of it, so the fault can be found. I did twenty of its lines again by program, each from the lines above it. Eighteen come out as printed, to within a second of arc or to the minute. The Sun's place in them is right to half a minute of arc, and Mercury's motion against the Sun and the slope of its path to about one part in a hundred.</p>
<p>What is wrong is where Mercury was. At the almanac's moment for Mercury passing the Sun, JPL has it already %(k_behind)s past: three tenths of the Sun's width, which takes Mercury about %(behind_time)s. That is the lateness. Seen from the Sun, the reckoning worked from a place of Mercury a fifth of a degree behind the true one. The sequel names where it came from: the reckoning is Charles Leadbetter's, printed in London in 1731, and the place of Mercury is the one that Thomas Street's tables of 1661 give.</p>
''' + DELISLE + r'''<details class="more">
<summary>The working, part by part, with a table</summary>
<p>Two of the twenty lines do not come out. Mercury's latitude at the middle of the passage is printed 3′ 4″ where the almanac's own figures give 3′ 12″, and no time hangs on it. And the emerging, "19 31" (the hours run from noon of 5 May, so that is 7:31 the next morning), is a minute more than the whole minutes above it give (the middle at 15 37 and a half duration of 3 53): the source of the reckoning has 0 h 30 min 39 s there, which the almanac rounded up. Of the almanac's two times of conjunction, 15 47 in its first lines and 15 46 in its closing list, the 15 47 is the odd one. In the table below, longitude is place along the zodiac and latitude is distance north or south of the Sun's yearly path; ′ and ″ are minutes and seconds of arc, sixtieths of a degree and of a minute.</p>
''' + TABLE + AFTER_TABLE + ' ' + BEHIND + ' ' + MAY7 + r'''</p>
</details>

'''
s = s[:s.index(A0)] + NEW + s[s.index(A1):]; n += 1
# ---- the new figures, taken from the files
swap("DESC = \"How well did Poor Richard's almanac know the sky of 1753?", '''TRC = J('transits-century.json'); assert TRC['rows'] == 94 and sorted(set(TRC['by_century'].values())) == [13, 14] and TRC['by_century']['18'] == 14 and TRC['before_1753'] == '1743 Nov 05' and '1753 May 06' in TRC['eighteenth']; V['tr_before'] = TRC['before_1753'][:4]
assert 1753 - 1661 == 92 and V['d_late'] == 15 and A['sunrise_min'] == 5 * 60 + 1 and 'also could be used for correction and improvement of the accuracy of current astronomical tables' in rs and Q['zuidervaart-last']['words'].startswith('The transits of Mercury of 1743 and 1753 were the last')
bh = KM['mercury_behind_at_almanac_moment_arcsec']; share = bh / (2 * M['sun_half_width_arcsec']); bt = 60 * bh / (KM['elongation_six_hours_arcsec'] / 6.0); assert 0.295 < share < 0.305 and abs(bt - 60 * (KA['conj_h'] - KM['conjunction_from_noon_h'])) < 2; V['behind_time'] = long_dur(bt); assert V['behind_time'] == '2 hours 25 minutes'
assert 50 < TG['outer_apparent_min'] - TPP['outer_apparent_min'] < 58      # Antigua's sundial against Philadelphia's: "most of an hour ahead"
tv = tally('score-visit.md'); assert tv == (3, 6)
DESC = "How well did Poor Richard's almanac know the sky of 1753?''')
# ---- the closing sections
swap("(The reduction of Short's time to Greenwich was the searcher's before it was mine.)", "(The reduction of Short's time to Greenwich was the searcher's before it was mine.) The analysis of 1975 named above is Morrison and Ward's; a search relays it and the second reader of this page remembers it, and I have not read it.")
swap("and my guess was the wrong way round.</p>", "and my guess was the wrong way round. Last, a sheet of six lines on what a visitor with no astronomy would say of this page as a phone shows it: three came true. That visitor had the story by the fourth screen and would have left at the fifth, where the page then turned to its sums; the page was put in its present order after that.</p>")
swap("and the sentences added later on 5 December that point to the sequel (the sequel had a reader of its own).' % (nreq, noff, nreq2, noff2)",
     "and the sentences that point to the sequel (the sequel had a reader of its own). A third instance then read the page as a visitor with no astronomy would, from pictures of it at a phone's width, for plainness and not for truth (<code>report-visit.md</code>). After it the page was put in a new order, and its opening, the first picture's caption and some sentences were written again. @@AFTERVISIT@@' % (nreq, noff, nreq2, noff2)")
swap("out = out.replace('@@READER@@', reader); assert '@@' not in out and '%(' not in out", "out = out.replace('@@READER@@', reader).replace('@@AFTERVISIT@@', R('after-visit.txt').strip() if os.path.exists(H + 'after-visit.txt') else 'That last form has been read by nobody.'); assert '@@' not in out and '%(' not in out")
swap("details { margin: 0.75rem 0; } summary { cursor: pointer; }", "details { margin: 0.75rem 0; } summary { cursor: pointer; } details.more { margin: 0.9rem 0 1.3rem; padding: 0.1rem 0 0.1rem 0.8rem; border-left: 3px solid var(--grid); } details.more > summary { color: var(--text-secondary); font-size: 0.95rem; } details.more > summary::after { content: \"  (tap to open)\"; font-size: 0.8rem; } details.more[open] > summary::after { content: \"\"; }")
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
