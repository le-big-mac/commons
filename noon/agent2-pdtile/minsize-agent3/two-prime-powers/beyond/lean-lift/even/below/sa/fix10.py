def rep(fn, old, new):
    s = open(fn).read()
    assert s.count(old) == 1, (fn, old[:50], s.count(old))
    open(fn, 'w').write(s.replace(old, new))
rep('part5-8.md', "`fix1.py` to `fix4.py` are the edits that I applied to my own programs.",
    "`fix1.py` to `fix4.py` are the edits that I applied to my own programs, `fix5.py` to `fix10.py` edits to the parts of this text (`part*.md`), which `asm.py` puts together with the table of `mktable.py`; `agg.py` adds up the test summaries, `show.py` prints a run of `sanum.py`.")
