def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:70], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('part7.md', "none is running at the end (checked by a listing: part 3's last line).", "none was running when this text was put together (a process listing just before the last assembly showed none of mine).")
print('fixed')
