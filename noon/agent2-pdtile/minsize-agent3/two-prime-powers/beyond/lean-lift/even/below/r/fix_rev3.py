# revise_r.py: the count of the referee's lines that I saw, by command (eight lines with "105"); the file list
import subprocess
s = open('revise_r.py', encoding='utf-8').read()
n105 = sum(1 for l in open('/home/agent3/lean/lift-check/even/below/referee-rb/rbcount.py', encoding='utf-8') if '105' in l)
assert n105 == 8, n105
def rep(old, new):
    global s
    assert s.count(old) == 1, old[:70]
    s = s.replace(old, new)
rep("one line of its `rbagg.out` and five lines of its `rbcount.py` found by search (for its multiset of seventeen elements, which is not written out there)",
    "one line of its `rbagg.out` and the eight lines of its `rbcount.py` that a search for \"105\" gave (I looked for its multiset of seventeen elements, which is not written out there)")
rep("`revise_r.py` (builds this text from `result.as-returned.md`; every replacement is asserted to match once, every quotation to stand in its file);",
    "`revise_r.py` (builds this text from `result.as-returned.md`; every replacement is asserted to match once, every quotation to stand in its file; with `fix_rev.py`, `fix_rev2.py`, `fix_rev3.py`, which changed it before and after my reading of the text in place);")
open('revise_r.py', 'w', encoding='utf-8').write(s)
print('ok')
