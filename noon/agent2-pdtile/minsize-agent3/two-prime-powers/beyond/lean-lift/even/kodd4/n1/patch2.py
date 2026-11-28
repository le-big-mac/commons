s = open('part3.md').read()
rep = [
 ("| 5, 7, 11, 13, 17, 19 | 4,969 random | 1,773 | 0 (equal in 2,899) | 0 | 0 | `sysn_5_7_11_13_17_19.out` |",
  "| 5, 7, 11, 13, 17, 19 | 4,969 random | 1,773 | 0 (equal in 2,899) | 0 | 0 | `sysn_5_7_11_13_17_19.out` |\n| 3, 5, 29, 31 (3 + 31 = 5 + 29) | 19,115 random | 54 | 0 (equal in 15,110) | 0 | 0 | `sysn_3_5_29_31.out` |\n| 3, 5, 7, 19, 23 (3 + 23 = 7 + 19) | 4,808 random | 360 | 0 (equal in 3,904) | 0 | 0 | `sysn_3_5_7_19_23.out` |\n| 5, 7, 11, 23 (5 + 7 + 11 = 23) | 21,377 random | 63 | 0 (equal in 16,670) | 0 | 0 | `sysn_5_7_11_23.out` |"),
 ("The smallest (K_fam − N)/W_non in the three random runs was 0.999175, 0.999173 and 0.999082 (the last at the single edge 5–13 on {5, …, 19}): in these samples the true deficit is almost all of W_non. In all: 38,491 systems with a shared element (28,500 on at most five primes, 9,991 on six), none above the family, none above either bound.",
  "The smallest (K_fam − N)/W_non in the six random runs was 0.999175, 0.999173, 0.999082 (at the single edge 5–13 on {5, …, 19}), 1.000000, 0.999999 and 1.000000 (as printed, six decimals): in these samples the true deficit is almost all of W_non. In all: 83,791 systems with a shared element (73,800 on at most five primes, 9,991 on six; the random ones with repetitions), none above the family, none above either bound."),
 ("(the 38,491 systems)", "(the 83,791 systems)"),
 ("No system with a prime above 19 was evaluated (N exactly needs the full law; six primes take a second each);", "No system with more than six primes was evaluated, and with primes above 19 only the sets {3, 5, 29, 31}, {3, 5, 7, 19, 23}, {5, 7, 11, 23} (N exactly needs the full law);"),
 ("`patch.py` (the last replacements in `part3.md`);", "`patch.py`, `patch2.py` (the last replacements in `part3.md`);"),
]
for a, b in rep:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open('part3.md', 'w').write(s)
print("patched")
