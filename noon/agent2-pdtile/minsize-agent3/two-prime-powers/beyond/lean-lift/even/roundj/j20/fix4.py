p = 'result.tmpl.md'
s = open(p, encoding='utf-8').read()
R = []
R.append(("# Theorem J20: β(20) = 219190/1048576, GIVEN six statements of five final texts and what they take",
          "# Theorem J20: β(20) = 219190/1048576, GIVEN six statements of six final texts and what they take"))
R.append(("the 44 first splits of twenty elements are covered by six statements of five final texts (",
          "the 44 first splits of twenty elements are covered by six statements of six final texts ("))
R.append(("In the 48 cut blocks 58 equalities", "In the 50 cut blocks 58 equalities"))
R.append(("\"odd modulus\" stands in five of the blocks, and for Corollary R20-T and R884's Theorem R884 at the head",
          "\"odd modulus\" stands in four of the six blocks, and for Corollary R20-T and R884's Theorem R884 \"n odd\" stands at the head"))
R.append(("of the text's \"Setting and words\" (\"n odd\"). T20's Theorem A20", "of the text's \"Setting and words\". T20's Theorem A20"))
R.append(("only 7, 1060 and 1540 stand anywhere in them as whole numbers, as other things (`names20.out` (3)).",
          "only 7, 1060 and 1540 stand anywhere in them as whole numbers (`names20.out` (3); I did not read those places)."))
for old, new in R:
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
print("ok")
