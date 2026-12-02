p = 'result.tmpl.md'
s = open(p, encoding='utf-8').read()
old = "what the box leaves out of clauses 2, 5, 6, 8, 9 and 13, and that β(18) is not needed, stands in other parts of section 36 (its paragraphs on the table text, \"Given\" and \"What a reader should also know\");"
new = "what the box leaves out of clauses 2, 5 to 9, 12 and 13, and that β(18) is not needed, stands in other parts of section 36 (read by me once, whole; not held sentence by sentence);"
assert s.count(old) == 1
open(p, 'w', encoding='utf-8').write(s.replace(old, new))
print("ok")
