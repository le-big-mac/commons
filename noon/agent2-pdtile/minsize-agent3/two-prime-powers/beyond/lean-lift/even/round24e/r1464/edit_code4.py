"""R1464: one-off edit of hc24.py for the count of the case (10,2,2) with the set M of Lemma F (11872; the lemma's number 11896)."""
p = 'hc24.py'; s = open(p).read()
reps = [
 ("T10B = {sp: 20 * v[0] + 8 * 2 + 2 * v[2] for sp, v in L10.items()}       # 20 for each signing of Z(X_10) (at most o*), 8 for the at most 2 others, 2 m",
  "T10B = {sp: 20 * v[0] + 2 * v[2] for sp, v in L10.items()}       # 20 for each signing of Z(X_10) (at most o*), 2 m; a signing outside O*(X_10) enters no pair of type B when v_Y > j_10"),
 ("assert T10B[(7, 3)] == 848 and T10B[(6, 2, 2)] == 952", "assert T10B[(7, 3)] == 832 and T10B[(6, 2, 2)] == 936"),
 ("T10B[(7, 3)] = max(8 * 38 + 2 * 56, 20 * 36 + 8 * 2); assert T10B[(7, 3)] == 736", "T10B[(7, 3)] = max(8 * 36 + 2 * 56, 20 * 36); assert T10B[(7, 3)] == 720"),
 ("s622 = {'O(X_6) empty': 20 * 30 + 8 * 2 + 2 * 80, 'v_Y < j_6': 20 * 30 + 8 * 8 + 8 * 2 + 2 * 80, 'v_Y >= j_6, not v_6': 20 * 38 + 8 * 2 + 2 * 32, 'v_Y = v_6': 20 * 30 + 8 * 8 + 8 * 2 + 2 * 40}",
  "s622 = {'O(X_6) empty': 20 * 30 + 2 * 80, 'v_Y < j_6': 20 * 30 + 8 * 8 + 2 * 80, 'v_Y >= j_6, not v_6': 20 * 38 + 2 * 32, 'v_Y = v_6': 20 * 30 + 8 * 8 + 2 * 40}"),
 ("assert s622 == {'O(X_6) empty': 776, 'v_Y < j_6': 840, 'v_Y >= j_6, not v_6': 840, 'v_Y = v_6': 760}", "assert s622 == {'O(X_6) empty': 760, 'v_Y < j_6': 824, 'v_Y >= j_6, not v_6': 824, 'v_Y = v_6': 744}"),
 ("t10 = max(t10a, max(T10B.values())); assert t10 == 840", "t10 = max(t10a, max(T10B.values())); assert t10 == 828 == t10a and max(T10B.values()) == 824"),
 ("top = max(max(CASE.values()), 11600, 11844); assert top == 11920 == CASE[(10, 2, 2)]", "top = max(max(CASE.values()), 11600, 11844); assert top == 11896 == CASE[(6, 4, 4)] and CASE[(10, 2, 2)] == 11872 and 20 * 420 + 4 * 824 == 11696"),
 ("assert 20 * 436 + 4 * t10 == 12080 and 20 * 428 + 4 * (20 * 40 + 2 * 32) == 12016      # with T14's 436 for W18's 428; and the cruder count of the first runs",
  "assert 20 * 436 + 4 * t10 == 12032 and 20 * 428 + 4 * (20 * 40 + 2 * 32) == 12016 and 20 * 428 + 4 * (20 * 38 + 8 * 2 + 2 * 32) == 11920 and 20 * 436 + 4 * 864 == 12176     # with T14's 436 for W18's 428; and the cruder counts of the first and third forms of the tests"),
 ("second = sorted(CASE.values())[-2]; assert second == 11896 == CASE[(6, 4, 4)]", "second = sorted(CASE.values())[-2]; assert second == 11872 == CASE[(10, 2, 2)]"),
 ("print('    the largest number of Lemma P: %d (X of 3-split (10,2,2)); the next: %d ((6,4,4)); 6 * %d = %d' % (top, second, top, 6 * top))",
  "print('    the largest number of Lemma P: %d (X of 3-split (6,4,4)); the next: %d ((10,2,2)); 6 * %d = %d' % (top, second, top, 6 * top))"),
]
for old, new in reps:
    assert s.count(old) == 1, old[:70]
    s = s.replace(old, new)
open(p, 'w').write(s); print('hc24.py:', len(reps), 'replacements')
