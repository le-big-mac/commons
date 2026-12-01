"""Plan for twenty-four elements: the last replacements in plan24.src.md (each old text must stand exactly once).
usage: edit_src.py"""
R = [
("and there that lemma is false: five elements of each class of six, in five classes modulo 25, with ten equal signs.",
 "and there the like of that lemma is false: five elements of each class of six, in five classes modulo 25, with ten equal signs."),
("The rest are 9714 or more below from below, and 8622 to 55582 above from above.",
 "The other open rows are 9714 or more below from below, and 8622 to 55582 above from above."),
("each recounted here exactly, with its pieces), `maketables.py`, `trees24.py`. \"Left\" is 501954 − E − 30928.]",
 "each recounted here exactly, with its pieces), `maketables.py`, `trees24.py`. \"Left\" is 501954 − E − 30928. The first line is the coordinator's multiset on Z_8505 with 3205812; the brief's record on Z_93555 has 7714 + 127104 + 30928 in that column, and the multiset of part 3.3 has 7714 + 127392 + 30928.]"),
("one of the six that N22's Lemma N22 (b) marks as attained; at twenty-two S was likewise the largest |N′| of twenty elements outside (4,4,4,4,4).",
 "one of the six that N22's Lemma N22 (b) marks as attained, and, given the 4614 for the multisets that are not heavy, the largest |N′| of twenty-two elements outside (6,4,4,4,4); at twenty-two S was likewise the largest |N′| of twenty elements outside (4,4,4,4,4)."),
("Nothing else moves: T, S, N′(B) and the sum over the tree depend only on the classes modulo 3^5, 5, 7, 11.",
 "Nothing else moves, by the count below: T, N′(B) at 5 and the sum over the tree are given by the classes modulo 3^5 and 5, and S and N′(B) came out as in the record."),
("Below the split level I found no such signing in my design (a class that holds one element of a class of six cannot be bad at 5^(i+1)). So I expect",
 "Below the split level I found no such signing in my design (a class that holds one element of a class of six cannot be bad at 5^(i+1)). A walk from the construction, for the class of twenty alone (`climb25.py`: the residues modulo 81 held, the residues modulo 25 changed at random with one class modulo 5 kept empty, a move kept if the number does not fall; two seeds of four minutes, 8410 multisets, each counted exactly over its 2^20 signings), met the values 31848, 31824, 31808 and 31776 and none above 31848: a small walk from one start, which bounds nothing. So I expect"),
("`full24.py` and `build25.py` (all 2^24 signings), `check25.py` (two primes, floating point), `maketables.py`.",
 "`full24.py` and `build25.py` (all 2^24 signings), `check25.py` (two primes, floating point), `climb25.py` (the walk of part 3.4, two runs of four minutes), `maketables.py` with `edit_src.py` (this file from `plan24.src.md`)."),
("W18's Lemma 10 and Theorem 11, R18a's Lemma H22 (a) and R1444's Lemma S64 are stated for (6,4,4,4,4); twenty-four has (6,6,4,4,4), and for it \"a sub-multiset that misses a class is 5-free\" is false (3.3).",
 "W18's Lemma 10 and Theorem 11, R18a's Lemma H22 (a) and R1444's Lemma S64 are stated for (6,4,4,4,4) (Lemma 10 for \"at most one class … more than four elements, and that one at most six\"); twenty-four has (6,6,4,4,4), and for it \"a sub-multiset that misses a class is 5-free\" is false (3.3)."),
("- No search at all: the count 3206110 is one construction and one variant.",
 "- No search but the walk of part 3.4 around my own construction: the count 3206110 is one construction and one variant."),
("- Slip: one edit of `lib24.py`",
 "- Times, by command: my first command ran at 14:47 UTC on 1 December 2026 (its own output); this file was put together at @@NOW@@ UTC (by `maketables.py`).\n- Slip: one edit of `lib24.py`"),
]
s = open('plan24.src.md').read()
for old, new in R:
    assert s.count(old) == 1, old[:60]
    s = s.replace(old, new)
open('plan24.src.md', 'w').write(s)
print('%d replacements made' % len(R))
