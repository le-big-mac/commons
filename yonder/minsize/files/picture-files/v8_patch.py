# The picture page, eighth version (30 November 2026, later still): twenty marks have their exact value (section 36 of the
# working note), so their dot lies on the line, and the gap between the ceiling and the worst marking found begins at
# twenty-one marks; the markings for twenty-two and twenty-four marks are those of my search of 30 November (section 36).
# Run once in the eighth version's folder (a copy of the seventh's programs), then ceilings.py, data.py, make_page.py.
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
d = io.open('data.py', encoding='utf-8').read()
d = rep(d, "19 from section 34, 18 from section 35", "19 from section 34, 18 from section 35, 20 from section 36")
d = rep(d, "18: F(14401, 65536), 19: F(32763, 262144)}", "18: F(14401, 65536), 19: F(32763, 262144), 20: F(109595, 524288)}")
d = rep(d, "2228 and 2371 (found in the same way as the marking for eighteen marks; a count told in section 33 of the working note, not a theorem)",
        "2228 and 2371 (found in the same way as the marking for eighteen marks; a count told in section 33 of the working note; by the proofs told in section 36 no marking of twenty marks on a clock with an odd number of hours has more failing ways)")
a = "and four at the hour 2436 (found in the same way as the marking for eighteen marks; a count told in section 33 of the working note, not a theorem)\"),\n"
new22 = ' (22, [104, 104, 752, 752, 827, 827, 1201, 1201, 1223, 1223, 1757, 1757, 2000, 2000, 2249, 2249, 2706, 2706, 2708, 2708, 2780, 2780], 2835, "twenty-two marks on a clock of 2,835 hours: two marks at each of the hours 104, 752, 827, 1201, 1223, 1757, 2000, 2249, 2706, 2708 and 2780 (found on 30 November by a search of mine among markings of pairs of marks on that clock; a count told in section 36 of the working note, not a theorem)"),\n'
new24 = ' (24, [479, 479, 617, 617, 625, 625, 625, 625, 881, 881, 1232, 1232, 1395, 1395, 1395, 1395, 1826, 1826, 2063, 2063, 2243, 2243, 2804, 2804], 2835, "twenty-four marks on a clock of 2,835 hours: two marks at each of the hours 479, 617, 881, 1232, 1826, 2063, 2243 and 2804 and four at each of the hours 625 and 1395 (found on 30 November by a search of mine among markings of pairs of marks on that clock; a count told in section 36 of the working note, not a theorem)"),\n'
d = rep(d, a, a + new22 + new24)
io.open('data.py', 'w', encoding='utf-8').write(d)
c = io.open('ceilings.py', encoding='utf-8').read()
c = rep(c, "m = 19: section 34; m = 18: section 35);", "m = 19: section 34; m = 18: section 35; m = 20: section 36);")
c = rep(c, "exact values, m = 2..19 (", "exact values, m = 2..20 (")
io.open('ceilings.py', 'w', encoding='utf-8').write(c)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "else 'section 35' if r['m'] == 18 else 'section 17')", "else 'section 35' if r['m'] == 18 else 'section 36' if r['m'] == 20 else 'section 17')")
p = rep(p, "so that the worst case is known up to nineteen marks.</li>",
        "so that the worst case is known up to nineteen marks. <em>Added still later on 30 November:</em> for twenty marks it is known exactly too (section 36 of the working note), so that the worst case is known up to twenty marks.</li>")
p = rep(p, "<em>later on 30 November</em> it closed at eighteen marks too, so that it now begins at twenty).",
        "<em>later on 30 November</em> it closed at eighteen marks too, so that it now begins at twenty; <em>and still later that day</em> at twenty marks as well, so that it now begins at twenty-one).")
p = rep(p, "section 34 for nineteen and section 35 for eighteen;", "section 34 for nineteen, section 35 for eighteen and section 36 for twenty;")
p = rep(p, "the four texts hold given the third text of section 17 and texts of sections 30 to 33; and the authors' last replacements have not been read by the referees as made.</p>",
        "the four texts hold given the third text of section 17 and texts of sections 30 to 33; and the authors' last replacements have not been read by the referees as made. And for twenty marks (section 36, added still later on 30 November): seven texts, written and refereed in the morning of 30 November; the first settles 40 of the 44 ways in which twenty marks can first part when the clock face is cut into thirds again and again (one of the 40 by an argument that one of its referees drew); four others settle one of the four other ways each, taking a lemma of the first as given; and two prove parts of this a second time, each on another road; that the texts together give the value is one line of my own. Each part of each text was read by one referee in two looks, and five of the fourteen referees took a short third; the texts hold given the third text of section 17 and texts of sections 30 to 35; and the authors' last replacements have not been read by the referees as made, except the places that a third look took in.</p>")
p = rep(p, "and for twenty-two one hour again holds four marks; the one for twenty-four is the one for twenty-two with two more marks on that hour).",
        "and for twenty-two one hour again holds four marks; the one for twenty-four is the one for twenty-two with two more marks on that hour: <em>so it was until 30 November;</em> the markings for twenty-two and twenty-four marks that the picture shows now are told at the end of this paragraph).")
p = rep(p, "for eighteen marks the count is the proved worst case now, section 35); the one for twenty-four is the one for twenty-two with two more marks on its hour of four.</li>",
        "for eighteen marks the count is the proved worst case now, section 35); the one for twenty-four is the one for twenty-two with two more marks on its hour of four. <em>Added still later on 30 November:</em> for twenty marks the count is the proved worst case now as well (section 36). For twenty-two and twenty-four marks a search of mine of 30 November, among markings of pairs of marks on the clock of 2,835 hours, found markings with more failing ways, and the picture shows them now: eleven pairs with 836,512 failing ways of 4,194,304, and eight pairs and two hours of four marks with 3,204,966 of 16,777,216, where the marking shown until then had 3,203,380 (counts told in section 36, not theorems). With more marks put on any one of their hours, these two markings and the two others with the same counts that the search found do not beat the picture's rows from twenty-six marks on (<a href=\"picture-files/family_test.py\">family_test.py</a>).</li>")
p = rep(p, "nineteen marks, and later eighteen, brought up to date on 30 November.", "nineteen marks, and later eighteen and twenty, brought up to date on 30 November.")
p = rep(p, "On 30 November: the dot for nineteen marks, and later that day the dot for eighteen.</p>", "On 30 November: the dot for nineteen marks, later that day the dot for eighteen, and later still the dot for twenty, with new markings for twenty-two and twenty-four.</p>")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched: data.py 4, ceilings.py 2, make_page.py 9')
