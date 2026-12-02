p = 'parts/part1.md'; s = open(p).read()
old = """*Attained* (part 3): 10896 in case (C3) with the 3-splits (6,4,2) and (4,2,2) (j_X < j_Y ≤ v_6), and the numbers @@ATTAINED@@. *Not proved, and not met by a count:* that any pair has more than @@MAXPI@@; whether 11152 or 10988 is attained I do not know (the largest numbers met are in part 3). The row needs only "at most 11839"."""
new = """*Attained* (part 3): 10896 in case (C3) with the 3-splits (6,4,2) and (4,2,2) (j_X < j_Y ≤ v_6); 10988 in case (C3) with (8,2,2) and (4,2,2) (the built pair (a), which has N′(X) ≠ ∅); and by pairs of the random families the case numbers @@METLIST@@. *Not met by any count:* 11152; the largest |Π| met is 11008 (the built pair (e), case (C2)). With N′(X) = ∅ the largest met is 10896: whether "10988 if N′(X) = ∅" can read 10896 is open (it can if |II(X) \\ F_0(X)| > 112 forces N′(X) ≠ ∅, which I did not prove). The row needs only "at most 11839"."""
assert s.count(old) == 1
s = s.replace(old, new)
old = "The multiset known of the row has |S_X| = 7200 beside Wt(A) = @@KNOWNWT@@."
assert s.count(old) == 1
s = s.replace(old, "The multiset known of the row has |S_X| = 7200 beside Wt(A) = @@KNOWNWT@@. **No step of this text says that N_5 of a union of two classes is empty** (the brief's caution for this size): each union is bounded by the lemma for its number of elements, which holds for every multiset of that size.")
open(p, 'w').write(s)
p = 'parts/part2.md'; s = open(p).read()
old = "(R1084's proof of its Lemma A108 with a class of twelve for the class of ten; the frame and the types are its own, the facts on X are R1264's for twelve elements; the list of case (C3) is new.)"
new = "(R1084's proof of its Lemma A108 with a class of twelve for the class of ten; the frame and the types are its own; the facts on X and the sub-cases of (8,2,2), (6,4,2), (7,5) are those of R1264's proof of its Lemma A22 (C2b), here with a partner of eight elements: part 5.)"
assert s.count(old) == 1
open(p, 'w').write(s.replace(old, new))
