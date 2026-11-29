a = open('result.md').read()


def rep(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:70])
    return s.replace(old, new)


a = rep(a, "the conjecture's ten decimals are a guess (§7 says why).", "the conjecture's nine decimals are a guess (§7 says why).")
a = rep(a, "`hill2.py` was patched once (random starts) between its two rounds of runs; the first round's\noutputs were written by the version before.",
        "`hill2.py` was patched once (random starts) after its first round of runs; the two outputs of that round\n(`hill2-G225-11.out`, `hill2-F45-12.out`) were written by the version before.")
a = rep(a, "`finalize.py` with its two\ntext files, `finalize2.py` (how this text was put together).", "`finalize.py` with its two\ntext files, `finalize2.py`, `finalize3.py` (how this text was put together).")
open('result.md', 'w').write(a)
print('ok', len(a))
