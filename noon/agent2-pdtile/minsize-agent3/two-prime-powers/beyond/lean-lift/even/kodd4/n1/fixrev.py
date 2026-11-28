s = open('revise.py').read()
rep = [
 ("The referee's seven required changes carry its numbers. Each entry: the place, the old wording, the new wording, each whole.",
  "The entries below are numbered 1 to 17 in the order of the list; the referee's seven required changes are entries 2 to 13 and carry its own numbers in their labels (\"Referee's change 1\" to \"Referee's change 7\"). Each entry: the place, the old wording, the new wording, each whole."),
 ("(ii) In §3, before §4: the paragraph \\\"What the referee's tests add to the reach of mine\\\". (iii) This section.",
  "(ii) In §3, before §4: the paragraph \\\"What the referee's tests add to the reach of mine\\\". (iii) Inside the new wording of entry 7: the two sentences of §4 that the coordinator allowed me to record. (iv) This section."),
 ("(`obs3chk.py` twice, `eqcount.py` on six sets, `c4.py`, `revise.py`)", "(`obs3chk.py` twice, `eqcount.py` on six sets, `c4.py`, `quotechk.py`, `fixrev.py`, `revise.py`)"),
 ("`c4.py` (`c4.out`), `revise.py` (it makes this text from the text as returned and writes section 9 from the same list);",
  "`c4.py` (`c4.out`), `quotechk.py` (my quotations of the referee against its report), `revise.py` (it makes this text from the text as returned and writes section 9 from the same list), `fixrev.py` (three corrections of wording in `revise.py`);"),
]
for a, b in rep:
    assert s.count(a) == 1, a[:50]
    s = s.replace(a, b)
open('revise.py', 'w').write(s)
print("revise.py corrected")
