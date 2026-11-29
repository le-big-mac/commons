"""Joins the parts into result.md, with a few replacements (each asserted to hit exactly once)."""
import sys, re
minutes = sys.argv[1]
def rd(fn): return open(fn).read()
p0 = rd('part0.md'); p1 = rd('part1.md'); t1 = rd('part-ten-claims.md'); p2 = rd('part2.md'); t2 = rd('part-ten-proofs.md')
p3 = rd('part3.md'); p4 = rd('part4567.md')
def rep(s, old, new):
    assert s.count(old) == 1, old[:60]
    return s.replace(old, new)
p0 = rep(p0, "written in about ninety minutes by one instance", "written in about %s minutes by one instance" % minutes)
p1 = rep(p1, "**Given** (third text, by name; what I read of each is in part 4):",
         "**Given** (third text, by name; places: (F1) to (F3) in its §1; Proposition 3 and Remarks 3.2, 3.3 in §2; Lemma P,\nLemma G, Proposition 5 in §3; Theorem 6, the exact values, \"the root of the shapes\" in §4; Remark 6.1 in §6; what I\nread of each is in part 4):")
p1 = rep(p1, "has signs adding up to ±3; for ten elements on powers of\n3, P(X) ≤ 19/512); Lemma P;", "has signs adding up to ±3); Lemma P;")
p4 = rep(p4, "and β(9) ≤ 13/256\n  only on moduli prime to 3 (S9, proved here).",
         "and for nine\n  elements only (S9), which is proved here from Lemma 3 (a).")
big = 0
for fn in ('eleven-x7-41.out', 'eleven-eq-42.out', 'eleven-rand-43.out', 'eleven-unif-44.out'):
    for line in rd(fn).splitlines():
        mm = re.match(r'\s+L5 sizes \(3, 2, 2, 2, 2\)\s+R=0 largest met\s+(\d+)\s+bound 32', line)
        if mm: big = max(big, int(mm.group(1)))
p4 = rep(p4, "The bound for\n   ((3,2,2,2,2); 0) is mine and was met by few multisets in the tests.",
         "The bound for\n   ((3,2,2,2,2); 0) is mine; the largest value met for that structure was %d/1024 against the bound 32/1024, so\n   it was tested far from equality." % big)
p4 = rep(p4, "Nothing of this is proved\n  or tested; a proof needs", "Nothing of this is proved\n  or tested. " + rd('twelve-lead.txt') + " A proof needs")
p1 = rep(p1, "## 1. What is claimed\n", "## 1. What is claimed (numbered statements; nine and eleven elements first, then ten)\n")
text = p0 + p1 + t1 + '\n' + p2 + t2 + '\n' + p3 + '\n' + p4
text = rep(text, "As in (3) above: the single elements have", "As in step (3) of the proof of Lemma 4: the single elements have")
text = text.replace('Theorem 9', 'Theorem 5')
text = rep(text, "**Ten elements, Theorem 5** (`test10b.py`; asserted", "**Ten elements, Theorem 5** (`test10b.py`, where it is still called Theorem 9; asserted")
assert '## 2. The proofs' in text and '## 3. The tests' in text and '## 7.' in text
open('result.md', 'w').write(text)
print('result.md:', len(text.split()), 'words;', text.count('\n'), 'lines')
