"""one-off (run after fix_parts7.py): the true description of the family `nh` in part3.md"""
s = open('part3.md').read()
old = "`nh` (not heavy: no level of 5, or two or three classes modulo 5 and a second level of 5 with even sizes; lists of 7 from the top or single)"
new = "`nh` (meant for the multisets that are not heavy: one class modulo 5, or two or three classes with the sizes (20,4), (22,2), (20,2,2), (18,6), (19,5), (14,10) or (12,12); every class is split again modulo 25, six times in ten into classes of even size; lists of 7 from the top or single, (4,2^10) at 11 half of the time; its line says how many of its multisets came out heavy)"
assert s.count(old) == 1; open('part3.md', 'w').write(s.replace(old, new)); print('ok')
