"""Role K21.  One sentence on the process corrected in the revised result.md."""
t = open('result.md').read()
old = 'the revision was made by `revise.py` from the text as returned, every quotation from another file asserted to stand in it;'
new = 'the revision was made by `revise.py` from the text as returned, every quotation from another file asserted to stand in it, and three wordings and this sentence were corrected afterwards by `revise2.py` and `revise3.py`;'
assert t.count(old) == 1; open('result.md', 'w').write(t.replace(old, new)); print('result.md: the sentence on the process')
