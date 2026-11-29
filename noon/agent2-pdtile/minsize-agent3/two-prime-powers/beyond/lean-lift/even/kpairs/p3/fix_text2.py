s = open('part1.md').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:60])
    s = s.replace(old, new)
rep("K_even < 1.188039 given the texts (before: 1.191097); K_even ≤ 1 + max(s + 0.172904, the row (6, 10)) for K′ ≤ 1 + s (29 November 2026, a fresh instance, role P3)",
    "K_even < 1.188039 given the texts (before: 1.191097); and 1.182904, 1.181804, 1.181238 if K′ ≤ 1 + s with s = 0.0100, 0.0089, 0.008334 (29 November 2026, a fresh instance, role P3)")
rep("| s | κ | **K_even <** | κ_3 | binding | the row (2, 2): s + 1/8 + T3S + κ_3/4 | the largest other row |",
    "| s | κ | **K_even <** | κ_3 | binding | the row (2, 2): s + 1/8 + T3S + κ_3/4 | the largest other row: min(R(κ), P) at this κ |")
open('part1.md', 'w').write(s)
