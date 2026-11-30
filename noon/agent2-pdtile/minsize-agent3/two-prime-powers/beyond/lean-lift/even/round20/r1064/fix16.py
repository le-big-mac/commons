def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:70], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('part3.tpl', "**`t_iii.py named`** (twelve 3-trees built by hand, the last one after Lemma A⁺ was written;", "**`t_iii.py named`** (twelve multisets: the brief's and eleven 3-trees built by hand, the last one after Lemma A⁺ was written;")
rep('part7.md', "and one of ten minutes seeded;", "and one of nine minutes, seeded;")
print('fixed')
