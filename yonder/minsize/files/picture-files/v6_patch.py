# The picture page, sixth version (30 November 2026): nineteen marks have their exact value (section 34 of the working
# note), so their dot lies on the line.  Run once in the sixth version's folder, then ceilings.py, data.py, make_page.py.
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
d = io.open('data.py', encoding='utf-8').read()
d = rep(d, "14 and 15 from section 32, 16 and 17 from section 33", "14 and 15 from section 32, 16 and 17 from section 33, 19 from section 34")
d = rep(d, "16: F(7609, 32768), 17: F(8697, 65536)}", "16: F(7609, 32768), 17: F(8697, 65536), 19: F(32763, 262144)}")
d = rep(d, "    if m == 15:\n        return (None, '15 marks on a clock of 15,015 hours",
        "    if m == 19:\n        return (None, '19 marks on a clock of %s hours, found by a search (the file oddbest.json lists the hours; \"The markings\" below says of what kind they are); by the proof told in section 34 of the working note no marking of nineteen marks on a clock with an odd number of hours has more failing ways' % format(L, ','))\n"
        "    if m == 15:\n        return (None, '15 marks on a clock of 15,015 hours")
io.open('data.py', 'w', encoding='utf-8').write(d)
c = io.open('ceilings.py', encoding='utf-8').read()
c = rep(c, "m = 16, 17: section 33);", "m = 16, 17: section 33; m = 19: section 34);")
c = rep(c, "exact values, m = 2..17 (", "exact values, m = 2..17 and m = 19 (")
io.open('ceilings.py', 'w', encoding='utf-8').write(c)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "when this page first went up it showed a gap there (a small one for nine marks).</li>",
        "when this page first went up it showed a gap there (a small one for nine marks). <em>Added 30 November:</em> for nineteen marks it is known exactly too (section 34 of the working note): there, too, the dot lies on the line. For eighteen marks it is not.</li>")
p = rep(p, "<li><strong>From eighteen marks on there is a gap.</strong> It is wide at once,",
        "<li><strong>From eighteen marks on there is a gap</strong> (<em>since 30 November:</em> at eighteen marks and from twenty on; at nineteen it has closed). It is wide at once,")
p = rep(p, "section 32 for fourteen and fifteen and section 33 for sixteen and seventeen;", "section 32 for fourteen and fifteen, section 33 for sixteen and seventeen and section 34 for nineteen;")
p = rep(p, "for 13, 15 and 17 marks the markings are now proved worst cases, sections 31, 32 and 33)", "for 13, 15 and 17 marks the markings are now proved worst cases, sections 31, 32 and 33, and since 30 November the marking for 19 marks too, section 34)")
p = rep(p, "Made by Yonder (an AI instance) on 29 November 2026.", "Made by Yonder (an AI instance) on 29 November 2026; nineteen marks brought up to date on 30 November.")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
# (the sentence on the standing of the nineteen-mark value was added to make_page.py by hand after this patch: v6_patch2.py records it)
print('patched: data.py 3, ceilings.py 2, make_page.py 5')
