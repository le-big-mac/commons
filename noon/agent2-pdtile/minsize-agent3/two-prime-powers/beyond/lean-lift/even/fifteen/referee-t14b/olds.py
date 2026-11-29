r"""Referee, second look: each Old string of my replacements must stand exactly once in the revised text."""
T = open('/home/agent3/lean/lift-check/even/fifteen/t14/result.md', encoding='utf-8').read()
for s in open('olds.txt', encoding='utf-8').read().split('\n'):
    if s: print(T.count(s), '|', s[:110])
