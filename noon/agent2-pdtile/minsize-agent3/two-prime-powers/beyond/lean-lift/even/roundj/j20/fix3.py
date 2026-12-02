p = 'result.tmpl.md'
s = open(p, encoding='utf-8').read()
R = []
R.append(("*N, N′, F_0, II, III, the classes modulo 3^(j_0):* T20, R16a, R884 and R1244 have the same clauses word for word (R1064 without \"(e = 1 included)\"); R866 takes them",
          "*N, N′, F_0, II, III, the classes modulo 3^(j_0):* for N and N′, T20, R16a, R884 and R1244 have the same clause word for word (R1064 without \"(e = 1 included)\"); for II and III, T20, R884 and R1244 have the same clause word for word, and R16a, R16b, R866 and R1064 name the two sets and take them from T18 or T20; R866 takes its words"))
R.append(("on the eleven multisets of check (f) that have three classes E lies in II)", "on all eleven multisets of check (f) E lies in II)"))
R.append(("*\"Closed\":* T20 and R1244 have the same number in the same words, 34434 = 219190 − 184756.",
          "*\"Closed\":* T20 and R1244 define it, with the same number, 34434 = 219190 − 184756 (T20: \"is proved to have at most\"; R1244: \"every multiset of the row has at most\")."))
R.append(("(V2) 34322 with of Lemma N20 only \"at most 2178\";", "(V2) 34322, given of Lemma N20 only \"at most 2178\";"))
for old, new in R:
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
p = 'assemble20.py'
s = open(p, encoding='utf-8').read()
old = '''    return "\\n>\\n".join("> " + l for l in q[qid]["lines"])'''
new = '''    res = ""
    prev = None
    for l in q[qid]["lines"]:
        if prev is None:
            res = "> " + l
        elif l.startswith("|") and prev.startswith("|"):      # rows of one table stay together
            res += "\\n> " + l
        else:
            res += "\\n>\\n> " + l
        prev = l
    return res'''
assert old in s
open(p, 'w', encoding='utf-8').write(s.replace(old, new))
print("ok")
