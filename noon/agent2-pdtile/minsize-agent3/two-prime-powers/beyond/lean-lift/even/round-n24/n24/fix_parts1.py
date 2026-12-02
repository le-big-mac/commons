"""one-off: wording repairs in the part files (no number changes)"""
def rep(name, pairs):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:60], s.count(old)); s = s.replace(old, new)
    open(name, 'w').write(s)
rep('part2a.md', [
 ("Each of its five classes is a class modulo 5^k, a union of groups at level i; H lies in one group at level i... more exactly H is one group at level i, so it lies in at most one class of H′; the four other classes of H′ are unions of groups at level i other than H and have at least two elements each: R ≥ 8. So no level below i is live.",
  "Each of its five classes is a class modulo 5^k, hence a union of groups at level i (k ≤ i − 1); H is one group at level i, so it lies in one class modulo 5^k, and at least four classes of H′ are unions of groups at level i other than H; each of these has at least two elements: R ≥ 8, against R ≤ 6. So no level below i is live."),
 ("(the largest product over the ways to split c; a subclass of one or of three elements has none), and π(|c|) ≤ 70, 20, 254 for 8, 9, 10.",
  "(the largest product over the ways to split c; a subclass of one or of three elements has none); by (2) a class without a full group at level l′ has more than seven elements in no structure, and seven only in (7,7,2^5)."),
 ("**The numbers** (valid in the sense of Tool B:",
  "**Tool 1 for a prime p** (T18's Tool 1 is stated for 5; N22's paragraph \"Tool 1 for the prime 7 (and 11)\" says it for every prime, and I use it in that form; its proof is one line). A signing is bad at p^i exactly if in every group at level i the p sums of signs are equal ((F1) with x = 1); a group that is not full has sums 0 and occupied subclasses of even size; a full group has sizes of one parity and a common sum s_G of that parity, |s_G| at most its least size; the sum of the signs is p·Σ s_G; so the signings outside F_0 bad at p^i number at most Σ over (s_G) with Σ s_G ≠ 0 of ∏_G ∏_t C(r_(G,t), (r_(G,t) + s_G)/2), times Z(R) (`tab24.py`, function `pureq`, N22's).\n\n**The numbers** (valid in the sense of Tool B:"),
])
rep('part3.md', [
 ("@@F*:test-few-13475.out:@@", "@@F*:test-few-1225.out:@@\n@@F*:test-single-1001.out:@@"),
 ("- **Lemma S24:** \"N_23 empty\" ASSERTED on the moduli with 23? No modulus of my runs has 23: NOT tested.", "- **Lemma S24:** \"N_23 empty\": NOT tested (no modulus of my runs has 23)."),
 ("```\n@@F*:testf-245.out:@@\n@@F*:testf-539.out:@@\n```",
  "```\n@@F*:testf-245.out:@@\n@@F*:testf-539.out:@@\n```\n\nThe random family met signings above the first level of 7 only in the structure (7,7,2^5) (the others need a full group of 5 laid exactly). So four structures were built on Z_245 (`built24c.py`, each count ASSERTED): the number 384 of the list is met for (10,4,2^5), (12,2^6), (9,5,2^5); for (7,7,2^5) with the two classes of seven at different levels 384 is met, where the list has the crude 768:\n\n```\n@@F*:built24c.out:(@@\n```"),
])
print('ok')
