"""Role R888.  Replacements after my reading of the text as put together (run through the wrapper, with no job running)."""
D = '/home/agent3/lean/lift-check/even/round24e/r888/'
a = open(D + 'assemble.py').read()
old = "above the plan\\'s multiset.'"
assert a.count(old) == 1; a = a.replace(old, "above the map\\'s multiset.'"); open(D + 'assemble.py', 'w').write(a)
s = open(D + 'part3-short.md').read()
old = "(The two assertions of (X2) were added during the sitting, after the runs of items 4 and 4′; items 1 to 3 are of the program as it stands.)"
new = "(The two assertions of (X2) were added during the sitting: the formula after the runs of item 4, \"0 unless a union is large\" after the run of item 4′; items 1 to 3 are of the program as it stands.)"
assert old in s; s = s.replace(old, new); open(D + 'part3-short.md', 'w').write(s)
p = open(D + 'part4.md').read()
old = "a search with single elements on a modulus with 11, 13 or 125;"
new = "a search with single elements on a modulus with 13 or 125;"
assert old in p; p = p.replace(old, new)
old = "| Statement 6 (17440) | H24 (`round24b/h24/result.final.md`) | Remark V (V2), (V4), (V5) only |"
new = "| Statement 6 (17440) | H24 (`round24b/h24/result.final.md`) | Remark V (V2), (V4), (V5) and the last sentence of Remark X (X2) only |"
assert old in p; p = p.replace(old, new)
old = "| Lemma N24, first sentence; (b) | N24 (`round-n24/n24/result.final.md`) | the theorem; Remark V |"
new = "| Lemma N24, first sentence; (b) | N24 (`round-n24/n24/result.final.md`) | the theorem (first sentence); Remark V and Remark X (X2) ((b)) |"
assert old in p; p = p.replace(old, new)
open(D + 'part4.md', 'w').write(p)
print('patch4: done')
