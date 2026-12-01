"""Section 39: the short pieces.  usage: make_small39.py"""
P = {}
P['files-entry39.txt'] = " · section 39: `lean-lift/minus-lean/` (the Lean run for the sharper \"twice\": its `README.md`, the two files as fixed and as finished, my check, the provers' reports and briefs, the audit of the statements, the rebuild's log, my sealed sheet and its score)"
P['signs-two39.txt'] = " [Added @@NOW@@ UTC, 30 November: a second sharper form, which subtracts another thing (the signings that are bad together with their twist by the parities of the elements, less those for which that happens at one common divisor), is on paper in section 38 and, for the parity twist, accepted by Lean in private copies of mine, in the form with exponents: `card_exists_badAt_add_card_le`, written by me, proved by a fresh instance, audited by another; it is not in the shared library. Records: `lean-lift/minus-lean/`; section 39.]"
P['signs-where39.txt'] = " [added @@NOW@@ UTC, 30 November: and, for the second sharper form, sections 38 and 39]"
for f, t in P.items(): open(f, 'w', encoding='utf-8').write(t + '\n')
print(len(P), 'pieces')
