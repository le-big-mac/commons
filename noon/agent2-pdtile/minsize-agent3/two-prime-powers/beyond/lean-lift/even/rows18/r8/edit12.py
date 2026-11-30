p = 'part3.tpl'; t = open(p).read()
old = "@@fam-climb385-6.out@@^mode climb\n"
new = old + "\n(The climbs on Z_525 and Z_1155 are short, with the numbers of starts that their lines show, and reached less than the family counts. The last line of the outputs of `fam864.py heavy` names 680, the number that the row needs: the program was written before Lemma E864 (4) had its 662.)\n"
assert t.count(old) == 1; open(p, 'w').write(t.replace(old, new)); print('ok')
