"""helper: every occurrence of a word about the readings in result.md, with its line number and context"""
import re, sys
s = open(__import__('sys').argv[1], encoding='utf-8').read().split('\n')
for i, line in enumerate(s, 1):
    for m in re.finditer(r'nobody|one look|unread|unrefereed|not refereed|second look|read as new', line):
        a = max(0, m.start() - 130); b = min(len(line), m.end() + 70)
        print('%d: ...%s...' % (i, line[a:b]))
