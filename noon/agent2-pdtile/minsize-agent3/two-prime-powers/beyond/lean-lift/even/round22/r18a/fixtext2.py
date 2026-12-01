"""one-off: credit N22's proof for the list of structures (text edits only)"""
s = open('r1b.md').read()
old = "the enumeration of `tool1.py` (a computation without signings: the proof reduces (a) to it).*"
new = "the enumeration of `tool1.py` (a computation without signings: the proof reduces (a) to it; **the same list stands in N22's proof of its Lemma C22**, from its `tab22.out`: \"every other structure, from the top: ((4^5); 2): 4100; ((6,4^3,2); 2): 3840; ((6,6,4,2,2); 2): 3600; …\", which I read after `tool1.py` had run).*"
assert s.count(old) == 1
open('r1b.md', 'w').write(s.replace(old, new))
t = open('r5.md').read()
old = "The 4614 of (a) is N22's count C12"
new = "The list of the structures of one level with their numbers by Tool 1 is N22's (the proof of its Lemma C22, \"One level only\"); `tool1.py` makes it again and agrees with it in the three top lines outside the heavy lists (4100, 3840, 3600). The 4614 of (a) is N22's count C12"
assert t.count(old) == 1
open('r5.md', 'w').write(t.replace(old, new))
u = open('r4.md').read()
old = "- **N22**: part 1 read (Lemma S22, Lemma F22, Lemma C22, Lemma A22, Proposition O6, Remark R16, Lemma N22, Remark D); no proof read."
new = "- **N22**: part 1 read (Lemma S22, Lemma F22, Lemma C22, Lemma A22, Proposition O6, Remark R16, Lemma N22, Remark D); of the proofs only the paragraphs \"q = 5\" of the proof of Lemma C22 (\"Two levels\", \"One level only\"), read after Lemma NH was written, to see what the clause on two levels rests on; no other proof read."
assert u.count(old) == 1
open('r4.md', 'w').write(u.replace(old, new))
print('text fixed (2)')
