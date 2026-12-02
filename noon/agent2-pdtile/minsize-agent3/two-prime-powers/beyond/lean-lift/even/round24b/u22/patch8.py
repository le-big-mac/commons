def rep(fn, old, new, cnt=1):
    s = open(fn).read(); assert s.count(old) == cnt, (fn, old[:70], s.count(old)); open(fn, 'w').write(s.replace(old, new))
rep('part2.md', "(fourteen signs do not add up to 0 … they are equal)", "(fourteen equal signs do not add up to 0)")
rep('part3.tmpl.md', "**The named multisets** (the output of `exc22.py 1 0 named`, third version; every line a count over all signings):", "**The named multisets** (the output of `exc22.py 4 0 named`, fourth version; every line a count over all signings):")
rep('assemble.py', "open('named-3.out')", "open('named-4.out')")
print('text patched 8')
rep('part1.md', "(2 signings; I did not work out whether the two kinds exclude each other here). (Written last in this sitting.)",
    "(2 signings). (The two kinds probably exclude each other as in (IV): in each structure of the twelve, they would hold all of the six of 17 or none, where the first kind needs five of them, or a sum ±10; I did not write this out, and claim 4. Written last in this sitting.)")
rep('part7.md', "whether the two kinds of Statement 3 (V) exclude each other under (12,4,2,2,2);", "the exclusion of the two kinds of Statement 3 (V) under (12,4,2,2,2), which I believe and did not write out (so 4 stands where 2 is likely);")
print('text patched 8b')
rep('part1.md', "It is asserted by my program; no proof below uses it.)", "It is asserted by my program; of the proofs below only Statement 3 (V) uses it, once.)")
rep('part1.md', "U20's Statement 1 and Statement 11 (R), Lemma S22, Lemma F22, Lemma C22 ((5), (11), (13), (17), (19)), Lemma A22, Proposition O6, Lemma N22 (b).* Let η ∈ N′(A).",
    "U20's Statement 1 and Statement 11 (R), Lemma S22, Lemma F22, Lemma C22 ((5), (11), (13), (17), (19)), Lemma A22, Proposition O6, Lemma N22 (b); for (V) and (V′) also Tool Y and Fact T″ (which stands after this statement and does not use it).* Let η ∈ N′(A).")
print('text patched 8c')
rep('part7.md', "under eight of the ten heavy lists M(η) is described for every signing ((III), (IV));", "under nine of the ten heavy lists M(η) is described for every signing ((III), (IV), (V));")
print('text patched 8d')
import re
lines = open('part6.md').read().split('\n'); k = 0; out = []
for l in lines:
    if re.match(r'^\d+\. ', l):
        k += 1; l = re.sub(r'^\d+\. ', '%d. ' % k, l)
    out.append(l)
open('part6.md', 'w').write('\n'.join(out)); print('part 6 renumbered: %d items' % k)
rep('part7.md', "- **The family `plan`**", "- **A patch that did not apply:** the run `named-3` was first made with a program in which one of my patches (the assertion of Fact T″ and the bound 2 for the class of ten) had failed to apply; I applied it and made the run again, and the file is the second run. The versions of the program are kept as `exc22.v1.py`, `exc22.v2.py`, `exc22.v3.py`; `exc22.py` is the fourth.\n- **The family `plan`**")
print('text patched 8e')
rep('part5.md', "I found by the sums and built; I do not know whether any of them stands in a text that I did not read.",
    "I found by the sums and built (the signings of {7^l, 19·5^k} are N22's two signings of N_19, structure ((4,1^18); 0) in the table of its proof of Lemma C22; that they can be bad at 7^l as well is what I add); I do not know whether any of them stands in a text that I did not read.")
print('text patched 8f')
rep('part0.md', 'except the clauses that part 3 names (the structure clause for 17 in Statement 2; the "exactly if" of Statement 3 (III); Statement 5)',
    'except the clauses that part 3 names (the structure clauses of Statement 2 other than the one for 17; the "exactly if" of Statement 3 (III); Statement 5)')
rep('part3.tmpl.md', 'NOT asserted as such: the structures in the clause for q = 17 ((16,1^6) at 7).',
    'The structures of the clause for q = 17 (((6,1^16); 0) at 17, (16,1^6) at 7) are ASSERTED from the fourth version on, for every multiset with a signing of that kind; the structure clauses for q = 11 and q = 13 are not asserted as such.')
print('text patched 8g')
rep('part7.md', "- **A slip against the rules of the brief:** for about half a minute",
    "- **A second slip, possibly:** one recursive search of mine (for the string \"(O15)\", over `round22/`, `round23/` and `round-n24/`, only in files named `result.final.md`, with the names beginning with `expect` and `score` left out) did not leave out `round22/mine/`, which the brief closes. It printed nothing. I did not look whether that folder holds a file of that name, and I opened nothing in it.\n- **A slip against the rules of the brief:** for about half a minute")
print('text patched 8h')
rep('part1.md', "η maps S into N′(A), and if two different signings of S have the same η, that η lies in Exc(A) and has opposite signs on P.",
    "η maps S into N′(A); no three signings of S have the same η; and if two different signings of S have the same η, that η lies in Exc(A) and has opposite signs on P.")
print('text patched 8i')
