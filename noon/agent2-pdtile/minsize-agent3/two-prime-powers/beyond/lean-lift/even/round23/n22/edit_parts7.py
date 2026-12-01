"""N22: one more slip recorded in section 7."""
def rep(fn, pairs):
    s = open(fn).read()
    for a, b in pairs:
        if s.count(b) == 1 and (s.count(a) == 0 or a in b): continue
        assert s.count(a) == 1, (fn, a[:60], s.count(a))
        s = s.replace(a, b)
    open(fn, 'w').write(s)
rep('part4.md', [
 ("`testr16.py` was corrected before its first run (`fix_r16.py`).", "`testr16.py` was corrected before its first run (`fix_r16.py`). `craft22.py` asserts three more numbers since its second run (`fix_craft.py`). The assembling program misread one placeholder at its first run and was corrected (`fix_asm.py`). One command of mine called `python3 -c \"print(1)\"` outside the wrapper that the brief prescribes (it computes nothing and was a slip of typing; every program of this text ran through the wrapper)."),
])
print('slips completed')
