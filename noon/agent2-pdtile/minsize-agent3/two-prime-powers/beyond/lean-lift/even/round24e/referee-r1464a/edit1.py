# one edit of refpairs.py: also assert that the frame (with the actual numbers) is at most the number of the case
p = 'refpairs.py'
s = open(p, encoding='utf-8').read()
old = "    c(nP <= frame, 'the frame of Lemma F (%s): %d pairs, frame %d' % (case, nP, frame))\n"
new = old + "    c(frame <= num, 'the frame with the actual numbers (%d) is at most the number of the case (%d), %s' % (frame, num, case))\n"
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "        c(part2 <= tnum, 'C2b: pairs through III (%d) <= the number of the sub-case (%d), %s' % (part2, tnum, case))\n"
new2 = old2 + "        c(frame - om * nZII <= tnum, 'C2b: the part of the frame for III (%d) <= the number of the sub-case (%d), %s' % (frame - om * nZII, tnum, case))\n"
assert s.count(old2) == 1
s = s.replace(old2, new2)
open(p, 'w', encoding='utf-8').write(s)
print('edited')
