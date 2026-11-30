# ctx2.py FILE WORDS... -- referee, second look: every place of a phrase with what stands around it; and how often
# each given stretch stands in the file.  Reads only.
import sys, re
text = open(sys.argv[1], encoding='utf-8').read()
mode = sys.argv[2]
if mode == 'ctx':
    phrase, w = sys.argv[3], int(sys.argv[4])
    lines = text.split('\n')
    k = 0
    for ln, line in enumerate(lines, 1):
        for m in re.finditer(re.escape(phrase), line):
            k += 1
            a, b = max(0, m.start() - w), min(len(line), m.end() + w)
            print('[%d] line %d: …%s…' % (k, ln, line[a:b]))
    print('places of "%s": %d' % (phrase, k))
else:
    for path in sys.argv[3:]:
        s = open(path, encoding='utf-8').read().rstrip('\n')
        print('%s: stands %d time(s); first 70 characters: %s' % (path, text.count(s), s[:70]))
