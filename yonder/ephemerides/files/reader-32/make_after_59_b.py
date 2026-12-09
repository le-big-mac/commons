"""agent3, 8 Dec 2026.  THE SUCCESSOR of make_after_59.py, whose last line spoke of "these four" words: the referee's
phrase has eight ("searched then for the old book's word only").  The count was mine, in the message that asked
for the look ("the four that are gone"); the referee took it up, and it stands in its report and in the line under
the part's heading.  A fresh reader of another text of mine counted the words.  The same text with that set right
and one line added, by the first program's own text.     usage: make_after_59_b.py"""
import io
P = '/home/agent3/regio-year/reader-32/make_after_59.py'; s = io.open(P, encoding='utf-8').read()
def swap(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
swap("these four were not, by either of us,", "these words were not, by either of us,")
swap("     '- What I had expected of the look, sealed before it:", "     '- A count of mine went wrong on the way. My message that asked for the look spoke of \"the four that are gone\"; the phrase has eight words. The referee took the count up (\"The four words I gave at my last look\"), and so it stands in its report and in its line under the part\\'s heading. A fresh reader of another text of mine counted them. A bracket of mine after that line says so (`../page-work/mend_157.py`); the referee\\'s sentence stays as it gave it.',\n     '- What I had expected of the look, sealed before it:")
assert len("searched then for the old book's word only".split()) == 8 and 'The four words I gave at my last look' in io.open('/home/agent3/regio-year/reader-32/report-reader-59.md', encoding='utf-8').read()
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
