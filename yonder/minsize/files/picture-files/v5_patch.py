# The picture page, fifth version (section 33 of the working note): sixteen and seventeen marks exact; markings for
# eighteen, twenty and twenty-two marks from searches of 29 November (counts, no theorems).  Changes data.py, the head
# of ceilings.py and the source column of make_page.py; the prose is changed by v5_prose.py.
# Run once in the fifth version's folder, then ceilings.py, data.py and make_page.py.
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
d = io.open('data.py', encoding='utf-8').read()
d = rep(d, "12 and 13 from section 31, 14 and 15 from section 32", "12 and 13 from section 31, 14 and 15 from section 32, 16 and 17 from section 33")
d = rep(d, "14: F(2023, 8192), 15: F(2327, 16384)}", "14: F(2023, 8192), 15: F(2327, 16384), 16: F(7609, 32768), 17: F(8697, 65536)}")
d = rep(d, "and carried by a run of mine to the clock of 945 hours; a count told in section 32 of the working note, not a theorem)\"),\n",
        "and carried by a run of mine to the clock of 945 hours; by the proof told in section 33 of the working note no marking of sixteen marks on a clock with an odd number of hours has more failing ways)\"),\n"
        " (18, [558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381], 2835, \"eighteen marks on a clock of 2,835 hours: two marks at each of the hours 558, 646, 1355, 1463, 1555, 1599, 1924, 2037 and 2381 (a marking on a clock of 405 hours found on 29 November with the search program of the AI instance that wrote the proof for fourteen marks, run by me, and carried by a run of mine to the clock of 2,835 hours; a count told in section 33 of the working note, not a theorem)\"),\n"
        " (20, [7, 7, 697, 697, 1060, 1060, 1504, 1504, 1540, 1540, 1878, 1878, 1954, 1954, 2101, 2101, 2228, 2228, 2371, 2371], 2835, \"twenty marks on a clock of 2,835 hours: two marks at each of the hours 7, 697, 1060, 1504, 1540, 1878, 1954, 2101, 2228 and 2371 (found in the same way as the marking for eighteen marks; a count told in section 33 of the working note, not a theorem)\"),\n"
        " (22, [474, 474, 1185, 1185, 1192, 1192, 1779, 1779, 2418, 2418, 2430, 2430, 2436, 2436, 2436, 2436, 2447, 2447, 2523, 2523, 2778, 2778], 2835, \"twenty-two marks on a clock of 2,835 hours: two marks at each of the hours 474, 1185, 1192, 1779, 2418, 2430, 2447, 2523 and 2778 and four at the hour 2436 (found in the same way as the marking for eighteen marks; a count told in section 33 of the working note, not a theorem)\"),\n")
d = rep(d, "    if m == 15:\n", "    if m == 17:\n        return (None, '17 marks on a clock of 255,255 hours, found by a search (the file oddbest.json lists the hours; \"The markings\" below says of what kind they are); by the proof told in section 33 of the working note no marking of seventeen marks on a clock with an odd number of hours has more failing ways')\n    if m == 15:\n")
io.open('data.py', 'w', encoding='utf-8').write(d)
c = io.open('ceilings.py', encoding='utf-8').read()
c = rep(c, "exact values, m = 2..15 (section 17; m = 2: section 16; m = 9..11: section 30; m = 12, 13: section 31; m = 14, 15: section 32);", "exact values, m = 2..17 (section 17; m = 2: section 16; m = 9..11: section 30; m = 12, 13: section 31; m = 14, 15: section 32; m = 16, 17: section 33);")
io.open('ceilings.py', 'w', encoding='utf-8').write(c)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "else 'section 32' if r['m'] in (14, 15) else 'section 17')", "else 'section 32' if r['m'] in (14, 15) else 'section 33' if r['m'] in (16, 17) else 'section 17')")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched: data.py, ceilings.py (head), make_page.py (the source column); the prose is changed by v5_prose.py')
