def rep(fn, old, new, cnt=1):
    s = open(fn).read(); assert s.count(old) == cnt, (fn, old[:70], s.count(old)); open(fn, 'w').write(s.replace(old, new))
rep('part1.md', "*Given: (F1) in both directions, (F2), (Z), (D7), (★1), (★2), Lemma S22, Lemma F22, Lemma A22 ((A11): the two structures",
    "*Given: (F1) in both directions, (F2), (F3), (Z), (D7), (★1), (★2), U20's Statement 11 (R), Lemma S22, Lemma F22, Lemma A22 ((A11): the two structures")
rep('part0.md', "the first file of the folder is stamped @@FIRST@@ and the text was put together at @@NOW@@ (both by command).",
    "the first file of the folder is stamped @@FIRST@@ (the reading began before that) and the text was put together at @@NOW@@ (both by command).")
print('text patched 10')
rep('part3.tmpl.md', "(before the fourth version: |Exc| ≤ 394).",
    "(before the fourth version: |Exc| ≤ 394); and, from the fourth version on, under the lists with a class of ten or twelve a signing that is bad at some d with a higher power of 5 than 5^i and at no power of 5 has |sum| 2 (class of ten), 2 or 12 (class of twelve).")
print('text patched 10b')
rep('part7.md', "for about half a minute I had three processes of mine running (three short trial runs, one after another, beside the two background runs), where the brief allows two.",
    "while three short trial runs (twelve seconds each by their argument, one after another: the files `trial-ten`, `trial-lp`, `trial-tpp`) ran beside two background runs, I had three processes of mine running, where the brief allows two.")
rep('part7.md', "only the planned families (`p17`, `p13`, `ten`, `p19`, `p1117`, `nm`) and the climbs from them have them.", "only the planned families (`p17`, `p13`, `ten`, `twelve`, `p19`, `p1117`, `nm`) and the climbs from them have them.")
rep('part7.md', "7^j·5^k with j a live level of 7 above the first (N22's L′), and 17^b·5^k with twenty-two equal signs.", "7^j·5^k with j a live level of 7 above the first (N22's L′); and U20's form 17^b·5^k occurs now with twenty-two equal signs as well.")
rep('part7.md', "`exc22.py` is the fourth.", "`exc22.py` is the fourth (`exc22.v4.py` is a copy of it).")
print('text patched 10c')
rep('part4.md', "- **R16a**: (O⁺), (★1), (★2): statements read in place (the lines of its part 1); proofs not read.",
    "- **R16a**: (O⁺) and (★1): statements read in place (the lines of its part 1); (★2) as U20's proofs use it (the derived signing; the single elements have one sign and are congruent modulo the cofactor; no subclass of two); proofs not read.")
rep('part4.md', "Not read: the proofs of Lemmas S22, F22, C22, of Remarks R16 and D; its tests.",
    "Not read: the proofs of Lemmas S22, F22, C22 (of the last, only the lines of its tables for the levels of 13, 17 and 19), of Remarks R16 and D; its tests.")
print('text patched 10d')
rep('part3.tmpl.md', "The largest |Exc| found by the climbs is the largest of their starts: the climbs found nothing of their own.",
    "The climbs met no |Exc| above the 40 of the named multiset (the largest |Exc| of every run is in the table; `checknums.py` asserts that 40 is the largest of all runs and that no run met a signing with three minimal divisors).")
print('text patched 10e')
