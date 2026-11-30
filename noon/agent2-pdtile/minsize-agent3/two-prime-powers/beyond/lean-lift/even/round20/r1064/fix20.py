def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:70], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('part2.md', "exactly if the five class sums are equal, to q say; outside F_0, q = 2u: η′ is u on the classes of two", "exactly if the five class sums are equal, to c say; outside F_0, c = 2u: η′ is u on the classes of two")
rep('part2.md', "*One full group (6,2,2,2,2):* q = 2u again;", "*One full group (6,2,2,2,2):* c = 2u again;")
print('fixed')
