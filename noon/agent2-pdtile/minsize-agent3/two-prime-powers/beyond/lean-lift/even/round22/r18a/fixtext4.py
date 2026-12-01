"""one-off: the sentence of part 3 on the record's family, with its numbers read from the two runs; part 0 with the class modulo 7"""
import re
def fam(f):
    txt = open(f).read()
    n = int(re.search(r'done (\d+) multisets', txt).group(1))
    vals = re.findall(r'^\d+ \w+ total=\d+ out0=(\d+)', txt, flags=re.M)
    return n, vals
n5, v5 = fam('fam-w5-1.out'); n3, v3 = fam('fam-w3a-1.out')
assert len(v5) == n5 and set(v5) == {'131498'}, (n5, set(v5))
assert len(v3) == n3 and set(v3) == {'131370'}, (n3, set(v3))
s = open('r3head.md').read()
a = s.index('In the family "the record\'s tree'); b = s.index('**What each program ASSERTS')
new = ('In the family "the record\'s tree, P ∪ P′ a class of four modulo 5 AND modulo 7, the other pairs dealt at random, (2^11) modulo 11" '
       '(`fam-w5-1`) every one of the %d multisets counted has 131498; with the pairs dealt at random modulo 7 (`fam-w3a-1`) every one of the %d multisets counted has 131370 = 131498 − 128 '
       '(Remark R22″: P ∪ P′ must fill a class of four modulo the power of 7 as well).\n\n' % (n5, n3))
s = s[:a] + new + s[b:]
open('r3head.md', 'w').write(s)
t = open('r0.md').read()
old = "and only by multisets that are one full group (6,4,4,4,4) at a level of 5 whose two pairs fill one of its classes of four; such a multiset lives on a modulus that is a multiple of 93555 (Theorem R22, Remark R22″).**"
new = "and only by multisets that are one full group (6,4,4,4,4) at a level of 5 whose two pairs fill one of its classes of four (Theorem R22); such a multiset is also one full group (4,4,4,4,2,2,2) at a level of 7 with the two pairs filling a class of four there, its class of eighteen has 3-split (6,6,6) with three different split levels, and its modulus is a multiple of 93555 (Remark R22″, necessary conditions, written last).**"
assert t.count(old) == 1
open('r0.md', 'w').write(t.replace(old, new))
print('part 3 sentence: %d and %d multisets; part 0 fixed' % (n5, n3))

r = open('r6.md').read()
old = "8. **Remark R22″**: written last; no program asserts it; the families of part 3 agree with it (every multiset met with 131498 is in case (α) with these structures)."
new = "8. **Remark R22″**: written last; no program asserts it. Its clause on the class of four modulo the power of 7 was added after a run had shown 131370 for the record's tree with the pairs dealt at random modulo 7; the two runs named in part 3 agree with it, and they are all the evidence beside the proof."
assert r.count(old) == 1
open('r6.md', 'w').write(r.replace(old, new))
print('part 6 fixed')

t = open('r2b.md').read()
old = "so H lies in the class K of six of G, with sizes"
new = "so H lies in the class K of six of G (for (4,4,4,4,4) there is no such H), with sizes"
assert t.count(old) == 1
open('r2b.md', 'w').write(t.replace(old, new))

r = open('r7.md').read()
old = "(2) A few helper programs of under a second (inline edits of files, the arithmetic check `tab18.py` once) ran while two runs were going."
new = "(2) A few helper programs of under a second each (inline edits of files; the arithmetic check `tab18.py`, three times) ran while two runs were going."
assert r.count(old) == 1; r = r.replace(old, new)
r = r.rstrip() + " (6) My first trial of the record's family (four multisets, each with 836930) was printed to the screen and not kept; the run kept for it is `fam-w5-1`.\n"
open('r7.md', 'w').write(r)
print('part 7 fixed')

r = open('r6.md').read()
old = "Its step (a) rests on three things that I did not prove: the clause of N22's Lemma C22 (5) on two levels (3552; N22's part 6 says of its own list \"a missed case … would matter\"), T18's Tool 1 for twenty-two elements, and the enumeration of `tool1.py` (197 structures; no signing is counted there)."
new = "Its step (a) rests on three things that are not mine: the clause of N22's Lemma C22 (5) on two levels (3552; I read its proof once, after Lemma NH was written; N22's part 6 says of that list \"a missed case … would matter\"), T18's Tool 1 for twenty-two elements, and the list of the structures of one level with their numbers (N22's, made again by `tool1.py`: 197 structures; no signing is counted there)."
assert r.count(old) == 1; r = r.replace(old, new)
old = "Remark M says what falls without them: (iii) and (iv) for a class of eighteen of 3-split (14,2,2), not (ii)."
new = "Remark M says what falls without each: without Fact Z14 the cases (α), (iii) and (iv) for a class of eighteen of 3-split (14,2,2); without Lemma U16 the cases (iii) and (iv) for it."
assert r.count(old) == 1; r = r.replace(old, new)
open('r6.md', 'w').write(r)
print('part 6 fixed (2)')

t = open('r5.md').read()
old = "(R16a, R16b, R1064 and R14a have the words, for sixteen and eighteen)"
new = "(the words occur in R16a, R16b and R14a, for sixteen and eighteen elements, and in R1064, where I did not look at their place)"
assert t.count(old) == 1
open('r5.md', 'w').write(t.replace(old, new))
print('part 5 fixed')

t = open('r0.md').read()
old = "*What it is given* (part 4 says what I read):"
new = "*To be held against the other texts of this round, which I did not see:* Lemma Z18 against the role W18; Lemma U20 (the 120, and Exc under the heavy lists of twenty) and Lemma NH (the 7498) against the role U20; Theorem R22 (ii) against the role R18b. Where they state a number for the same set, the smaller proved number may replace mine; Remark M says what each case of the theorem needs.\n\n*What it is given* (part 4 says what I read):"
assert t.count(old) == 1
open('r0.md', 'w').write(t.replace(old, new))
print('part 0 fixed (2)')

t = open('r5.md').read()
old = "- **Lemma H22**: R16a's Lemma H20 one size up; the five cases and the numbers 1156, 258, 256, 280 are mine;"
new = "- **Lemma H22**: R16a's Lemma H20 one size up; a case list by the place of the two pairs is also the form of R16b's Lemma S20 (a), (b) at twenty (its statement read after my lemma was written; its proof not), and \"one-to-one on the signings with τ ≠ 0\", which case (β) uses, stands in R16b's Proposition 1; the five cases for (6,4,4,4,4) and the numbers 1156, 258, 256, 280 are mine;"
assert t.count(old) == 1
open('r5.md', 'w').write(t.replace(old, new))
u = open('r4.md').read()
old = "- Not opened: R16b, R1244, R1064, R884, R866 (but for one search for the words \"divides all the others\"),"
new = "- **R16b**: the statements of its Proposition 1 and Lemma S20 (0), (a), (b), read late, for part 5; nothing of it is used. Not opened: R1244, R1064, R884, R866 (but for one search for the words \"divides all the others\"),"
assert u.count(old) == 1
open('r4.md', 'w').write(u.replace(old, new))
v = open('r7.md').read()
old = "- **Not read:** the second text on the row at twenty (R16b), the texts R1244, R1064, R884, R866,"
new = "- **Not read:** the second text on the row at twenty (R16b) beyond three statements, the texts R1244, R1064, R884, R866,"
assert v.count(old) == 1
open('r7.md', 'w').write(v.replace(old, new))
print('parts 4, 5, 7 fixed (R16b)')

u = open('r4.md').read()
old = "- **T18**: statements read of Fact E, Lemma K6,"
new = "- **T18**: statements read of Tool 1, Fact E, Lemma K6,"
assert u.count(old) == 1; u = u.replace(old, new)
old = "T16 not opened beyond two lines met by a search (Lemma P86, Remark P86′)."
new = "T16 not opened beyond lines met by searches (the head of Lemma N16; Lemma P86, Remark P86′)."
assert u.count(old) == 1; u = u.replace(old, new)
open('r4.md', 'w').write(u)
print('part 4 fixed')

s = open('r1b.md').read()
old = "For (14,2,2) every case needs Fact Z14 (with T18's 2456 in the place of 4·580, case (α) would read 6006 + 8 + 2456 = 8470 and the excess elsewhere would be 166 or 302); given it, (ii) stands"
new = "For (14,2,2) case (α) needs Fact Z14 (with T18's 2456 in the place of 4·580 it would read 6006 + 8 + 2456 = 8470), and so do (iii) and (iv) (the excess would be 166 with Lemma U16 and 302 without it); given Fact Z14, (ii) stands"
assert s.count(old) == 1
open('r1b.md', 'w').write(s.replace(old, new))
print('Remark M fixed')

s = open('r3head.md').read()
old = "| 128 met; the two built multisets have 4 and more signings of the proof's case k = i |"
new = "| 128 met in the random deals; each of the two built multisets has 6 signings of the proof's case k = i (the bounds there: 10 and 12) |"
assert s.count(old) == 1; s = s.replace(old, new)
old = "| 8432 MET; 8328 of 8330 met for (10,4,4) |"
new = "| 8432 MET for (6,6,6); 8304 MET for (8,6,4); 8328 of 8330 for (10,4,4); 8302 of 8334 for (14,2,2) |"
assert s.count(old) == 1; s = s.replace(old, new)
old = "| 8412, 8462, 8498, 8482, 8528 not met; the largest |Z(C)| by 3-split is in the block below |"
new = "| 8412, 8462, 8498, 8482, 8528 not met; the largest |Z(C)| met: 8430 for (14,2,2), 8458 for (10,4,4), 8424 for (8,6,4) (the named multisets, `named18.out`), 8448 for (6,6,6) (the block below) |"
assert s.count(old) == 1; s = s.replace(old, new)
open('r3head.md', 'w').write(s)
# these numbers are held against the outputs
import re, glob
z = open('named18.out').read()
assert '|Z(C)| = 8430 (Lemma Z18: 8462)' in z and '|Z(C)| = 8458 (Lemma Z18: 8498)' in z and '|Z(C)| = 8424 (Lemma Z18: 8482)' in z
def mxkey(pattern, key):
    best = None
    for f in glob.glob(pattern):
        for ln in open(f):
            m = re.match(r'\s+max ' + re.escape(key) + r' (-?\d+)$', ln)
            if m: best = max(best or -10 ** 9, int(m.group(1)))
    return best
assert mxkey('z18-*.out', "((6, 6, 6), 'alpha')") == 8432 and mxkey('z18-*.out', "((8, 6, 4), 'alpha')") == 8304
assert mxkey('z18-*.out', "((10, 4, 4), 'alpha')") == 8328 and mxkey('z18-*.out', "((14, 2, 2), 'alpha')") == 8302
assert mxkey('fam-*.out', "('Z', (6, 6, 6))") == 8448 and mxkey('z18-*.out', 'Z14') == 580
assert mxkey('fam-*.out', "('beta', 'S')") == 1154 and mxkey('fam-*.out', "('alpha', 'S')") == 2048 and mxkey('fam-*.out', "('alpha', 'trade')") == 2048
assert mxkey('fam-*.out', "('alpha', 'out0')") == 131498 and mxkey('nh22-*.out', "('not heavy', 'Np')") == 4614
assert mxkey('u20-[0-9]*.out', "('Np', (5, 4, 4, 4, 3))") == 128 and mxkey('u20-[0-9]*.out', "('Np', (6, 4, 4, 3, 3))") == 128
v = open('v20named.out').read()
assert v.count('bad at 35 and not at 5, 7, 1: 6 ') == 2
dbl = [f for f in glob.glob('*.out') if 'eta_max_mult=2' in open(f).read()]
exc22 = max(mxkey('fam-*.out', "('%s', '%s')" % (t, k)) or 0 for t in ('alpha', 'beta', 'beta1', 'gamma', 'delta', 'notheavy') for k in ('ExcA', 'ExcA2'))
print('table of part 3 fixed and held against the outputs; runs with two signings of S for one eta:', dbl, '; largest |Exc| in the (6,4,4,4,4) and not-heavy families:', exc22)

s = open('r1b.md').read()
old = "Lemma I22; Lemma U20 (c); Fact E20⁺; Lemma N20h; T18's Lemma 666"
new = "Proposition 1; Lemma I22; Lemma U20 (c); Fact E20 (ii), Fact E20⁺, Remark E20′; Lemma N20h; T18's Lemma 666"
assert s.count(old) == 1
open('r1b.md', 'w').write(s.replace(old, new))
print('Given of Remark R22\'\' fixed')

s = open('r3head.md').read()
old = "Both ASSERT these numbers."
new = "`rec22.py` ASSERTS the sum with its five numbers, the cover, that the four sets are disjoint and X_W = |Z(C)| = 8432, and prints the rest (`rec22.out`); `float22.py` ASSERTS the sum, its five numbers and X_W = 8432."
assert s.count(old) == 1
open('r3head.md', 'w').write(s.replace(old, new))
print('record paragraph fixed')

s = open('r1a.md').read()
old = "**10. Lemma H22 (the trade under (6,4,4,4,4)).** *Given: (F1), Proposition 1, Lemma I22,"
new = "**10. Lemma H22 (the trade under (6,4,4,4,4)).** *Given: (F1), Lemma T, Proposition 1, Lemma I22,"
assert s.count(old) == 1
open('r1a.md', 'w').write(s.replace(old, new))
print('Given of Lemma H22 fixed')

s = open('r3tail.md').read()
old = "the 120 of Lemma U20 (b) (the largest |Exc(A)| met is 8, on R16a's A_X with two elements more; no multiset of twenty-two elements of mine has a signing of Exc(A) at all, so \"at most two-to-one\" was never used with two);"
new = "the 120 of Lemma U20 (b): signings without a least divisor are rare, the largest |Exc(A)| met is 8 (R16a's A_X with two elements more) and 2 around R16a's multiset of its Remark U20, and no multiset of twenty-two elements of mine has a signing of Exc(A) or Exc(A′) at all, so \"at most two-to-one\" was never met with two (beside my runs: R16a's Remark X (c), its first referee's exhaustive list for twenty elements on two coprime divisors with at most two primes each, has only pairs with 91 or 77 in them, as Lemma U20 (b) says);"
assert s.count(old) == 1
open('r3tail.md', 'w').write(s.replace(old, new))
print('part 3 tail fixed')

t = open('r2b.md').read()
old = "so E(A) has 128 signings outside it; by Fact E20 (ii) these are signings bad at 7^l, with seven equal sums s = ±2 on the classes of A and sum ±14."
new = "so E(A) has 128 signings outside it, hence exactly 128, and they are of the kind 7 (Fact E20 (ii): the kinds 11 and 13 have at most 26 signings together and exclude the kind 7): signings bad at 7^l, with seven equal sums s = ±2 on the classes of A and sum ±14."
assert t.count(old) == 1; t = t.replace(old, new)
old = "(The runs agree: the multisets of part 3 in case (α) whose pairs do not fill a class of four modulo 7 have 131370, 128 less.)"
new = "(The runs agree: in `fam-w3a-1` the pairs are dealt at random modulo 7 and each multiset has 131370, 128 less; in `fam-w5-1` P ∪ P′ is a class of four modulo 7 and each multiset has 131498.)"
assert t.count(old) == 1; t = t.replace(old, new)
open('r2b.md', 'w').write(t)
print('proof of Remark R22\'\' fixed')

s = open('r3head.md').read()
old = "at most 8 (16) | `z18.py` (second wave) | yes | - |"
new = "at most 8 (16) | `z18.py` (second wave) | yes | 8 MET for sixteen elements; no signing of N′(U) met for fourteen elements or fewer |"
assert s.count(old) == 1
open('r3head.md', 'w').write(s.replace(old, new))
assert mxkey('z18-*.out', '("L5 N\'(U) largest", 16)') == 8 and mxkey('z18-*.out', '("L5 N\'(U) largest", 14)') == 0 and mxkey('z18-*.out', '("L5 N\'(U) largest", 12)') == 0
print('row L5 fixed and held against the outputs')

s = open('r3tail.md').read()
old = "the number 96 of Lemma Z18 for (6,6,6) (the largest excess over 8432 that I met is 8, with (4,4,4,4,2) at 5);"
new = "the number 96 of Lemma Z18 for (6,6,6) (the largest excess over 8432 that I met is 16: |Z(C)| = 8448, in the families of the heavy lists (6,6,4,4,2) and (8,4,4,4,2));"
assert s.count(old) == 1
open('r3tail.md', 'w').write(s.replace(old, new))
assert mxkey('fam-*.out', "('Z', (6, 6, 6))") == 8448 and mxkey('fam-*.out', "('heavy66442', 'XW')") == 8448 and mxkey('fam-*.out', "('heavy84442', 'XW')") >= 8448
print('excess sentence fixed')

s = open('r3tail.md').read()
a = s.index('**The counting done first**'); b = s.index('**Not probed, or probed from far below:**')
new = ("**The counting done first** (the brief's twenty minutes: a first trial of four multisets, not kept, and the four runs `famA1`, `famA2`, `famB1`, `famB2` on Z_8505 = Z_(3^5·5·7)): "
       "the record's tree and random trees of the class of eighteen, with the residues dealt again under (6,4,4,4,4) and (4,4,4,4,2,2,2). What it showed, and what the proofs then had to say: "
       "with P ∪ P′ a class of four modulo 5 and modulo 7 the count is the record's, piece by piece; with both pairs in the class of six the class of eighteen can have X_W = 8440 = 8432 + 8 "
       "(it then has (4,4,4,4,2) at 5 and the pieces 7184 + 1248 + 8), and S falls to 1026 or 1154 = 1026 + 128, so that the count is 130634 at best "
       "(the block, case `beta`; the planner's 836036 = 705432 + 130604 is of this kind); with the pairs inside two different classes S is small (its largest values met by case are in the block). "
       "Every trade that I met loses.\n\n")
s = s[:a] + new + s[b:]
open('r3tail.md', 'w').write(s)
assert mxkey('fam-*.out', "('beta', 'out0')") == 130634 and mxkey('fam-*.out', "('beta', 'XW')") == 8440 and 705432 + 130604 == 836036
print('paragraph on the first counting fixed')
