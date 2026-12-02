def rep(fn, old, new, cnt=1):
    s = open(fn).read(); assert s.count(old) == cnt, (fn, old[:70], s.count(old)); open(fn, 'w').write(s.replace(old, new))
rep('part6.md', "written last, in the last hour, and read by me once.", "written last in this sitting, and read by me once.")
print('text patched 9')
