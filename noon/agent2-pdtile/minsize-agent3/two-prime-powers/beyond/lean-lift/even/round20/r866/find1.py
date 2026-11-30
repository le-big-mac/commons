import re
T = open('result.md').read().split('\n')
for i, line in enumerate(T, 1):
    for m in re.finditer(r'nobody|one look|not read the additions|unrefereed|as returned, under refereeing|under refereeing', line):
        a = max(0, m.start() - 75); print('%d: …%s…' % (i, line[a:m.end() + 45]))
