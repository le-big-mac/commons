"""one-off edit of part01.md: one sentence of Statement 6 said more than the counts show"""
s = open('part01.md').read()
old = "48 occurs for (16,2,2) and (12,6,2), and 32 for (12,4,4) and (14,4,2), in each of the three structures (part 3)."
new = "48 occurs for (16,2,2) in each of the three structures (Statement 11 (iii), (iv), (v)); 48 for (12,6,2) and 32 for (12,4,4) and (14,4,2) occur in the families of part 3 (I did not sort those by structure)."
assert old in s
open('part01.md', 'w').write(s.replace(old, new))
