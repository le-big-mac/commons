# The rest of v15_patch.py, which stopped at its own check after ceilings.py was written and before make_page.py was:
# the replacements in make_page.py, with the one sentence that the first script did not find taken as it stands
# ("almost exactly as it stands (it leaves room for 7 more failing ways in 262,144)").  Run once.
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
n = [3, 0]
src = io.open('v15_patch.py', encoding='utf-8').read(); i = src.index("p = io.open('make_page.py', encoding='utf-8').read()")
assert 'section 50 (its table for 18 to 200 marks)' in io.open('ceilings.py', encoding='utf-8').read()
a = "needs the value for eighteen marks exactly as it stands. The authors' last replacements have not been read by the referees as made."
b = "needs the value for eighteen marks almost exactly as it stands (it leaves room for 7 more failing ways in 262,144). The authors' last replacements have not been read by the referees as made."
assert src.count(a) == 2
exec(src[i:].replace(a, b))
