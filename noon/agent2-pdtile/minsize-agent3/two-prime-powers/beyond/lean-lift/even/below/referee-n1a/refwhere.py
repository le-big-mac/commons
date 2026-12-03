# refwhere.py -- referee n1a: where a string stands in a text (line number and the words around it).
import sys
path = sys.argv[1]
for x in sys.argv[2:]:
    for i, line in enumerate(open(path).read().split('\n'), 1):
        j = line.find(x)
        while j >= 0:
            print('%s  line %d: ...%s...' % (x, i, line[max(0, j - 220):j + len(x) + 120]))
            j = line.find(x, j + 1)
