"""N22: last replacements in the part files, after the last runs."""
def rep(fn, pairs):
    s = open(fn).read()
    for a, b in pairs:
        if s.count(b) == 1 and (s.count(a) == 0 or a in b): continue
        assert s.count(a) == 1, (fn, a[:60], s.count(a))
        s = s.replace(a, b)
    open(fn, 'w').write(s)
rep('part3.md', [
 ("`nh` (the value of a heavy multiset is taken as 0: the largest |N′| among the multisets that are not heavy, to hold against 7998).", "`nhbest` (the start is C12's; the value of a heavy multiset is taken as 0: the largest |N′| among the multisets that are not heavy, to hold against 7998)."),
 ("The options `fix…` and `nh` were added", "The options `fix…` and `nhbest` were added"),
 ("Nothing above 8206; nothing above 514 on the moduli prime to 5; from random starts the search reached 8204 on Z_385 (run A) and not 8206, which needs every class modulo 11 to have exactly two elements.",
  "Nothing above 8206; nothing above 514 on the moduli prime to 5; nothing above 4614 among the multisets that are not heavy. From random starts the search reached 8204 on Z_385 (run A) and not 8206, which needs every class modulo 11 to have exactly two elements. **With the residues modulo 7 held fixed the search stayed at the signings bad at 7 alone (420, 448, 512): it found no signing of the kinds 11 or 13 beside them, not even the two of (α). So the sums 512 for (10,2^6) and 510 for (8,4,2^5) of Lemma A22 are bounds that no count of mine comes near; the search is a weak test of that step, and the step stands on its proof.**"),
])
rep('part3b.md', [
 ("the searches with the residues modulo 7 held at these two structures (lines \"fix8\", \"fix10\" of (5)) probe them.", "the searches with the residues modulo 7 held at these two structures (lines \"fix8\", \"fix10\" of (5)) met nothing beyond the 448 and 420 signings bad at 7, so they probe these sums only weakly."),
 ("**Remark R16** (10 for sixteen elements): ASSERTED by `testr16.py`, mode r16 (lines below).", "**Remark R16** (10 for sixteen elements): ASSERTED by `testr16.py`, mode r16 (line below); the largest number met is 8."),
])
print('replacements of edit_parts5 made')
