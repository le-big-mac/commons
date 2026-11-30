s = open('r2.md').read()
reps = [("its five classes have at least two elements each, so two of them, K_a and K_b, have at most 18 − 6 = 12 elements together, and ζ",
         "its five classes have at least two elements each, so any two of them, K_a and K_b, have at most 18 − 6 = 12 elements together, and ζ"),
        ("Hence, if |M| ≥ 2, some e ∈ M has largest prime 11 or 13 (a member with the prime 11 or 13 has it as largest prime or has 13 above it); e has its top levels live",
         "Hence, if |M| ≥ 2, some e ∈ M has the prime 11 or 13, and then its largest prime is 11 or 13; e has its top levels live")]
for old, new in reps:
    assert s.count(old) == 1, old[:40]
    s = s.replace(old, new)
open('r2.md', 'w').write(s)
print('replaced', len(reps))
