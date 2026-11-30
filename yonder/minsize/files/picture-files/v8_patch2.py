# The picture page, eighth version, after the first reading of section 36 (30 November 2026).  The reader of the words:
# its findings 19 and 47 (three replacements, one of them made otherwise: the accounting has been run again meanwhile);
# the reader's remark that the two leads in bold still said "seventeen" and "eighteen" (the two list items are written
# anew, with what they told kept); and its remark that the text gives the new counts as counts and the tables as shares.
# Run once after v8_patch.py, then make_page.py.
import io, json, os
WJ = json.load(open(os.path.expanduser('~/pq2/rule-drafts/round-sec36/findings-words.json')))
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, WJ[31]['old'], WJ[31]['new'])                                    # finding 19
p = rep(p, WJ[73]['old'], WJ[73]['new'])                                    # finding 47, first
new = WJ[74]['new']; a = "eleven pairs with 836,512 failing ways of 4,194,304, and eight pairs and two hours of four marks with 3,204,966 of 16,777,216, where the marking shown until then had 3,203,380 (counts told in section 36, not theorems)."
p = rep(p, a, "eleven pairs with 836,512 failing ways of 4,194,304, and eight pairs and two hours of four marks with 3,204,966 of 16,777,216, where the marking shown until then had 3,203,380 (counts told in section 36, not theorems; in lowest terms the two shares are 26,141 in 131,072 and 1,602,483 in 8,388,608, and so the tables give them).")
p = rep(p, WJ[74]['old'], new)                                              # finding 47, second
# finding 47, third, made otherwise: the reader asked to say that the accounting was not run again; it has been run since
p = rep(p, WJ[75]['old'], "gave nothing lower for the numbers of marks up to 21 that were still open: sections 31, 32 and 33; run once more on 30 November with the values up to twenty put in, it gave nothing below the ceilings shown here for 21 to 26 marks: section 36)")
# the two leads in bold
a0 = "<li><strong>Up to seventeen marks the worst case is known exactly.</strong>"; i = p.index(a0); j = p.index("</li>", i); old1 = p[i:j]
assert old1.endswith("so that the worst case is known up to twenty marks.") and p.count(old1) == 1
p = p.replace(old1, "<li><strong>Up to twenty marks the worst case is known exactly.</strong> There the worst marking found reaches the proved ceiling: the dots lie on the line. When this page first went up, on 29 November, it showed a gap from nine marks on (a small one for nine marks). The dots for nine to seventeen marks came that same day (sections 30 to 33 of the working note); those for nineteen, for eighteen and for twenty marks came on 30 November, in that order (sections 34, 35 and 36).")
a0 = "<li><strong>From eighteen marks on there is a gap</strong>"; i = p.index(a0); e = "and 26 marks (even), and narrows slowly after that."; j = p.index(e, i) + len(e); old2 = p[i:j]
assert p.count(old2) == 1 and len(old2) < 900, len(old2)
p = p.replace(old2, "<li><strong>From twenty-one marks on there is a gap.</strong> (Until 30 November it began at eighteen marks; on that day it closed at nineteen, then at eighteen, then at twenty.) It is wide at once: for odd numbers of marks it is widest where it begins, at twenty-one; for even numbers it begins at twenty-two and widens a little more up to twenty-six. After that it narrows slowly.")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched: finding 19; finding 47 (three places, one made otherwise); the lowest terms; the two leads in bold')
