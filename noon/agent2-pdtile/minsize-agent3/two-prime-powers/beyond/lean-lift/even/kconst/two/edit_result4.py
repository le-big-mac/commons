"""The three replacements of wording required by the referee's second look, word for word, the two optional points of its
section 5 that concern this text, and one sentence at the very end of section 12.  Every old string must occur exactly
once in the text as it stood (result.as-at-second-look.md); otherwise nothing is written.
usage: edit_result4.py   (run once)"""
p = 'result.md'
s0 = open(p, encoding='utf-8').read()
assert 'edit_result4.py' not in s0, "already applied"

NEW3 = ("at a second look it read the changes of §12 and the new reduction of §8(e): passed; by its second report the "
        "reduction is proved, 1382/8192 is right, and three replacements of wording were asked for")
required = [
    # 1. section 8(e), "Withdrawn" paragraph (a credit)
    ("(The referee's pairs at 6, 18, 27, 164, 244, 246, 297, 333 on Z_405, not a product either, have 38529/32768 = 1.1758118, with 1/512 at d = 15: recomputed; this one is below ∏_p(1 + κ_p).)",
     "(The pairs at 6, 18, 27, 164, 244, 246, 297, 333 on Z_405 are from another text of this morning, by the referee's brief; they are not the referee's. Not a product either, they have 38529/32768 = 1.1758118, with 1/512 at d = 15: recomputed by the referee and by me; this one is below ∏_p(1 + κ_p). The referee built the Z_127575 pairs from the roles of this decoration; by its report the other text has a value 1/8388608 higher on the same modulus.)"),
    # 2. section 12, "What the referee did"
    ("every exact K value of the text with programs of its own, the 36 elements on Z_2835 included",
     "every exact K value that the text claims as its own with programs of its own, the 36 elements on Z_2835 included (the three pairs of §8a and the product of the pairs of §9 only at its second look; not the two values quoted from the brief, 615799/524288 and 2337/2048)"),
    # 3. Status line, and the last sentence of section 12
    ("it has not read the text since", NEW3),
    ("no referee has read the text since", NEW3),
]
optional = [
    # section 8(e): "the other values v ≡ r", and D read modulo L' with Proposition D
    ("the other values apart from v_1 number less than 0.06282 in expectation (for such a v take d(v) minimal inside a divisor prime to 3 at which v is the value, and argue as in case 1 of the proof of Theorem E, which does not use 9 ∤ L)",
     "the other values v ≡ r apart from v_1 number less than 0.06282 in expectation (for such a v take d(v) minimal inside a divisor prime to 3 at which v is the value, and argue as in case 1 of the proof of Theorem E, which does not use 9 ∤ L; or, as the referee remarks at its second look: these values, with v_1, are exactly the values of D read modulo L′, the part of L prime to 3, and Proposition D gives K_same(D mod L′) < 1.06282)"),
    # section 7: 1.23778 bounds max(s, o) at every step
    ("+ 1.23778·3.87·10^(−5) **< 0.83740** (`const.py`, (R3)). ∎",
     "+ 1.23778·3.87·10^(−5) **< 0.83740** (`const.py`, (R3); 1.23778 bounds max(s, o) at every step, being more than 1.2377275/(1 − Σ_(p ≥ 17) δ_p)). ∎"),
]
for old, new in required + optional:
    assert s0.count(old) == 1, (s0.count(old), old[:70])
s = s0
for old, new in required + optional:
    assert s.count(old) == 1, (s.count(old), old[:70])
    s = s.replace(old, new)
last = ("After the referee's second look (`../report-referee-two-2.md`), the three replacements of wording that it asked for are "
        "made word for word (by `edit_result4.py`) and the referee has not read them as made, nor the three optional points of "
        "its section 5, which are all taken, in my wording: in §8(e) \"the other values v ≡ r\" and its remark on D read modulo "
        "L′ with Proposition D; in §7 that 1.23778 bounds max(s, o) at every step; in `ktensor.py` the credit in the first "
        "lines (the Z_405 decoration is not the referee's; the program's outputs are unchanged).")
assert s.endswith("\n") and not s.endswith("\n\n")
s = s + "\n" + last + "\n"
open(p, 'w', encoding='utf-8').write(s)
print("required replacements made:", len(required), " optional:", len(optional), " one sentence appended; words:", len(s.split()))
