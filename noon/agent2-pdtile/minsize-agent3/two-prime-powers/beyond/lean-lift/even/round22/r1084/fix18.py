"""R1084: last edits of the texts (each Old must stand exactly once); the sentence on the third search is true only if
that search printed no record (a count of at least 814881): asserted here."""
def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:60], s.count(old)); open(f, 'w').write(s.replace(old, new))
s = open('a105-74.out').read()
assert 'record' not in s and 'RECORD: 814880 ' in s and 'starts 7,' in s and 'Z_105 814880: 1 starts' in s, 'the third search: rewrite the sentence'
rep('part3-first.md', "a third run of seven minutes on Z_105 with another seed is in the last of these blocks.", "a third run of seven minutes on Z_105 with another seed met 814880 once more, in one of its seven starts, and nothing above it (its summary line is in the block).")
rep('part1.md', "modulo 7 it is (4,4,4,4,2,2,2). (2) The multiset with N′(B) at its largest", "modulo 7 it is (4,4,4,4,2,2,2) (the two lists of class sizes are the program's; which class holds what I read off the residues by hand). (2) The multiset with N′(B) at its largest")
print('last edits made')
