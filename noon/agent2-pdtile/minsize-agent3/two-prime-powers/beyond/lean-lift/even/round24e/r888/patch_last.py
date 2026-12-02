"""Role R888.  The last replacements in the parts of the text (run through the wrapper, with no job running)."""
D = '/home/agent3/lean/lift-check/even/round24e/r888/'
p = open(D + 'part4.md').read()
old = "- Slips of process: none that I know of beyond the stopped run above; one process at a time; no run above ten minutes."
new = "- Slips of process. (1) My one-off edits (string replacements in the parts of this text and in programs of mine, and one helper that printed the residues of the map's multiset) were run with the interpreter directly and not through the wrapper, until I noticed it late in the sitting; many of them ran while a search of mine was running in the background, so that for fractions of a second two processes of mine ran at once. They count nothing and hold no memory to speak of, but the brief asks for the wrapper and for one process at a time for these too. After I noticed it, every run went through the wrapper and nothing was run beside a job (`patch_last.py` is the first of these). (2) The stopped run of `srchs.py` above. Every counting program went through the wrapper, one at a time; no run was above ten minutes."
assert old in p; p = p.replace(old, new); open(D + 'part4.md', 'w').write(p)
s = open(D + 'part1.md').read()
old = "(the three lists in their 35 orders of the classes; R886 counts 365 vectors k_X)"
new = "(the three lists in their 35 orders of the classes; with one order for each list there are the 365 vectors k_X of R886's statement: `cnt365.py`)"
assert old in s; s = s.replace(old, new); open(D + 'part1.md', 'w').write(s)
s = open(D + 'part3.md').read()
old = "All programs are in my folder; every run went through the wrapper (2 GB, one thread), one process at a time;"
new = "All programs are in my folder; every counting run went through the wrapper (2 GB, one thread), one at a time (my one-off edits of files did not until late: part 7);"
assert old in s; s = s.replace(old, new); open(D + 'part3.md', 'w').write(s)
s = open(D + 'part3-short.md').read()
old = "Every run through the wrapper, one process at a time."
new = "Every counting run through the wrapper, one at a time (my one-off edits of files not until late: part 7)."
assert old in s; s = s.replace(old, new); open(D + 'part3-short.md', 'w').write(s)
print('patch_last: done')
s = open(D + 'part3.md').read()
old = "(10,4,4,4,2) with a second level of 5). The lines of the pieces:"
new = "(10,4,4,4,2) with a second level of 5; two multisets on Z_21 without a level of 5, so without a large union, and with S′ > 0 from the prime 7: every class (2,1,1,1,1,1,1) at 7, and pairs with (4,4,4,4,4,2,2) at 7 and two unions (4,2^6), which has the 8 signings at 21 of the map's multiset and of D0 (asserted)). The lines of the pieces:"
assert old in s; s = s.replace(old, new); open(D + 'part3.md', 'w').write(s)
p = open(D + 'part4.md').read()
old = "a bound for S′ below 13824 when no union is large (in the multisets of the row that I counted, a union that is not large has at most @@NOTLARGE@@ signings in N′);"
new = "a bound for S′ below 13824 when no union is large: the 13824 is crude there (the part of S′ at 3^(j_0)·5^i is empty unless a union is large, since a difference δ ≠ 0 on all five classes needs a union with five even sizes of at least two, which is a large list; in the multisets of the row that I counted, a union that is not large has at most @@NOTLARGE@@ signings in N′, and the largest |S′| without a large union is @@SNOLARGE@@);"
assert old in p; p = p.replace(old, new); open(D + 'part4.md', 'w').write(p)
s = open(D + 'part3.md').read()
old = "@@GREP:largest S' met without:srchs2-13.out@@\n"
new = old + "\nWithout a large union the walks find next to nothing: the part of S′ at 3^(j_0)·5^i is empty then, and what is left is small (the multisets M10 and M11 of (2) have some). So (4′) says only that the bound of Lemma S888 (b) is far from what occurs; it is no test that could break it.\n"
assert old in s; s = s.replace(old, new); open(D + 'part3.md', 'w').write(s)
a = open(D + 'assemble.py').read()
old = "vals['NOTLARGE'] = nl; assert nl <= 96\n"
new = old + '''snl = 0
for name in ('built888.out', 'd11.out', 'srchs-7-first.out', 'srchs-11.out', 'srchs2-13.out'):
    L = rd(name).splitlines()
    for i, l in enumerate(L):
        mm = re.search(r"E 396162, S' (\\d+) \\(T_1", l)
        if mm:
            un = [x for x in L[i:i + 4] if 'unions A_12' in x]; assert len(un) == 1
            if 'large lists [None, None, None]' in un[0]: snl = max(snl, int(mm.group(1)))
vals['SNOLARGE'] = snl
'''
assert old in a; a = a.replace(old, new); open(D + 'assemble.py', 'w').write(a)
print('patch_last: second part done')
s = open(D + 'part3-short.md').read()
old = "4′. *The same without a large union, against Lemma S888 (b)* (`srchs2.py`; a move that makes a union large is refused):"
new = "4′. *The same without a large union, against Lemma S888 (b)* (`srchs2.py`; a move that makes a union large is refused; the walks find next to nothing, since the part of S′ at 3^(j_0)·5^i is empty without a large union: this shows only that the bound of (b) is far from what occurs, and is no test that could break it; the built multisets M10 and M11 have S′ > 0 without a large union):"
assert old in s; s = s.replace(old, new); open(D + 'part3-short.md', 'w').write(s)
print('patch_last: third part done')
s = open(D + 'part1.md').read()
old = "their number S5(k) is at most"
new = "their number S5(k) is 0 unless one of the three unions is large at level i, and it is at most"
assert old in s; s = s.replace(old, new); open(D + 'part1.md', 'w').write(s)
p = open(D + 'part2.md').read()
old = "`s5max.py` forms the number by going through (δ, δ′), the classes and the sum on X_1,"
new = "If δ ≠ 0: δ has the parity of every size k_1(c) + k_2(c) of A_12, and five odd sizes do not add up to sixteen, so δ is even; |δ| ≥ 2 needs at least two elements of A_12 in every class, |δ| ≥ 4 at least four (twenty elements); so δ = ±2 and the sizes of A_12 are five even numbers, at least 2, of sum 16: a large list, and A_12 is large at level i. Likewise δ′ ≠ 0 makes A_13 large. So S5(k) = 0 unless a union is large. `s5max.py` forms the number by going through (δ, δ′), the classes and the sum on X_1,"
assert old in p; p = p.replace(old, new); open(D + 'part2.md', 'w').write(p)
ps = open(D + 'part2-short.md').read()
old = "`s5max.py` counts these for every way k of every heavy list;"
new = "A difference δ ≠ 0 is even (five odd sizes do not add up to sixteen) and needs two elements of A_12 in every class, four if |δ| = 4 (twenty elements): so A_12 has a large list; hence S5(k) = 0 unless a union is large. `s5max.py` counts these for every way k of every heavy list;"
assert old in ps; ps = ps.replace(old, new); open(D + 'part2-short.md', 'w').write(ps)
print('patch_last: fourth part done')
