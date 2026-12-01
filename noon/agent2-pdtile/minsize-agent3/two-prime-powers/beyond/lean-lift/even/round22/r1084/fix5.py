"""R1084: one-off replacements in parts 1 and 2 after my own reading (each Old must stand exactly once)."""
def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:60], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('part1.md', "|W(Y)| ≤ 24 for (4,2,2); ≤ 16 for (6,2); ≤ 6 for (5,3); ≤ 8 for (6,1,1); ≤ 4 for (3,3,2). (Only \"at most 24\" is used.)", "|W(Y)| ≤ 24 for (4,2,2), and there every (κ, d) of the definition has v = j_Y; ≤ 16 for (6,2); ≤ 6 for (5,3); ≤ 8 for (6,1,1); ≤ 4 for (3,3,2). (Only \"at most 24\" is used.)")
rep('part1.md', "*Given: Lemma T; (G); (8.3), (8.4), (8.6), (8.8); Lemma N; β(2), …, β(9); Statement O10⁺; Lemma S8; Lemma K6; Lemma L8; Fact 3; Fact K (i); Fact II10; Fact W8.*", "*Given: Lemma T (as (P1)); (G); (8.3), (8.4), (8.6), (8.8); Lemma N; β(2), …, β(9); Statement O10⁺; Lemma S8; Lemma K6; Lemma L8; Fact 3; Fact K (i); Fact II10; Fact W8.*")
rep('part1.md', "- (C3′) if Y has 3-split (3,3,2) and j_Y ≤ j_X < j_T: 1332.", "- (C3′) otherwise (then Y has 3-split (3,3,2), O(Y) has signings at both of its levels, and j_Y ≤ j_X < j_T): 1332.")
rep('part2.md', "The other 3-splits:\n- (8): no split level", "(For (4,2,2) moreover v = j: if v > j the three parts of κ are bad at d (P1), each on four or on two elements, so each is bad at e (P3) and κ is bad at e (P2).) The other 3-splits:\n- (8): no split level")
print('parts 1 and 2 edited')
rep('part1.md', "- (V2) *if N′(X) = ∅* (in particular whenever no signing of X outside F_0(X) is bad at a divisor prime to 3): at most", "- (V2) *if N′(X) = ∅:* at most")
print('(V2) edited')
rep('part2.md', "for (3) of Remark L:", "for (4) of Remark L:")
print('proof of Remark L edited')
