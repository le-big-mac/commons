"""R1084: one-off edit of assemble.py: the placeholder of the second search (each Old must stand exactly once)."""
import os
s = open('assemble.py').read()
old = "        assert k in p0, k\n"
assert s.count(old) == 1
s = s.replace(old, "")
old = "           '{BEST8505}': best.pop(), '{B11A}': b11['(a)'], '{B11B}': b11['(b)']}\n"
assert s.count(old) == 1
s = s.replace(old, "           '{BEST8505}': best.pop(), '{B11A}': b11['(a)'], '{B11B}': b11['(b)'],\n           '{MORE_SEARCH}': ('A second run of the same search, on the moduli 525, 735 and 1155 (level 1 with 25, with 49, with 11), is in the block after it.' if os.path.exists('a-other-72.out') else '')}\n")
s = s.replace("import re, glob, io, contextlib, datetime\n", "import re, glob, io, contextlib, datetime, os\n")
open('assemble.py', 'w').write(s)
print('assemble.py edited (second search)')
