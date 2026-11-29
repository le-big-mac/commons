"""Reader: do the records have the words that the report quotes?  (white space normalised)"""
import os, re
H = os.path.expanduser
E = H('~/lean/lift-check/even/fifteen/')
def norm(s): return re.sub(r'\s+', ' ', s)
Q = [
 ('t14/result.final.md', "the one-line proof that a signing bad at a power of 3 has a sum divisible by 3 (Lemma 9 (a)), which Lemma 11s repeats for eleven elements"),
 ('t14/result.final.md', "(γ), (G), (H) as it states them; Lemma X with (C), (D)"),
 ('t14/result.final.md', "the 450 and the product 168 for (6,6,2)"),
 ('t14/result.final.md', "need the common divisor to be followed"),
 ('t14/result.final.md', "Lemma S6 does that"),
 ('t14/result.final.md', "the 24 splits, the start 2·210 + 4·40 = 580 of the row (10,2,2), the 450 and the product 168 for (6,6,2)"),
 ('t14/result.final.md', "(The text as returned said \"in four places\"; the fifth is the third referee's change 4.)"),
 ('t14/result.final.md', "In lists of running processes I saw the names of three processes of the other role"),
 ('t14/result.final.md', "moves: one element, or a pair of equal elements together"),
 ('t14/result.final.md', "Let B, a multiset of fourteen elements on Z_n, n odd, have 4046 bad signings"),
 ('t14/result.final.md', "So a multiset of fourteen elements on an odd modulus that 945 does not divide has at most 4044"),
 ('t14/result.final.md', "T12's part 3 already prints"),
 ('t14/srch-rand-a.out', "387 s: record 4044 on Z_135"),
 ('t14/srch-rand-b.out', "564 s: record 4044 on Z_135"),
 ('t14/srch-pairs.out', "53 s: record 4044 on Z_135"),
 ('t14/srch2-pairs-big.out', "RECORD: 4038"),
 ('../fourteen/climb14-seed11.out', "179851"),
 ('report-t15-last-changes.md', "taken in my own words, since no Old → New was given"),
 ('report-t15-last-changes.md', "16551 multisets"),
 ('report-t15-last-changes.md', "All seven were made word for word"),
 ('report-referee-t15c.md', "That is the number a text on seventeen elements would need."),
 ('report-referee-t15b.md', "I could not reach an exhaustive run on any modulus with two primes."),
 ('report-referee-t14b.md', "the statement drawn from the proof of T12's Lemma N12. Of that last one I checked the use, and I read T12's proof of Lemma N12 once for it."),
 ('report-referee-t14b-2.md', "slightly more about my look than I did"),
 ('report-referee-t14c.md', "stayed far below their numbers"),
 ('report-referee-t14c.md', "the check is the reading on paper, the pair tests and the test of (C), (D)"),
 ('report-referee-t14c.md', "N1: the statements used differ by one added sentence about names."),
 ('report-referee-t15a.md', "Work was split three ways"),
 ('report-referee-t14c.md', "Two copies worked."),
 ('t15/result.final.md', "(and, by its account, section 25's Theorem 1 (c))"),
 ('t15/result.final.md', "Five rows are exact, each attained"),
 ('t15/result.final.md', "the 32 and the 2 are excluded by the heavy structure of 5 or cost more than they bring, and the 20 at 7 come on top of the 252"),
 ('t15/result.final.md', "the list of structures of 7 is made by program"),
 ('t15/result.final.md', "The tests are random, not exhaustive"),
 ('t15/result.final.md', "I read no proof of T12's"),
 (H('~/pq2/rule/beyond-up-sets.md'), "RF and RG read the differences of its last replacements"),
 (H('~/pq2/rule/beyond-up-sets.md'), "its last replacements were read as made by neither of its own referees"),
 (H('~/door/README.md'), "From fourteen marks on it is still not proved for any given even number.]"),
 ('brief-fifteen-COMMON.md', "Each is known between two ends"),
 ('expect-lifts.md', "Written a minute after the run"),
 ('t14/result.final.md', "the second a short one"),
 ('t15/result.final.md', "the second, a short one"),
]
for f, q in Q:
    p = f if f.startswith('/') else E + f
    try:
        s = norm(open(p, encoding='utf-8').read())
        print(s.count(norm(q)), os.path.basename(p), '|', q[:80])
    except Exception as e:
        print('ERR', f, e)
