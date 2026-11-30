def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:70], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('part3.tpl', "`lib20.count` is the second counter);", "`lib20.count` is the second counter; both use `lib20.elem_vecs`, so they are two programs with one common routine; the three files are byte for byte T20's, by `sha256sum`);")
print('fixed')
