"""N22, after the report: two last touch-ups."""
def rep(fn, pairs):
    s = open(fn).read()
    for a, b in pairs:
        if s.count(b) == 1 and (s.count(a) == 0 or a in b): continue
        assert s.count(a) == 1, (fn, a[:70], s.count(a))
        s = s.replace(a, b)
    open(fn, 'w').write(s)
rep('part4.md', [
 ("5. **Remark R16** (10 for sixteen elements): used only for 7144 under (14,2,2,2,2);", "5. **Remark R16** (10 for sixteen elements; R14a's Fact E16, a refereed text, has 8 for the same thing, and with it 7128 for 7144: added after the report): used only for 7144 under (14,2,2,2,2);"),
])
rep('part3b.md', [
 ("and 422, 450, 452, 482, 514 are met (`craft22d.out`).", "and 422, 450, 452, 482, 514 are met (`craft22d.out`); the five exact numbers of (A7) are asserted by `testo6.py` for every multiset of its runs (\"pure7 is the number of its list\")."),
])
print('revise3: done')
