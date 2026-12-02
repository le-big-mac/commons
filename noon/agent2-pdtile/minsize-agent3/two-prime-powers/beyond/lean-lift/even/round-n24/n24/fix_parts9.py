"""one-off (after the builds of built24d.py and built24e.py): part1.md and part0.md say which of the numbers of the kinds are attained"""
def rep(name, pairs):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70], s.count(old)); s = s.replace(old, new)
    open(name, 'w').write(s)
rep('part1.md', [
 ("- (11) |N_11(B) \\ F_0(B)| ≤ 1202 (crude). (13) |N_13(B)| ≤ 330. (17) |N_17(B)| ≤ 26. (19) |N_19(B)| ≤ 8. (23) N_23(B) = ∅.",
  "- (11) |N_11(B) \\ F_0(B)| ≤ 1202 (crude; @@K:K11:N11@@ is met). (13) |N_13(B)| ≤ 330 (@@K:K13:N13@@ is met). (17) |N_17(B)| ≤ 26, attained. (19) |N_19(B)| ≤ 8, attained. (23) N_23(B) = ∅. (The counts: part 3 (2).)"),
 ("- So |A(B)| ≤ 1680 + 252 + 76 + 6 + 2 = **2016** unless B is one of the four full groups of (A7).",
  "- (The four numbers 252, 76, 6, 2 are attained, each on a multiset built for it: part 3 (2).) So |A(B)| ≤ 1680 + 252 + 76 + 6 + 2 = **2016** unless B is one of the four full groups of (A7)."),
])
print('ok')
