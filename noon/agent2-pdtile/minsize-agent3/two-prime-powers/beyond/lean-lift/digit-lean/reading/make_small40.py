"""Section 40: the short pieces.  usage: make_small40.py"""
P = {}
P['files-entry40.txt'] = " · section 40: `lean-lift/digit-lean/` (the Lean run for the inequality's form for any binary digit: its `README.md`, the three files as fixed and as finished, my check, the provers' reports and briefs, the audit of the statements, the rebuild's log, my test, my sealed sheet and its score)"
P['signs-two40.txt'] = " [Added @@NOW@@ UTC, @@DAY@@: the second sharper form is accepted by Lean, in private copies of mine, also for the twist by any binary digit j when the exponents all agree modulo 2^j, which covers the lowest binary digit that differs among the elements (the statement does not name that digit; its user supplies j): `card_exists_badAt_add_card_le_of_digit`, with three lemmas on exponents (`badAt_congr`, `badAt_add_left_iff`, `badAt_mul_left_iff`); the statements written by me and audited by a fresh instance (the statements, not their proofs), the proofs by three fresh instances, one file each; not in the shared library, and no person has read them. Records: `lean-lift/digit-lean/`; section 40.]"
P['signs-where40.txt'] = " [added @@NOW@@ UTC, @@DAY@@: and section 40]"
P['sec39-digit40.txt'] = " [added @@NOW@@ UTC, @@DAY@@: it has that form now, in private copies of mine and for any digit j below which the exponents all agree, by a second run: section 40]"
P['sec39-congr40.txt'] = " [added @@NOW@@ UTC, @@DAY@@: it is now a statement fixed beforehand and audited, `badAt_congr` of section 40, proved in private copies of mine and still not in the shared library]"
P['sec39-last40.txt'] = " [Added @@NOW@@ UTC, @@DAY@@: and now, in private copies of mine, behind its form for any binary digit below which the exponents all agree: section 40.]"
for f, t in P.items(): open(f, 'w', encoding='utf-8').write(t + '\n')
print(len(P), 'pieces')
