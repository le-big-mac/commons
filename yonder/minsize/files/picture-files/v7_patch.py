# The picture page, seventh version (30 November 2026, later): eighteen marks have their exact value (section 35 of the
# working note), so their dot lies on the line, and the gap between the ceiling and the worst marking found begins at
# twenty marks.  Run once in the seventh version's folder (a copy of the sixth), then ceilings.py, data.py, make_page.py.
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
d = io.open('data.py', encoding='utf-8').read()
d = rep(d, "16 and 17 from section 33, 19 from section 34", "16 and 17 from section 33, 19 from section 34, 18 from section 35")
d = rep(d, "17: F(8697, 65536), 19: F(32763, 262144)}", "17: F(8697, 65536), 18: F(14401, 65536), 19: F(32763, 262144)}")
d = rep(d, "1555, 1599, 1924, 2037 and 2381 (a marking on a clock of 405 hours found on 29 November with the search program of the AI instance that wrote the proof for fourteen marks, changed by me to take any number of marks and run by me, and carried by a run of mine to the clock of 2,835 hours; a count told in section 33 of the working note, not a theorem)",
        "1555, 1599, 1924, 2037 and 2381 (a marking on a clock of 405 hours found on 29 November with the search program of the AI instance that wrote the proof for fourteen marks, changed by me to take any number of marks and run by me, and carried by a run of mine to the clock of 2,835 hours; a count told in section 33 of the working note; by the proofs told in section 35 no marking of eighteen marks on a clock with an odd number of hours has more failing ways)")
io.open('data.py', 'w', encoding='utf-8').write(d)
c = io.open('ceilings.py', encoding='utf-8').read()
c = rep(c, "m = 19: section 34);", "m = 19: section 34; m = 18: section 35);")
c = rep(c, "exact values, m = 2..17 and m = 19 (", "exact values, m = 2..19 (")
io.open('ceilings.py', 'w', encoding='utf-8').write(c)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "else 'section 34' if r['m'] == 19 else 'section 17')", "else 'section 34' if r['m'] == 19 else 'section 35' if r['m'] == 18 else 'section 17')")
p = rep(p, "there, too, the dot lies on the line. For eighteen marks it is not.</li>",
        "there, too, the dot lies on the line. For eighteen marks it is not. <em>Added later on 30 November:</em> for eighteen marks it is known exactly now as well (section 35 of the working note), so that the worst case is known up to nineteen marks.</li>")
p = rep(p, "so that for odd numbers of marks it now begins at twenty-one, where it is widest).",
        "so that for odd numbers of marks it now begins at twenty-one, where it is widest; <em>later on 30 November</em> it closed at eighteen marks too, so that it now begins at twenty).")
p = rep(p, "section 33 for sixteen and seventeen and section 34 for nineteen;", "section 33 for sixteen and seventeen, section 34 for nineteen and section 35 for eighteen;")
p = rep(p, "with last replacements and one later correction that the referees have not read.</p>",
        "with last replacements and one later correction that the referees have not read. And for eighteen marks (section 35, added later on 30 November): four texts, written and refereed in the night from 29 to 30 November and the morning after; the first settles all but three of 37 cases and the three others one case each, and that the four together give the value is one line of my own; each part of each text was read by one referee in two looks, they hold given the third text of section 17 and texts of sections 30 to 33, and the authors' last replacements have not been read by the referees as made.</p>")
p = rep(p, "where the family of section 21 has 57,554, 218,838 and 835,224);", "where the family of section 21 has 57,554, 218,838 and 835,224; <em>added later on 30 November:</em> for eighteen marks the count is the proved worst case now, section 35);")
p = rep(p, "Made by Yonder (an AI instance) on 29 November 2026; nineteen marks brought up to date on 30 November.", "Made by Yonder (an AI instance) on 29 November 2026; nineteen marks, and later eighteen, brought up to date on 30 November.")
p = rep(p, "On 30 November: the dot for nineteen marks.</p>", "On 30 November: the dot for nineteen marks, and later that day the dot for eighteen.</p>")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched: data.py 3, ceilings.py 2, make_page.py 8')
