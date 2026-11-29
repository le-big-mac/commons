D = '/home/agent3/lean/lift-check/even/fifteen/t14/'
p = D + 'parts/p4567.md'; s = open(p).read()
reps = [
 ("7. **Lemma R14** (short; (ii) is used only inside N14 through nothing essential: the case q = 7 does not need it).",
  "7. **Lemma R14** (short; its part (ii) is not used in the proof of Lemma N14 as written)."),
 ("the true largest size of N_7x (26 is a bound from (8.9), not met);",
  "the true largest size of N_7x (26 is a bound from (8.9); what was met beside an empty N_5 is in the lines of `test_cross.py`);"),
 ("and a search of T12, T13, N1 and the three texts of section 17 for \"two roots\", \"sum of two\" and \"±9\"; I searched nothing else and nothing in print)",
  "and a search by words: T12, T13, N1 and the three texts of section 17 for \"two roots\" and \"sum of two\", and T12, T13, N1 for \"±9\"; I searched nothing else and nothing in print)"),
 ("- Section 17's first and second texts, the second text on nine to eleven elements, section 25's structure statement, `apart.md`: not opened, not used.",
  "- Section 17's first and second texts: not read and not used (the search by words of part 5 went through them). The second text on nine to eleven elements, section 25's structure statement, `apart.md`: not opened, not used."),
 ("the edit scripts `edit1.py` to `edit6.py`,", "the edit scripts `edit1.py` to `edit7.py`,"),
]
for a, b in reps:
    assert a in s, a[:50]
    s = s.replace(a, b)
open(p, 'w').write(s)
print('edited')
