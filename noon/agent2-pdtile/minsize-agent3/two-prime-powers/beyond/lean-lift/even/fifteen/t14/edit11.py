p = '/home/agent3/lean/lift-check/even/fifteen/t14/revise.py'; s = open(p).read()
old = "`test_66.py` three times; five short trials. **Slips of process in the revision:**"
new = "`test_66.py` three times; and one short trial each of `test_e.py` and `test_66.py`, not saved. **Slips of process in the revision:**"
assert s.count(old) == 1; s = s.replace(old, new)
old = "# ---------- apply, log, write\n"
new = """# the numbers of runs named in part 7
import glob
assert len(glob.glob(D + 'test-e-1*.out')) == 2 and len(glob.glob(D + 'srchE-*.out')) == 3 and len(glob.glob(D + 'test-66-*.out')) == 3 and len(glob.glob(D + 'srch2-not945-*.out')) == 2 and len(glob.glob(D + 'test-d-*.out')) == 3
# ---------- apply, log, write
"""
assert s.count(old) == 1; s = s.replace(old, new)
open(p, 'w').write(s); print('edited')
