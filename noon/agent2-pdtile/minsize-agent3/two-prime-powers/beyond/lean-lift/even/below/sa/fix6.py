s = open('part0-head.md').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old[:50]
    s = s.replace(old, new)
rep("Written by one fresh instance on 2 December 2026, in about half an hour of the clock; proofs by hand;", "Written by one fresh instance on 2 December 2026; proofs by hand;")
rep("the group of 25: 11.8; the group of 7: 5.7; the rest 1.9. The shares stay near 79, 11, 5, 5 up to 200.", "the group of 25: 11.8; the group of 7: 5.7; the rest 1.8. Over the rows of the table of part 9 the four shares lie in 77.7 to 80.7, 11.1 to 11.9, 4.5 to 6.0 and 1.7 to 6.6 per cent.")
open('part0-head.md', 'w').write(s)
