"""prints, for each number given, every place of result.md that has it, with some words around (a reading aid)
usage: look.py NUMBER ..."""
import sys, io, re
s = io.open('result.md', encoding='utf-8').read()
for k in sys.argv[1:]:
    ms = [m.start() for m in re.finditer(re.escape(k), s)]
    print('== %s: %d places' % (k, len(ms)))
    for a in ms: print('   ...' + s[max(0, a - 75):a + len(k) + 55].replace('\n', ' / ') + '...')
