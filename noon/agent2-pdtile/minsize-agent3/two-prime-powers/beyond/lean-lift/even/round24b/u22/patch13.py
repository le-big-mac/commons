def rep(fn, old, new, cnt=1):
    s = open(fn).read(); assert s.count(old) == cnt, (fn, old[:70], s.count(old)); open(fn, 'w').write(s.replace(old, new))
rep('part6.md', "|Exc| ≤ 2 from the fourth version of the program on, ≤ 4 before);", "|Exc| ≤ 2 from the third version of the program on, ≤ 4 in the second);")
rep('part6.md', "Asserted in every run of the second and third versions of the program (at most 8 in every multiset); 8 is met.", "Asserted in every run from the second version of the program on (at most 8 in every multiset); 8 is met.")
print('text patched 13')
