import sys
src = open(sys.argv[1], encoding='utf-8').read()
for line in open(sys.argv[2], encoding='utf-8').read().split('\n'):
    if line: print(src.count(line), '|', repr(line[:90]))
