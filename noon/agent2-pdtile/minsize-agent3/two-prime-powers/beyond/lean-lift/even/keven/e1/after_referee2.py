"""Corrections of wording in what after_referee.py added (none in the text as returned)."""
s = open('result.md').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80]); s = s.replace(old, new)
rep("It required three changes (none to a statement's content, a number or a proof step: the printed precision of U_1*, the condition in the title and Status, one credit) and offered six.",
    "It required three changes (the printed precision of the constant U_1*, of which it says \"No number changes\"; the condition in the title and Status; one credit) and offered six.")
rep("- **Not tested by enumeration by MY programs** (for the referee's reach and limits see the item before)**:** Lemma 3 for decorations of more than 14 elements,",
    "- **Not tested by enumeration by MY programs** (for the referee's reach and limits see the item before): Lemma 3 for decorations of more than 14 elements,")
rep("(My lists were complete only for m = 5 and 7, and otherwise stopped at five nonzero entries or at combinations of cosets with small coefficients.)",
    "(My lists: for m = 5 and 7 every vector with entries of modulus at most 2; for the other moduli vectors with at most five nonzero entries, and combinations of cosets with small coefficients.)")
rep("- *Place:* §3, a new item before \"Not tested by enumeration\". *Old:* nothing; the addition stands before \"- **Not tested by enumeration:** Lemma 3 for decorations of …\". *New:* the added text (the new item is not repeated here).",
    "- *Place:* §3, a new item before \"Not tested by enumeration\". *Old:* nothing. *New:* the item \"By the referee's report\" (not repeated here).\n- *Place:* §3, the head of the item after it. *Old:* \"- **Not tested by enumeration:**\" *New:* \"- **Not tested by enumeration by MY programs** (for the referee's reach and limits see the item before):\"")
rep("- *Place:* §5, two new items at its end. *Old:* nothing; the addition stands before \"## 6. What I am least sure of, in the order in which a refer…\". *New:* the added text (the new items are not repeated here).",
    "- *Place:* §5, two new items at its end. *Old:* nothing. *New:* the items \"Two texts of the same hour, read now in their statements only\" and \"The referee's comparison with role E2's text\" (not repeated here).")
old = "`after_referee.py` (it made the changes of §9 and wrote that section),"
assert s.count(old) == 2          # in §8 and in its quotation in §9
s = s.replace(old, "`after_referee.py` (it made the changes of §9 and wrote that section), `after_referee2.py` (corrections of wording in what the first had added),")
open('result.md', 'w').write(s)
print("ok")
