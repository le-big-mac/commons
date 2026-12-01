"""Role K23, after the referee's report.  The arithmetic of what was added: every identity is asserted."""
ids = [
 ('the referee\'s middle bound', 942240 + 3774 + 944 + 76 + 20, 947054),
 ('without (v)', 942240 + 3684 + 994 + 2 + 76 + 20 + 2, 947018),
 ('T23\'s middle bound', 942240 + 3774 + (944 + 2) + 76 + 20, 947056),
 ('mine as returned', 942240 + max(3684 + 994, 3774 + 944) + 76 + 20 + 2 + 2, 947058),
 ('the union in Proposition 4', (3774 + 944, 3684 + 994 + 2 + 2), (4718, 4682)),
 ('O23\'s (O2) with N22\'s number', 904946 + 8206, 913152), ('O23\'s (O2) with its own lemma', 904946 + 23504, 928450),
 ('(X1\'): the count of elements', (13 + 2 * 10, 25 - 17, 23 - 13), (33, 8, 10)),
 ('all 32 numbers of Proposition 4 are above 936492', min(942240 + 3774 * x11 + 994 * x13 + 76 * x17 + 20 * x19 + 2 * x23 - 4 * x11 * x13 - 2 * x11 * x23 for x11 in (0, 1) for x13 in (0, 1) for x17 in (0, 1) for x19 in (0, 1) for x23 in (0, 1)) > 936492, True),
 ('947094 above 936492', 947094 > 936492, True),
]
for name, got, want in ids: assert got == want, (name, got, want)
print('%d groups of identities asserted' % len(ids))
