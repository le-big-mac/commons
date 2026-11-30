"""Role K21.  One-off corrections of the text parts (wording found wrong or loose on rereading, before any reader)."""
def patch(name, pairs):
    t = open(name).read()
    for old, new in pairs:
        assert t.count(old) == 1, (name, old)
        t = t.replace(old, new)
    open(name, 'w').write(t)
patch('text-1.md', [
 ('and a set of three primes with 17 or 19 or with 11 and 13 does not fit (its single elements would be 22, 24 or 24).',
  'and in the words of the kind the sets of three primes {3, 5, 19}, {3, 7, 17} and {3, 11, 13} do not fit (each would need 24 different single elements).'),
 ('*Given: (F3), Remark 6.1.*', '*Given: (F1), (F3); (A3) is the argument of Q3\'s Remark 6.1.*'),
 ('**[21]** Remark 6.1 as it stands (§6: if two levels i < i′ of q are live and L_(q,i′) ≠ ∅, then m ≥ 3q − 2; L_(q,i′) is the set of the signings bad at some d whose largest prime is q with q^(i′) ∥ d), used for q = 11, where 3q − 2 = 31 > 21. T19 does not use Remark 6.1 in its setting M.',
  '**[21]** the ARGUMENT of its Remark 6.1 (§6: if two levels i < i′ of q are live and L_(q,i′) ≠ ∅, then m ≥ 3q − 2, which for q = 11 is 31 > 21) is written out with its proof as Lemma A (A3), so the Remark itself is not among the "Given". T19 does not need it in its setting M.'),
 ('(vi) some level of 13 has structure', '(vi) the live level of 13 has structure'),
 ('(vii) some level of 17 has structure', '(vii) the live level of 17 has structure'),
 ('(viii) some level of 19 has structure', '(viii) the live level of 19 has structure'),
 ('*Given: Lemma A, Lemma K, Lemma K′, (F1) in both directions, (F2), (F3), Lemma G.* In the setting M:\n(a) Bad(B)', '*Given: Lemma A, Lemma K, Lemma K′, (F1) in both directions, (F2), (F3), Lemma G.* In the setting M (twenty-one elements):\n(a) Bad(B)'),
])
patch('text-2.md', [
 ('and two disjoint sets S_3, S_5 inside pieces of 17 need six elements in pieces of at least two and at least four elements, which leaves only the structure ((4, 2, 1^15); 0) (15 + 6 = 21; with sixteen or seventeen single elements at most five or four elements are in pieces), and is impossible for 19.',
  'and two disjoint sets S_3, S_5 inside pieces of 17 need a piece of at least two and another of at least four elements (one piece of six does not exist), which leaves only the structure ((4, 2, 1^15); 0): with seventeen or sixteen single elements only four or five elements are in pieces; with fifteen, six elements, in the pieces (4,2), (3,3), (2,2) and two outside, or (3,2) and one outside; with fourteen or thirteen the T-pieces are (3,2,2), (2,2,2) with one outside, or (2,2,2,2); the list below shows the same by its column of the pair (3,5). For 19 no piece has four elements.'),
])
print('text parts patched')
