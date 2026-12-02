p = 'result.tmpl.md'
s = open(p, encoding='utf-8').read()
R = []
R.append(("by the theorems as returned it is 219184. No number of the box is wrong.**",
          "by the theorems as returned it is 219184. No number of the box is wrong. Outside the box, in other parts of its section 36, the coordinator's note tells (2), (4), (5), of (1) all but T20's Remark H, and of (3) the remark of T14 and the two proofs; the section has nothing of T15's Proposition B′ (the stems \"B′\" and \"Proposition\" are not in it: `names20.out` (4)).**"))
R.append(("every number of three digits or more in my own words stands in an output of a program of this folder or in a quotation (`assemble20.py`, `assemble20.out`).",
          "every number of three digits or more in my own words stands in an output of a program of this folder or in a quotation, the year and this text's own count of words apart (`assemble20.py`, `assemble20.out`)."))
R.append(("Self-test: 70 multisets of 6 to 9 elements on 17 moduli, every signing",
          "Self-test: 70 multisets of 6 to 9 elements on moduli drawn from a list of 17, every signing"))
R.append(("Of T20: part 0, part 1 whole, parts 4, 5 and 6; not parts 2, 3, 7, 8.",
          "Of T20: part 0; of part 1 the setting, the \"Given\", the Rules, the row lemmas, Lemma N20 (its head and its items (b), (c) and the last), Remarks H, 18 and III, Lemmas P88′, S884, P106′, Remark R4′, Theorems R884 and A20 with the table, Corollary B20 and Remark O, the other statements by their heads; parts 4, 5 and 6; not parts 2, 3, 7, 8."))
R.append(("Of R16b: part 0 and Theorem R20 with Remark R20′.", "Of R16b: most of part 0, and Theorem R20 with Remark R20′."))
R.append(("No clause of the box has a wrong number. Wider than the texts: \"alone\" in clause 10. Without its \"given\" or its standing: clauses 1, 5, 6, 13, and in part 7, 8 and 12. Not of the texts: clause 2.",
          "No clause of the box has a wrong number. Wider than the texts: \"alone\" in clause 10. Without its \"given\" or its standing: clauses 1, 5, 6, 13, and in part 7, 8 and 12. Not of the texts: clause 2. *The box against the rest of its section:* what the box leaves out of clauses 2, 5, 6, 8, 9 and 13, and that β(18) is not needed, stands in other parts of section 36 (its paragraphs on the table text, \"Given\" and \"What a reader should also know\"); T15's Proposition B′ and the 92 of T12 in the \"Given\" of T20's closed rows, T20's Remark H, and the words that mean two things do not (the stems \"B′\", \"Proposition\", \"(8.11)\" and \"Remark H\" are not in the section)."))
for old, new in R:
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
# names20.py: add search (4), the stems in section 36 of the note
p = 'names20.py'
t = open(p, encoding='utf-8').read()
t += '''
print()
print("(4) stems in section 36 of the coordinator's note (line breaks taken out)")
note = open("/home/agent3/pq2/rule/beyond-up-sets.md", encoding="utf-8").read().split("\\n")
a = [i for i, l in enumerate(note) if l.startswith("## 36. ")][0]
b = [i for i, l in enumerate(note) if l.startswith("## 37. ")][0]
n36 = " ".join("\\n".join(note[a:b]).split())
for stem in ["B′", "Proposition", "(8.11)", "Remark H", "Remark 18", "N14′", "O10⁺", "T12's Theorem A", "not the one of the box", "R866⁺ (i)", "has still not read the corollary"]:
    print("     %-34s %d" % (stem, n36.count(stem)))
'''
open(p, 'w', encoding='utf-8').write(t)
print("ok")
