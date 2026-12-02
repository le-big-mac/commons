"""after the second looks: three sentences that still told the state before"""
def rep(name, pairs):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70], s.count(old)); s = s.replace(old, new)
    open(name, 'w').write(s)
rep('part4.md', [
 ("the two heavy bounds 27808 and 27240 (as returned: four heavy numbers with a class of twelve or more), 14942 (as returned 14946, and Remark R18's 40):", "14942 (as returned 14946, and Remark R18's 40; as returned also four heavy numbers with a class of twelve or more, and at the second looks the two heavy bounds 27808 and 27240, in whose places the values met now stand):"),
 ("no count of anybody's has met a signing of (S10))", "no count of mine, and by their second reports none of the referees', has met a signing of (S10))"),
])
rep('part3.md', [
 ("a line reads: list: |N′| = (five equal sums + further signings at powers of 5) + (a); for a bound the count shown is the largest of the three, asserted by the assembling program):", "a line reads: list: |N′| = (five equal sums + further signings at powers of 5) + (a)):"),
])
print('ok')
