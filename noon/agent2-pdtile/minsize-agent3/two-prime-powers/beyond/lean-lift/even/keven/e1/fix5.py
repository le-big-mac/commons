s = open('result.md').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70]); s = s.replace(old, new)
rep("Nothing is imported from other folders. **No failure in any run.** The totals", "Nothing is imported from other folders. **No failure in any run, except in the first run of `test_c.py`, whose generator was faulty (see its item).** The totals")
rep("triples x, x + L/3, x + 2L/3 when 9 | L) over the inner decorations of `test_strip.py`.", "triples x, x + L/3, x + 2L/3 when 9 | L) over inner decorations built as in `test_strip.py`.")
rep("`fix3.py`, `fix4.py` (one-off scripts", "`fix3.py`, `fix4.py`, `fix5.py` (one-off scripts")
open('result.md', 'w').write(s)
