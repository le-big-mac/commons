import re, sys
a = open('result.md').read()
old = "(Such D are of the brief's shape (1b), where the bound was 1.247776.)"
assert a.count(old) == 1
a = a.replace(old, "(Such D are, as I read the brief's description, of its shape (1b), where the bound was 1.247776.)")
pat = re.compile(r"about \d+ minutes \(20:11 to \d\d:\d\d UTC, 28 November 2026\)")
assert len(pat.findall(a)) == 1
a = pat.sub(sys.argv[1], a)
old = "`finalize2.py` to `finalize5.py` (how this text was put together)."
assert a.count(old) == 1
a = a.replace(old, "`finalize2.py` to `finalize6.py` (how this text was put together).")
open('result.md', 'w').write(a)
