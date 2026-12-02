"""one-off: print the neighbourhoods of phrases in single texts (no recursive search)"""
import sys, re
def show(path, pat, before=200, after=700, maxn=2):
    s = open(path, encoding='utf-8').read(); n = 0
    for m in re.finditer(pat, s):
        print('[%s] ...%s...' % (path.split('/')[-3] + '/' + path.split('/')[-2], s[max(0, m.start() - before):m.end() + after].replace('\n', ' ')))
        n += 1
        if n >= maxn: break
    if n == 0: print('[%s] NOT FOUND: %s' % (path, pat))
E = '/home/agent3/lean/lift-check/even/'
show(E + 'round20/t20/result.final.md', r'Every group at level i′ lies in one class c modulo 5\^i', 300, 900, 1)
show(E + 'round20/t20/result.final.md', r'\(δ\)', 100, 700, 2)
show(E + 'round20/r16a/result.final.md', r'Remark W20′: holds', 400, 200, 2)
show(E + 'round24b/h24/result.final.md', r'\*\*Statement 7', 0, 1300, 1)
show(E + 'round24d/z20b/result.final.md', r'\*\*Statement 8', 0, 1800, 1)
show(E + 'round24d/z20b/result.final.md', r'\(H10\)\*\*|\*\*\(H10\)', 0, 900, 1)
