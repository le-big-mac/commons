def rep(fn, old, new):
    s = open(fn).read(); assert s.count(old) == 1, (fn, old[:40], s.count(old)); open(fn, 'w').write(s.replace(old, new))
rep('r1.md', "From T12: **Lemma N12** as it stands (the sentences of its statement: |N′| ≤ 8 for twelve elements; N′ = N_5 ∪ N_7; N_5 = {bad at 5^(i_1)} \\ F_0; N_5 ≠ ∅ only if every class modulo 5^(i_1) has at most 4 elements, N_7 ≠ ∅ only if some class has at least 6).",
    "From T12: **Lemma N12** as it stands, its first sentence only: |N′| ≤ 8 for twelve elements.")
rep('r1.md', "Lemma N12 (|N′| ≤ 8 for twelve elements, and for (c) its sentences on N_5 and N_7); (F1)", "Lemma N12 (|N′| ≤ 8 for twelve elements); (F1)")
rep('r4.md', "its sentences on N_5 and N_7 only in `caseiv.py`'s function `nYZ` (they lower some bounds of Lemma S866 (c); part 3 says whether (c) needs them).",
    "its sentences on N_5 and N_7 enter only `caseiv.py`'s function `nYZ`, where they lower some bounds of the list; Lemma S866 (c) does not need them: `caseiv8.py` forms the list with 8 everywhere and finds the same largest values (2624; 768; 322).")
rep('caseiv.py', "    print('class vectors of B met: %d; above 2658: %d' % (len(worst), bad))\n", "    print('class vectors of B met: %d; above 2658: %d' % (len(worst), bad))\n    assert bad == 0 and max(v[0] for v in worst.values()) == 2624\n")
print('edits done')
