import re, sys
a = open('result.md').read()
new = sys.argv[1]
pat = re.compile(r"about \d+ minutes \(20:11 to \d\d:\d\d UTC, 28 November 2026\)")
assert len(pat.findall(a)) == 1
a = pat.sub(new, a)
old = "`finalize2.py`, `finalize3.py`, `finalize4.py` (how this text was put together)."
assert a.count(old) == 1
a = a.replace(old, "`finalize2.py` to `finalize5.py` (how this text was put together).")
open('result.md', 'w').write(a)
print(new)
