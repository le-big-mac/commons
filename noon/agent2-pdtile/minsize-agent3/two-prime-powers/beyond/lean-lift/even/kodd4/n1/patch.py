import sys
s = open('part3.md').read()
rep = [
 ("| 3, 5, 7, 11, 13, 17 | SYSA | `sysn_3_5_7_11_13_17.out` |", "| 3, 5, 7, 11, 13, 17 | 5,022 random | 1,610 | 0 (equal in 2,755) | 0 | 0 | `sysn_3_5_7_11_13_17.out` |"),
 ("| 5, 7, 11, 13, 17, 19 | SYSB | `sysn_5_7_11_13_17_19.out` |", "| 5, 7, 11, 13, 17, 19 | 4,969 random | 1,773 | 0 (equal in 2,899) | 0 | 0 | `sysn_5_7_11_13_17_19.out` |"),
 ("and have elements shared among up to five primes (the output line says how many)", "and have elements shared among up to five primes (six in the runs with six primes; the output line says how many)"),
 ("On {3, 5, 7, 11, 13} the smallest (K_fam − N)/W_non among the 21,930 was 0.999175 (edges 3–13 and 5–13).", "The smallest (K_fam − N)/W_non in the three random runs was 0.999175, 0.999173 and 0.999082 (the last at the single edge 5–13 on {5, …, 19}): in these samples the true deficit is almost all of W_non. In all: 38,491 systems with a shared element (28,500 on at most five primes, 9,991 on six), none above the family, none above either bound."),
 ("(33,000 systems and more)", "(the 38,491 systems)"),
 ("Tested signing by signing on 41,000 graphs and more, but only up to seven primes.", "Tested signing by signing on the 42,460 graphs of the table (the random ones with repetitions), but only up to seven primes."),
 ("tested on 1.4 million cases.", "tested on 1,425,162 cases."),
 ("(N = W_ind exactly: K_fam − N = 1039/2^25 = W_non − 2^(−25), `kodd3/u`'s table and my `sysall.py`), while the family restricted to the same independent sets loses 2^(−25) ({13} against {3, 5, 11}); the gain is real and has to be paid by W_non.", "(N = W_ind exactly: K_fam − N = 1039/2^25 = W_non − 2^(−25); `kodd3/u`'s table has this value, and my `ex313.py` finds it again), while the family restricted to the same independent sets loses 2^(−26) ({13} against {3, 5, 11}, and {3} against {5, 11, 13}; `ex313.out`); the gain is real and has to be paid by W_non."),
 ("`order_bad.py`, `order4.py` and their outputs;", "`order_bad.py`, `order4.py`, `ex313.py` and their outputs; `patch.py` (the last replacements in `part3.md`);"),
]
for a, b in rep:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open('part3.md', 'w').write(s)
p = open('part1.md').read()
a = "the observed constant is ten times smaller than the proved one (0.0539 against 0.5351)"
assert p.count(a) == 1
p = p.replace(a, "the observed constant is ten times smaller than the proved one (0.0538 against 0.5351)")
open('part1.md', 'w').write(p)
print("patched")
