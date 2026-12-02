miss = []
def rep(fn, old, new, cnt=1):
    s = open(fn).read()
    if s.count(old) != cnt: miss.append((fn, old[:60], s.count(old))); return
    open(fn, 'w').write(s.replace(old, new))
rep('part3.tmpl.md', "(3) ≤ 7242 (from the fourth version on; 7636 before), 7688;", "(3) ≤ 7242 (from the fourth version on; 7636 before), and ≤ 7128 under (14,2,2,2,2) from the fifth version on (7688 before);")
print('MISSES:', miss)
