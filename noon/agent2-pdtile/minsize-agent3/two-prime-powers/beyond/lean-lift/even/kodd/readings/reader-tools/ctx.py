# Reader's tool: print each occurrence of a string in a file with context and its line number.
import sys
path, width = sys.argv[1], int(sys.argv[2])
s = open(path, encoding='utf-8').read()
for pat in sys.argv[3:]:
    print('===', pat, ' occurrences:', s.count(pat))
    i = s.find(pat)
    while i >= 0:
        ln = s.count('\n', 0, i) + 1
        print('  [line %d] …%s…' % (ln, s[max(0, i - width):i + len(pat) + width].replace('\n', ' ⏎ ')))
        i = s.find(pat, i + 1)
