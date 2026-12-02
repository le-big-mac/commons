"""one-off edit of revise.py: three more replacements (sentences that still told the state before the reports)."""
p = 'revise.py'; s = open(p, encoding='utf-8').read()
old = "# part 8\n"
assert s.count(old) == 1
add = ('rep("T16 itself not opened.", "T16 itself not opened (so as returned; after the reports I opened it for Statement 66⁺ and the row (6,6,4) of its table: the last line of this part).")\n'
       'rep("No statement here uses this.)", "As returned: \\"No statement here uses this\\"; it is Proposition 5⁺⁺ now, added after the reports.)")\n'
       'rep("not used (Fact P24 is named once, in a parenthesis of the proof of Proposition 5, on which nothing rests)", "as returned not used; after the reports Fact P24 carries Proposition 5⁺⁺ (referee z20a\'s offer) and nothing else")\n')
s = s.replace(old, add + old)
open(p, 'w', encoding='utf-8').write(s); print('patched')
