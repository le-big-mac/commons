import re
p = open('plan-below.md').read()
reps = [
 ("**[the same proof gives it: `root/three` Theorem 1 restricted; re-read that a signing bad at some e prime to 3 is bad at a fully live divisor of that e, the descent of (T4)]** 0.8.",
  "**[the same proof gives it: `root/three` Theorem 1 restricted to the divisors prime to 3. The descent stays inside the divisors of e: `quarter/two`'s Lemma 2 (lines 99 to 107, read by me after the runs) shows \"bad at d and no cell of d is p-full ⟹ bad at d/p\", so the least divisor of e at which a signing is bad is 1 or fully live; that different fully live divisors have different patterns is (T6), not read]** 0.8."),
 ("any referee's report; the proofs of (T4), (T6), Lemma T, Lemma G.",
  "any referee's report; the proofs of (T6), Lemma T, Lemma G (of (T4) I read the proof, `quarter/two` Lemma 2)."),
]
for old, new in reps:
    assert p.count(old) == 1, old[:50]
    p = p.replace(old, new)
open('plan-below.md', 'w').write(p)
# counts by command for the plan's words
src = open('test_rules.py').read()
mods = re.search(r"random\.choice\(\[([0-9, ]+)\]\)\n    m = ", src).group(1).split(',')
print("moduli in test_rules.py:", len(mods), "all odd:", all(int(x) % 2 for x in mods))
sizes = []
for line in open('run-nu0.03-200.out'):
    mm = re.match(r"m= *(\d+) bound.*rows over target: (\d+) of", line)
    if mm and int(mm.group(2)) > 0: sizes.append((int(mm.group(1)), int(mm.group(2))))
print("nu = 0.03 up to 200: sizes with rows over the target:", sizes, "number of sizes:", len(sizes), "largest number of rows:", max(s[1] for s in sizes))
print("words in the plan:", len(p.split()))
