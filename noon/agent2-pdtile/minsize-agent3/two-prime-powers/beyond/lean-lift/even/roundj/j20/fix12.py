p = 'result.tmpl.md'
s = open(p, encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)
rep("for (16,2,2) there is none (R16a as returned closes the row only given a hypothesis that it does not prove).",
    "for (16,2,2) there is none (R16a as returned closes the row only given a hypothesis that it does not prove; by Remark J1 below, a referee's of this text and unread, two statements as returned close it by one sum).")
rep("| no single statement as returned closes the row. R16a's Theorem R20 as returned:",
    "| no single statement as returned closes the row (two do, by one sum: Remark J1, referee j20b's, read by nobody). R16a's Theorem R20 as returned:")
rep("the corollary is given Lemma N20 (b), (c) with a clause of Lemma C20 (5) and R16a's Theorem R20 (i) to (iii);",
    "the corollary is given Lemma N20 (b), (c) with a clause of Lemma C20 (5), R16a's Theorem R20 (i) to (iii) and (F1) for the two wordings;")
rep("counted there by each author and, by their parts 0, by referees.",
    "counted there by each author and, by their parts 0, by referees; it is a count in the texts too (R16a's Theorem R20 is given «R16a|for \"attained\" the count of part 3»).")
rep("5. *\"No text says … how many\".* Made, otherwise: R16a's count of 210 of 3150 is quoted, and the text says what I did not search.",
    "5. *\"No text says … how many\".* Made, otherwise: the count of R16a's second referee in one family is quoted from R16a's part 0, and the text says what I did not search.")
open(p, 'w', encoding='utf-8').write(s)
print("ok")
