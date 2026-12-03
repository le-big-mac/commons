# revise_r.py before its first run: asserts for numbers that I had typed from the outputs, and one sentence made exact
s = open('revise_r.py', encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old[:70]
    s = s.replace(old, new)
rep("# ---- the text as returned, and the replacements ----",
'''assert "rows by rule: [('(R1)', 2), ('(R1), (R2)', 6), ('(R1), (R3)', 5), (\\"(R4), (R4'), (R2)\\", 12), ('(R5)', 11), ('(R6)', 25)]" in e24
assert "E = 1258035376; III outside F_0 by (R2) = 463837528;" in dp and "C(36,18) = 9075135300; floor(2^36/6) = 11453246122" in dp
must(rb, 'my 40 multisets of 23 have N(B) empty', 'rb'); must(ra, '203 rows; δ < min t in 7; bound changes in 3', 'ra')
from rules_r import sp_parts, NPt
for (x, y, z) in ((10, 10, 10), (12, 10, 10), (12, 12, 10), (14, 10, 10)):
    tX, tY, tZ, uX, uY, uZ, dl = sp_parts(NPt(x + y), NPt(x + z), NPt(y + z), x, y, z)
    assert dl < min(tX, tY, tZ) and min(tX + uY + uZ, tY + uX + uZ, tZ + uX + uY) <= uX + uY + uZ + dl
def fr(name): return erow[name][2].replace(' / ', ' of ')
# ---- the text as returned, and the replacements ----''')
rep("*Exercised:* every rule with a signing; (R2), (R3), the III part of (R6), (R5) and (R6) are met as equalities, with own numbers and, in small cases, with the table numbers.",
    "*Exercised:* every rule with a signing. With the multisets' own numbers (R2), (R3), (R5), (R6) and its III part are met as equalities ({fr('(R2), two even classes: III outside F0, own numbers')}; {fr('(R3), two odd classes: III outside F0, own numbers')}; {fr('(R5): II, own numbers')}; {fr('(R6): II (own numbers)')}; {fr('(R6): III outside F0, own numbers')}); with the table numbers (R2) and the III part of (R6) are ({fr('(R2), two even classes: III outside F0, table numbers')}; {fr('(R6): III outside F0, table numbers')}), and (R3), (R5), (R6) are not ({fr('(R3), two odd classes: III outside F0, table numbers (PP)')}; {fr('(R5): II, table numbers')}; {fr('(R6): II (table numbers)')}).")
rep("In the four others of the seven (R4′) is smaller than both.", "In the four others of the seven a bound of (R4′) is not above the one with δ (asserted by `revise_r.py`), so the number does not change.")
open('revise_r.py', 'w', encoding='utf-8').write(s)
print('ok')
