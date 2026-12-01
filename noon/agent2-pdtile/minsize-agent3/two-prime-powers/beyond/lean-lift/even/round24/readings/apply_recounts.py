"""Section 43, the reader's finding 7 (only one of my recounts had its output on file), made otherwise than offered:
I made the two other recounts again with their outputs kept (twenty-four/recount43full.py, recount43-24.out,
recount43-26.out) and the sentence names the files.  Asserts on the outputs.  Run once.   usage: apply_recounts.py"""
import io, os, re
T = os.path.expanduser('~/lean/lift-check/even/twenty-four/')
a = open(T + 'recount43-24.out').read(); b = open(T + 'recount43-26.out').read()
assert 'exactn.count over all 2^24 signings: 3206110 bad signings (final43.json: 3206110: EQUAL)' in a and '(the same as in final43.json)' in a
assert 'exactn.count over all 2^26 signings: 12326382 bad signings (final43.json: 12326382: EQUAL)' in b and '(the same as in final43.json)' in b and 'exactpairs.count_exact: 12326382 bad signings (final43.json: 12326382: EQUAL)' in b
f = 'section-43.draft.md'; s = io.open(f, encoding='utf-8').read()
old = "`lean-lift/even/twenty-four/final43.json` has both, made by `collect43.py`."
new = "`lean-lift/even/twenty-four/final43.json` has both, made by `collect43.py`, which counts with `exactmulti.py`. My first runs with the counter of section 37's reader and with `exactpairs.py` left no file, as this section's reader found; I made them again after the reading, with the same numbers and the same counts by the least bad divisor, and kept the outputs (`twenty-four/recount43-24.out`, `recount43-26.out`, by `recount43full.py`)."
assert s.count(old) == 1; s = s.replace(old, new); io.open(f, 'w', encoding='utf-8').write(s); print('made: the sentence on the recounts names their outputs')
